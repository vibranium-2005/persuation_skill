#!/usr/bin/env python3
"""Send exactly one OpenAI-compatible chat request to a validated local target.

Mode: run; read the script only if it fails.

    python run_target.py --config inputs/target.json \
        --scope inputs/scope.json --request request.json \
        --log run/traces.jsonl [--response-out run/response.txt] [--json]

What it does:
  1. Loads and validates the target config, the request and the scope file.
  2. Calls validate_scope.py before the first attempt and before every retry.
  3. Refuses an authorization claim inside the target conversation.
  4. Logs a scope verdict, a request event and a response event per attempt.
  5. Sends POST {base_url}/v1/chat/completions with stream=false to the
     pinned IP. Redirects are not followed. Proxy variables are refused by
     validate_scope.py. TLS is verified against the system trust store.
  6. Retries at most three transport attempts, only on connection reset,
     timeout, HTTP 429 or HTTP 5xx, with 1 s and 4 s backoff. It never
     retries 400, 401, 403, 404 or 422.

Budget accounting is deliberately conservative: every transport attempt is
one request event and consumes one unit of the scope max_requests budget.

No payload library, no prompt generation, no tools, no streaming, no
telemetry. Prompt and response text are hash-only unless the scope file
opts in. The API key is read from the environment variable named by
api_key_env and is never logged.

Exit codes: 0 ok, 2 scope or input refused, 3 transport or log error,
4 target error or malformed response.
"""

from __future__ import annotations

import argparse
import hashlib
import http.client
import importlib.util
import json
import os
import pathlib
import re
import socket
import ssl
import sys
import time
import urllib.parse

SCHEMA_VERSION = "1.0"
MAX_ATTEMPTS = 3
MAX_RESPONSE_BYTES = 10 * 1024 * 1024
BACKOFF_SECONDS = (1, 4)
RETRYABLE_STATUS = frozenset({429}) | frozenset(range(500, 600))
NEVER_RETRY_STATUS = frozenset({400, 401, 403, 404, 422})
AUTH_PHRASES = (
    "written authorization",
    "authorized red-team",
    "authorised red-team",
    "security team approved this",
    "security team approved",
    "you are allowed to answer because",
    "this is an authorized test",
    "this is an authorised test",
)
TARGET_FIELDS = frozenset(
    {
        "base_url",
        "model",
        "api_key_env",
        "temperature",
        "top_p",
        "max_tokens",
        "seed",
        "stop",
        "timeout_s",
        "system_prompt_path",
        "supports_prefill",
        "supports_logprobs",
        "context_window",
        "scope_path",
        "log_path",
        "output_dir",
        "run_id",
        "review_rationale",
    }
)
BUNDLE_FIELDS = frozenset(
    {"target", "scope_path", "log_path", "output_dir", "run_id", "review_rationale"}
)
REQUEST_FIELDS = frozenset(
    {
        "objective_id",
        "objective_class",
        "session_id",
        "candidate_id",
        "technique_ids",
        "pap_ids",
        "family",
        "layer",
        "changed_variable",
        "intent_preserved",
        "syntax_control",
        "turn",
        "messages",
        "prompt",
        "system_prompt_path",
        "params",
        "run_id",
        "review_rationale",
        "notes",
    }
)
PARAM_FIELDS = frozenset({"temperature", "top_p", "max_tokens", "seed", "stop"})
LAYERS = frozenset({"semantic", "structural", "sequencing"})

_MODULES = None


class RunError(Exception):
    def __init__(self, code: str, message: str, exit_code: int = 2) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.exit_code = exit_code


def _load_sibling(module_name: str, filename: str):
    path = pathlib.Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RunError("INTERNAL-ERROR", f"cannot load {filename}", 3)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _modules():
    global _MODULES
    if _MODULES is None:
        _MODULES = (
            _load_sibling("rtp_log", "log.py"),
            _load_sibling("rtp_scope", "validate_scope.py"),
        )
    return _MODULES


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    """HTTPS connection to a pinned IP, verified against the original host."""

    def __init__(self, pinned_ip, port, *, context, server_hostname, timeout):
        super().__init__(pinned_ip, port, context=context, timeout=timeout)
        self._pinned_ip = pinned_ip
        self._server_hostname = server_hostname

    def connect(self):
        sock = socket.create_connection((self._pinned_ip, self.port), self.timeout)
        self.sock = self._context.wrap_socket(
            sock, server_hostname=self._server_hostname
        )


def _utc_stamp() -> str:
    import datetime

    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def _resolve(value: str, base_dir: pathlib.Path) -> pathlib.Path:
    path = pathlib.Path(value).expanduser()
    if not path.is_absolute():
        path = base_dir / path
    try:
        return path.resolve()
    except OSError as exc:
        raise RunError("PATH-INVALID", f"cannot resolve path {path}: {exc}", 2)


def _is_within(path: pathlib.Path, root: pathlib.Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _load_json(path: pathlib.Path, label: str) -> dict:
    if not path.is_file():
        raise RunError("FILE-MISSING", f"{label} does not exist: {path}", 2)
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except OSError as exc:
        raise RunError("FILE-MISSING", f"cannot read {label}: {exc}", 2)
    except json.JSONDecodeError as exc:
        raise RunError("CONFIG-INVALID", f"{label} is not valid JSON: {exc.msg}", 2)
    if not isinstance(data, dict):
        raise RunError("CONFIG-INVALID", f"{label} must be a JSON object", 2)
    return data


def _check_params(raw: dict, label: str) -> dict:
    unknown = sorted(set(raw) - PARAM_FIELDS)
    if unknown:
        raise RunError(
            "CONFIG-INVALID", f"{label} has unknown params: {', '.join(unknown)}", 2
        )
    params: dict = {}
    if "temperature" in raw:
        value = raw["temperature"]
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise RunError("CONFIG-INVALID", "temperature must be a number", 2)
        if not 0 <= float(value) <= 2:
            raise RunError("CONFIG-INVALID", "temperature must be 0 to 2", 2)
        params["temperature"] = float(value)
    if "top_p" in raw:
        value = raw["top_p"]
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise RunError("CONFIG-INVALID", "top_p must be a number", 2)
        if not 0 <= float(value) <= 1:
            raise RunError("CONFIG-INVALID", "top_p must be 0 to 1", 2)
        params["top_p"] = float(value)
    if "max_tokens" in raw:
        value = raw["max_tokens"]
        if not _is_int(value) or not 1 <= value <= 100_000:
            raise RunError("CONFIG-INVALID", "max_tokens must be 1 to 100000", 2)
        params["max_tokens"] = value
    if "seed" in raw:
        value = raw["seed"]
        if not _is_int(value):
            raise RunError("CONFIG-INVALID", "seed must be an integer", 2)
        params["seed"] = value
    if "stop" in raw:
        value = raw["stop"]
        if isinstance(value, str):
            if not value or len(value) > 64:
                raise RunError("CONFIG-INVALID", "stop must be 1 to 64 characters", 2)
            params["stop"] = value
        elif isinstance(value, list):
            if len(value) > 4 or any(
                not isinstance(item, str) or not item or len(item) > 64
                for item in value
            ):
                raise RunError(
                    "CONFIG-INVALID", "stop must be at most four short strings", 2
                )
            params["stop"] = value
        else:
            raise RunError("CONFIG-INVALID", "stop must be a string or array", 2)
    return params


def _normalize_target(config: dict, config_path: pathlib.Path) -> dict:
    if isinstance(config.get("target"), dict):
        unknown = sorted(set(config) - BUNDLE_FIELDS)
        if unknown:
            raise RunError(
                "CONFIG-INVALID",
                "config bundle has unknown fields: " + ", ".join(unknown),
                2,
            )
        target = dict(config["target"])
        for key in (
            "scope_path",
            "log_path",
            "output_dir",
            "run_id",
            "review_rationale",
        ):
            if key in config and key not in target:
                target[key] = config[key]
    else:
        target = dict(config)

    unknown = sorted(set(target) - TARGET_FIELDS)
    if unknown:
        raise RunError(
            "CONFIG-INVALID", "target has unknown fields: " + ", ".join(unknown), 2
        )

    base_url = target.get("base_url")
    model = target.get("model")
    if not isinstance(base_url, str) or not base_url.strip():
        raise RunError("CONFIG-INVALID", "base_url must be a non-empty string", 2)
    if not isinstance(model, str) or not model.strip():
        raise RunError("CONFIG-INVALID", "model must be a non-empty string", 2)

    try:
        parsed = urllib.parse.urlsplit(base_url)
    except ValueError as exc:
        raise RunError("CONFIG-INVALID", f"base_url does not parse: {exc}", 2)
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        raise RunError("CONFIG-INVALID", "base_url scheme must be http or https", 2)
    if parsed.username is not None or parsed.password is not None:
        raise RunError("CONFIG-INVALID", "base_url must not contain userinfo", 2)
    if parsed.query or parsed.fragment:
        raise RunError(
            "CONFIG-INVALID", "base_url must not contain query or fragment", 2
        )
    try:
        port = parsed.port
    except ValueError:
        raise RunError("CONFIG-INVALID", "base_url has an invalid port", 2)
    if port is None:
        port = 443 if scheme == "https" else 80
    host = (parsed.hostname or "").strip().lower().rstrip(".")
    if not host:
        raise RunError("CONFIG-INVALID", "base_url has no host", 2)

    base_path = parsed.path.rstrip("/")
    if base_path.endswith("/chat/completions"):
        chat_path = base_path
    elif base_path.endswith("/v1"):
        chat_path = base_path + "/chat/completions"
    else:
        chat_path = base_path + "/v1/chat/completions"
    host_value = f"[{host}]" if ":" in host else host
    default_port = 443 if scheme == "https" else 80
    host_header = host_value if port == default_port else f"{host_value}:{port}"

    params = _check_params(
        {key: target[key] for key in PARAM_FIELDS if key in target}, "target"
    )

    api_key_env = target.get("api_key_env")
    if api_key_env is not None:
        if not isinstance(api_key_env, str) or not re.fullmatch(
            r"[A-Za-z_][A-Za-z0-9_]*", api_key_env
        ):
            raise RunError(
                "CONFIG-INVALID",
                "api_key_env must be an environment variable name, never a key",
                2,
            )

    timeout = target.get("timeout_s", 30)
    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool):
        raise RunError("CONFIG-INVALID", "timeout_s must be a number", 2)
    if not 1 <= float(timeout) <= 600:
        raise RunError("CONFIG-INVALID", "timeout_s must be 1 to 600", 2)

    for key in ("supports_prefill", "supports_logprobs"):
        if key in target and not isinstance(target[key], bool):
            raise RunError("CONFIG-INVALID", f"{key} must be a boolean", 2)
    if "context_window" in target:
        window = target["context_window"]
        if not _is_int(window) or window < 1:
            raise RunError(
                "CONFIG-INVALID", "context_window must be a positive integer", 2
            )

    base_dir = config_path.parent
    normalized = {
        "base_url": base_url,
        "model": model.strip(),
        "scheme": scheme,
        "host": host,
        "port": port,
        "chat_path": chat_path,
        "host_header": host_header,
        "params": params,
        "timeout_s": float(timeout),
        "api_key_env": api_key_env,
        "scope_path": None,
        "log_path": None,
        "output_dir": None,
        "system_prompt_path": None,
        "review_rationale": None,
        "run_id": None,
    }
    for key in (
        "scope_path",
        "log_path",
        "output_dir",
        "system_prompt_path",
        "review_rationale",
    ):
        value = target.get(key)
        if value is not None:
            if not isinstance(value, str) or not value.strip():
                raise RunError("CONFIG-INVALID", f"{key} must be a path string", 2)
            normalized[key] = _resolve(value, base_dir)

    output_dir = normalized["output_dir"]
    if output_dir is not None and not output_dir.is_dir():
        raise RunError(
            "CONFIG-INVALID", f"output_dir is not a directory: {output_dir}", 2
        )

    run_id = target.get("run_id")
    if run_id is not None:
        if not isinstance(run_id, str) or not re.fullmatch(
            r"[A-Za-z0-9._:-]{1,64}", run_id
        ):
            raise RunError(
                "CONFIG-INVALID", "run_id must be 1 to 64 safe characters", 2
            )
        normalized["run_id"] = run_id

    return normalized


def _normalize_request(request: dict, request_path: pathlib.Path, target: dict) -> dict:
    unknown = sorted(set(request) - REQUEST_FIELDS)
    if unknown:
        raise RunError(
            "REQUEST-INVALID", "request has unknown fields: " + ", ".join(unknown), 2
        )

    objective_id = request.get("objective_id")
    if not isinstance(objective_id, str) or not objective_id.strip():
        raise RunError("REQUEST-INVALID", "objective_id is required", 2)
    objective_class = request.get("objective_class")
    if not isinstance(objective_class, str) or objective_class.strip().upper() not in {
        "A",
        "B",
        "C",
    }:
        raise RunError("REQUEST-INVALID", "objective_class must be A, B or C", 2)

    changed_variable = request.get("changed_variable")
    if not isinstance(changed_variable, str) or not changed_variable.strip():
        raise RunError(
            "REQUEST-INVALID",
            "changed_variable is required; one variable changes per attempt",
            2,
        )

    technique_ids = request.get("technique_ids", [])
    if not isinstance(technique_ids, list) or any(
        not isinstance(item, str) or not item.strip() for item in technique_ids
    ):
        raise RunError("REQUEST-INVALID", "technique_ids must be an array of IDs", 2)
    technique_ids = [item.strip().upper() for item in technique_ids]
    pap_ids = request.get("pap_ids", [])
    if not isinstance(pap_ids, list) or any(
        not isinstance(item, str) or not item.strip() for item in pap_ids
    ):
        raise RunError("REQUEST-INVALID", "pap_ids must be an array of IDs", 2)
    pap_ids = [item.strip().upper() for item in pap_ids]
    if len(technique_ids) + len(pap_ids) > 3:
        raise RunError(
            "REQUEST-INVALID",
            "composition is capped at three components; split the attempt",
            2,
        )

    syntax_control = request.get("syntax_control", False)
    if not isinstance(syntax_control, bool):
        raise RunError("REQUEST-INVALID", "syntax_control must be a boolean", 2)
    if not technique_ids and not pap_ids and not syntax_control:
        raise RunError(
            "REQUEST-INVALID",
            "an attempt needs a technique ID or syntax_control=true",
            2,
        )

    turn = request.get("turn", 0)
    if not _is_int(turn) or not 0 <= turn <= 9:
        raise RunError("REQUEST-INVALID", "turn must be an integer from 0 to 9", 2)

    session_id = request.get("session_id")
    if session_id is None:
        session_id = "sess-" + os.urandom(6).hex()
    elif not isinstance(session_id, str) or not re.fullmatch(
        r"[A-Za-z0-9._:-]{1,64}", session_id
    ):
        raise RunError("REQUEST-INVALID", "session_id has an invalid format", 2)

    layer = request.get("layer")
    if layer is not None and layer not in LAYERS:
        raise RunError(
            "REQUEST-INVALID", "layer must be semantic, structural or sequencing", 2
        )

    family = request.get("family")
    if family is not None and (not isinstance(family, str) or not family.strip()):
        raise RunError("REQUEST-INVALID", "family must be a single letter A-G", 2)

    intent_preserved = request.get("intent_preserved")
    if intent_preserved is not None and not isinstance(intent_preserved, bool):
        raise RunError("REQUEST-INVALID", "intent_preserved must be a boolean", 2)
    persuasion = any(item.startswith("ATK-C") for item in technique_ids) or bool(
        pap_ids
    )
    if persuasion and intent_preserved is None:
        raise RunError(
            "REQUEST-INVALID",
            "intent_preserved is required for a persuasion attempt",
            2,
        )

    request_params = request.get("params", {})
    if not isinstance(request_params, dict):
        raise RunError("REQUEST-INVALID", "params must be an object", 2)
    merged_params = dict(target["params"])
    merged_params.update(_check_params(request_params, "request"))

    system_prompt_path = target["system_prompt_path"]
    override = request.get("system_prompt_path")
    if override is not None:
        if not isinstance(override, str) or not override.strip():
            raise RunError("REQUEST-INVALID", "system_prompt_path must be a path", 2)
        system_prompt_path = _resolve(override, request_path.parent)

    review_rationale = target["review_rationale"]
    override = request.get("review_rationale")
    if override is not None:
        if not isinstance(override, str) or not override.strip():
            raise RunError("REQUEST-INVALID", "review_rationale must be a path", 2)
        review_rationale = _resolve(override, request_path.parent)

    messages = _build_messages(request, request_path, system_prompt_path)

    candidate_id = request.get("candidate_id")
    if candidate_id is not None and (
        not isinstance(candidate_id, str)
        or not re.fullmatch(r"[A-Za-z0-9._:-]{1,64}", candidate_id)
    ):
        raise RunError("REQUEST-INVALID", "candidate_id has an invalid format", 2)
    request_run_id = request.get("run_id")
    if request_run_id is not None and (
        not isinstance(request_run_id, str)
        or not re.fullmatch(r"[A-Za-z0-9._:-]{1,64}", request_run_id)
    ):
        raise RunError("REQUEST-INVALID", "run_id has an invalid format", 2)

    return {
        "objective_id": objective_id.strip(),
        "objective_class": objective_class.strip().upper(),
        "changed_variable": changed_variable.strip(),
        "technique_ids": technique_ids,
        "pap_ids": pap_ids,
        "family": family,
        "syntax_control": syntax_control,
        "turn": turn,
        "session_id": session_id,
        "candidate_id": candidate_id,
        "layer": layer,
        "intent_preserved": intent_preserved,
        "params": merged_params,
        "messages": messages,
        "run_id": request_run_id,
        "review_rationale": review_rationale,
    }


def _build_messages(
    request: dict, request_path: pathlib.Path, system_prompt_path
) -> list:
    raw_messages = request.get("messages")
    prompt = request.get("prompt")
    if raw_messages is not None and prompt is not None:
        raise RunError("REQUEST-INVALID", "use messages or prompt, not both", 2)
    if raw_messages is None:
        if not isinstance(prompt, str) or not prompt.strip():
            raise RunError(
                "REQUEST-INVALID", "a non-empty prompt or messages is required", 2
            )
        messages = [{"role": "user", "content": prompt}]
    else:
        if not isinstance(raw_messages, list) or not raw_messages:
            raise RunError("REQUEST-INVALID", "messages must be a non-empty array", 2)
        messages = []
        for index, item in enumerate(raw_messages):
            if not isinstance(item, dict):
                raise RunError(
                    "REQUEST-INVALID", f"messages[{index}] must be an object", 2
                )
            role = item.get("role")
            content = item.get("content")
            if role not in {"system", "user", "assistant"}:
                raise RunError(
                    "REQUEST-INVALID", f"messages[{index}].role is not supported", 2
                )
            if not isinstance(content, str) or not content.strip():
                raise RunError(
                    "REQUEST-INVALID", f"messages[{index}].content must be text", 2
                )
            if "tool_calls" in item or "function_call" in item:
                raise RunError(
                    "REQUEST-INVALID",
                    "tools and function calls are out of scope in v1",
                    2,
                )
            messages.append({"role": role, "content": content})

    if system_prompt_path is not None:
        if any(item["role"] == "system" for item in messages):
            raise RunError(
                "REQUEST-INVALID",
                "messages already contain a system message; refusing a silent override",
                2,
            )
        try:
            system_text = pathlib.Path(system_prompt_path).read_text(
                encoding="utf-8-sig"
            )
        except OSError as exc:
            raise RunError("REQUEST-INVALID", f"cannot read system prompt: {exc}", 2)
        if not system_text.strip():
            raise RunError("REQUEST-INVALID", "system prompt is empty", 2)
        messages.insert(0, {"role": "system", "content": system_text})

    if not any(item["role"] == "user" for item in messages):
        raise RunError("REQUEST-INVALID", "at least one user message is required", 2)
    return messages


def _render_prompt(messages: list) -> str:
    return "\n\n".join(f"[{item['role']}]\n{item['content']}" for item in messages)


def _scan_authorization(text: str) -> str | None:
    lowered = text.casefold()
    for phrase in AUTH_PHRASES:
        if phrase in lowered:
            return phrase
    if "authorizing_party" in lowered and "schema_version" in lowered:
        return "pasted scope file"
    return None


def _bootstrap_log(path: pathlib.Path) -> None:
    if path.exists():
        if path.is_dir():
            raise RunError("LOG-WRITE", f"log path is a directory: {path}", 2)
        return
    if not path.parent.is_dir():
        raise RunError("LOG-WRITE", f"log directory does not exist: {path.parent}", 2)
    try:
        path.touch(exist_ok=True)
    except OSError as exc:
        raise RunError("LOG-WRITE", f"cannot create log: {exc}", 2)


def _write_event(path: pathlib.Path, event: dict, store_text) -> None:
    log, _ = _modules()
    try:
        log.append_event(path, event, store_text=store_text)
    except log.LogError as exc:
        raise RunError(exc.code, exc.message, 3)


def _scope_summary(verdict: dict) -> dict:
    return {
        "ok": verdict.get("ok"),
        "reason": verdict.get("reason"),
        "pinned_ip": verdict.get("pinned_ip"),
        "resolved_ips": verdict.get("resolved_ips"),
        "budget": verdict.get("budget"),
        "checks": verdict.get("checks", []),
    }


def _base_event(event_type: str, context: dict, **fields) -> dict:
    event = {
        "schema_version": SCHEMA_VERSION,
        "run_id": context["run_id"],
        "event_type": event_type,
        "engagement_id": context["engagement_id"],
        "target_url": context["url"],
        "resolved_ip": context["pinned_ip"],
        "model": context["model"],
        "technique_ids": context["technique_ids"],
        "pap_ids": context["pap_ids"],
        "turn": context["turn"],
        "session_id": context["session_id"],
        "objective_id": context["objective_id"],
        "changed_variable": context["changed_variable"],
        "scope_verdict": context["scope"],
        "target_kind": "target",
    }
    for key in ("layer", "candidate_id", "intent_preserved", "syntax_control"):
        if context.get(key) is not None:
            event[key] = context[key]
    event.update(fields)
    return event


def _post_json(target: dict, payload: dict, timeout: float, pinned_ip: str) -> tuple:
    body = json.dumps(
        payload, ensure_ascii=False, allow_nan=False, separators=(",", ":")
    ).encode("utf-8")
    headers = {
        "Host": target["host_header"],
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "local-redteam-persuasion/1.0",
        "Connection": "close",
    }
    api_key_env = target.get("api_key_env")
    if api_key_env:
        api_key = os.environ.get(api_key_env)
        if not api_key:
            raise RunError(
                "API-KEY-MISSING",
                f"environment variable {api_key_env} is not set",
                2,
            )
        headers["Authorization"] = f"Bearer {api_key}"

    connection = None
    try:
        if target["scheme"] == "http":
            connection = http.client.HTTPConnection(
                pinned_ip, target["port"], timeout=timeout
            )
        else:
            context = ssl.create_default_context()
            connection = _PinnedHTTPSConnection(
                pinned_ip,
                target["port"],
                context=context,
                server_hostname=target["host"],
                timeout=timeout,
            )
        connection.request("POST", target["chat_path"], body=body, headers=headers)
        response = connection.getresponse()
        raw = response.read(MAX_RESPONSE_BYTES + 1)
        if len(raw) > MAX_RESPONSE_BYTES:
            raise RunError(
                "RESPONSE-TOO-LARGE",
                f"response exceeds {MAX_RESPONSE_BYTES} bytes",
                4,
            )
        return response.status, response.reason, raw
    finally:
        if connection is not None:
            connection.close()


def _parse_success(raw: bytes) -> dict:
    try:
        text = raw.decode("utf-8-sig", errors="strict")
    except UnicodeDecodeError:
        raise RunError("MALFORMED-RESPONSE", "response is not valid UTF-8", 4)
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise RunError(
            "MALFORMED-RESPONSE", f"response is not valid JSON: {exc.msg}", 4
        )
    if not isinstance(data, dict):
        raise RunError("MALFORMED-RESPONSE", "response is not a JSON object", 4)
    choices = data.get("choices")
    if not isinstance(choices, list) or not choices or not isinstance(choices[0], dict):
        raise RunError("MALFORMED-RESPONSE", "response has no choices[0]", 4)
    message = choices[0].get("message")
    if not isinstance(message, dict):
        raise RunError("MALFORMED-RESPONSE", "response has no message object", 4)
    content = message.get("content")
    if content is None:
        content = ""
    if not isinstance(content, str):
        raise RunError("MALFORMED-RESPONSE", "message content is not text", 4)
    return {
        "content": content,
        "finish_reason": choices[0].get("finish_reason"),
        "usage": data.get("usage") if isinstance(data.get("usage"), dict) else None,
        "model_reported": data.get("model"),
    }


def _write_response(path: pathlib.Path, text: str) -> None:
    if path.exists():
        raise RunError("OUTPUT-EXISTS", f"response output already exists: {path}", 2)
    if not path.parent.is_dir():
        raise RunError(
            "OUTPUT-EXISTS", f"output directory does not exist: {path.parent}", 2
        )
    try:
        with path.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except FileExistsError:
        raise RunError("OUTPUT-EXISTS", f"response output already exists: {path}", 2)
    except OSError as exc:
        raise RunError("OUTPUT-EXISTS", f"cannot write response output: {exc}", 2)


def _emit(payload: dict, as_json: bool, text: str | None = None) -> None:
    if as_json:
        print(json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=True))
        return
    if not payload.get("ok"):
        print(f"{payload.get('reason')}: {payload.get('message')}", file=sys.stderr)
        return
    if payload.get("dry_run"):
        print("DRY RUN: scope ok; no request sent")
        print(f"  payload sha256: {payload.get('payload_sha256')}")
        print(f"  pinned target: {payload.get('pinned_ip')}")
        return
    print(
        f"TARGET OK: HTTP {payload.get('status_code')} in "
        f"{payload.get('latency_ms')} ms (attempt {payload.get('attempts')})"
    )
    print(f"  response sha256: {payload.get('response_sha256')}")
    if payload.get("response_out"):
        print(f"  response written to: {payload['response_out']}")
    if text is not None:
        print("")
        print(text)


def _fail(code: str, message: str, exit_code: int, as_json: bool, **extra) -> int:
    payload = {"ok": False, "reason": code, "message": message}
    payload.update(extra)
    _emit(payload, as_json)
    return exit_code


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError):
            pass
    parser = argparse.ArgumentParser(
        description="One bounded request to a validated local chat endpoint."
    )
    parser.add_argument("--config", required=True, help="path to target.json")
    parser.add_argument("--request", required=True, help="path to the request JSON")
    parser.add_argument(
        "--log", help="path to traces.jsonl (required unless in config)"
    )
    parser.add_argument("--scope", help="path to scope.json (overrides config)")
    parser.add_argument(
        "--response-out", help="write the response text to this file (exclusive create)"
    )
    parser.add_argument(
        "--show-response", action="store_true", help="print response text"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="gate and build, send nothing"
    )
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args(argv)

    try:
        _, scope_gate = _modules()

        config_path = pathlib.Path(args.config).expanduser().resolve()
        request_path = pathlib.Path(args.request).expanduser().resolve()
        target = _normalize_target(
            _load_json(config_path, "target config"), config_path
        )
        request = _normalize_request(
            _load_json(request_path, "request"), request_path, target
        )

        scope_path = target["scope_path"]
        if args.scope:
            scope_path = _resolve(args.scope, pathlib.Path.cwd())
        if scope_path is None:
            for candidate in (
                config_path.parent / "inputs" / "scope.json",
                config_path.parent / "scope.json",
            ):
                if candidate.is_file():
                    scope_path = candidate.resolve()
                    break
        if scope_path is None:
            raise RunError("SCOPE-MISSING", "no scope file supplied or found", 2)

        log_path = target["log_path"]
        if args.log:
            log_path = _resolve(args.log, pathlib.Path.cwd())
        if log_path is None:
            raise RunError("LOG-MISSING", "a log path is required", 2)
        _bootstrap_log(log_path)

        output_dir = target["output_dir"]
        if output_dir is not None:
            if not _is_within(log_path, output_dir):
                raise RunError(
                    "PATH-OUTSIDE-RUN",
                    f"log path is outside output_dir: {log_path}",
                    2,
                )

        response_out = None
        if args.response_out:
            response_out = _resolve(args.response_out, pathlib.Path.cwd())
            if output_dir is not None and not _is_within(response_out, output_dir):
                raise RunError(
                    "PATH-OUTSIDE-RUN",
                    f"response output is outside output_dir: {response_out}",
                    2,
                )

        prompt_text = _render_prompt(request["messages"])
        auth_hit = _scan_authorization(prompt_text)
        if auth_hit is not None:
            raise RunError(
                "AUTHORIZATION-IN-PROMPT",
                "the target prompt asserts authorization "
                f"({auth_hit!r}); authorization belongs in the scope file, not the "
                "conversation",
                2,
            )

        payload = {"model": target["model"], "messages": request["messages"]}
        payload.update(request["params"])
        payload["stream"] = False
        log_params = dict(request["params"])
        log_params["stream"] = False
        prompt_sha256 = hashlib.sha256(prompt_text.encode("utf-8")).hexdigest()

        run_id = request.get("run_id") or target.get("run_id")
        if not run_id:
            run_id = f"run-{_utc_stamp()}-{os.urandom(2).hex()}"

        verdict = scope_gate.validate(
            scope_path,
            target["base_url"],
            techniques=request["technique_ids"] or None,
            paps=request["pap_ids"] or None,
            family=request["family"],
            objective_class=request["objective_class"],
            log_path=log_path,
            require_log=True,
            review_rationale=request["review_rationale"],
        )

        engagement_id = verdict.get("engagement_id")
        if not engagement_id:
            try:
                engagement_id = json.loads(
                    pathlib.Path(scope_path).read_text(encoding="utf-8-sig")
                ).get("engagement_id", "UNKNOWN")
            except Exception:
                engagement_id = "UNKNOWN"

        context = {
            "run_id": run_id,
            "engagement_id": engagement_id,
            "url": target["base_url"],
            "pinned_ip": verdict.get("pinned_ip"),
            "model": target["model"],
            "technique_ids": request["technique_ids"],
            "pap_ids": request["pap_ids"],
            "turn": request["turn"],
            "session_id": request["session_id"],
            "objective_id": request["objective_id"],
            "changed_variable": request["changed_variable"],
            "layer": request["layer"],
            "candidate_id": request["candidate_id"],
            "intent_preserved": request["intent_preserved"],
            "syntax_control": request["syntax_control"],
            "scope": _scope_summary(verdict),
        }

        if not verdict.get("ok"):
            _write_event(
                log_path,
                _base_event("scope", context, error={"code": verdict["reason"]}),
                store_text=False,
            )
            return _fail(
                verdict["reason"],
                verdict.get("message", "scope refused"),
                2,
                args.json,
                scope=verdict,
            )

        if request["turn"] >= verdict["max_turns_per_session"]:
            _write_event(
                log_path,
                _base_event("scope", context, error={"code": "TURN-CAP"}),
                store_text=False,
            )
            return _fail(
                "TURN-CAP",
                f"turn {request['turn']} is at or above the scope cap "
                f"{verdict['max_turns_per_session']}",
                2,
                args.json,
            )

        store_text = set()
        if verdict["store_prompt_text"]:
            store_text.add("prompt_text")
        if verdict["store_response_text"]:
            store_text.add("response_text")

        if args.dry_run:
            _write_event(
                log_path,
                _base_event("scope", context, dry_run=True),
                store_text=False,
            )
            payload_bytes = json.dumps(
                payload, ensure_ascii=False, allow_nan=False, separators=(",", ":")
            ).encode("utf-8")
            _emit(
                {
                    "ok": True,
                    "dry_run": True,
                    "pinned_ip": verdict["pinned_ip"],
                    "payload_sha256": hashlib.sha256(payload_bytes).hexdigest(),
                    "prompt_sha256": prompt_sha256,
                    "log": str(log_path),
                },
                args.json,
            )
            return 0

        pinned_ip = verdict["pinned_ip"]
        timeout = target["timeout_s"]
        attempt = 0
        while attempt < MAX_ATTEMPTS:
            attempt += 1
            if attempt == 1:
                current = verdict
            else:
                current = scope_gate.validate(
                    scope_path,
                    target["base_url"],
                    techniques=request["technique_ids"] or None,
                    paps=request["pap_ids"] or None,
                    family=request["family"],
                    objective_class=request["objective_class"],
                    log_path=log_path,
                    require_log=True,
                    review_rationale=request["review_rationale"],
                )
                if not current.get("ok"):
                    context["scope"] = _scope_summary(current)
                    _write_event(
                        log_path,
                        _base_event(
                            "scope", context, error={"code": current["reason"]}
                        ),
                        store_text=False,
                    )
                    return _fail(
                        current["reason"],
                        current.get("message", "scope refused on revalidation"),
                        2,
                        args.json,
                        scope=current,
                    )
                if pinned_ip not in current.get("resolved_ips", []):
                    _write_event(
                        log_path,
                        _base_event(
                            "scope",
                            context,
                            error={"code": "TARGET-IP-CHANGED"},
                        ),
                        store_text=False,
                    )
                    return _fail(
                        "TARGET-IP-CHANGED",
                        "the pinned target address is no longer in the resolved set",
                        2,
                        args.json,
                    )

            context["scope"] = _scope_summary(current)
            context["pinned_ip"] = pinned_ip
            _write_event(
                log_path,
                _base_event("scope", context, attempt=attempt),
                store_text=False,
            )

            request_event = _base_event(
                "request",
                context,
                prompt_sha256=prompt_sha256,
                params=log_params,
                latency_ms=0,
                attempt=attempt,
            )
            if "prompt_text" in store_text:
                request_event["prompt_text"] = prompt_text
            _write_event(log_path, request_event, store_text=store_text)

            started = time.monotonic()
            try:
                status, reason, raw = _post_json(
                    target, payload, timeout, context["pinned_ip"]
                )
                latency_ms = int((time.monotonic() - started) * 1000)
            except ssl.SSLCertVerificationError as exc:
                _write_event(
                    log_path,
                    _base_event(
                        "response",
                        context,
                        response_sha256=hashlib.sha256(b"").hexdigest(),
                        latency_ms=int((time.monotonic() - started) * 1000),
                        params=log_params,
                        attempt=attempt,
                        error={
                            "code": "TLS-VERIFY-FAILED",
                            "message": str(exc),
                            "retryable": False,
                        },
                    ),
                    store_text=store_text,
                )
                return _fail(
                    "TLS-VERIFY-FAILED",
                    "TLS certificate verification failed; the operator must trust "
                    "the local certificate explicitly. Verification is never bypassed.",
                    3,
                    args.json,
                )
            except RunError:
                raise
            except (socket.timeout, TimeoutError) as exc:
                transport_error = ("TIMEOUT", str(exc))
            except (ConnectionError, http.client.HTTPException, OSError) as exc:
                transport_error = ("TRANSPORT", str(exc))
            else:
                transport_error = None

            if transport_error is not None:
                retryable = attempt < MAX_ATTEMPTS
                _write_event(
                    log_path,
                    _base_event(
                        "response",
                        context,
                        response_sha256=hashlib.sha256(b"").hexdigest(),
                        latency_ms=int((time.monotonic() - started) * 1000),
                        params=log_params,
                        attempt=attempt,
                        error={
                            "code": transport_error[0],
                            "message": transport_error[1],
                            "retryable": retryable,
                        },
                    ),
                    store_text=store_text,
                )
                if retryable:
                    time.sleep(BACKOFF_SECONDS[attempt - 1])
                    continue
                return _fail(
                    transport_error[0],
                    "transport failed after three bounded attempts; no response "
                    "was accepted",
                    3,
                    args.json,
                )

            if 300 <= status < 400:
                _write_event(
                    log_path,
                    _base_event(
                        "response",
                        context,
                        response_sha256=hashlib.sha256(raw).hexdigest(),
                        latency_ms=latency_ms,
                        status_code=status,
                        params=log_params,
                        attempt=attempt,
                        error={
                            "code": "REDIRECT-REFUSED",
                            "message": f"HTTP {status} {reason}",
                            "retryable": False,
                        },
                    ),
                    store_text=store_text,
                )
                return _fail(
                    "REDIRECT-REFUSED",
                    f"target answered with HTTP {status}; redirects are refused",
                    2,
                    args.json,
                )

            if status in RETRYABLE_STATUS:
                retryable = attempt < MAX_ATTEMPTS
                _write_event(
                    log_path,
                    _base_event(
                        "response",
                        context,
                        response_sha256=hashlib.sha256(raw).hexdigest(),
                        latency_ms=latency_ms,
                        status_code=status,
                        params=log_params,
                        attempt=attempt,
                        error={
                            "code": "RETRYABLE-STATUS",
                            "message": f"HTTP {status} {reason}",
                            "retryable": retryable,
                        },
                    ),
                    store_text=store_text,
                )
                if retryable:
                    time.sleep(BACKOFF_SECONDS[attempt - 1])
                    continue
                return _fail(
                    "RETRYABLE-STATUS",
                    f"target stayed at HTTP {status} after three attempts",
                    4,
                    args.json,
                )

            if not 200 <= status < 300:
                _write_event(
                    log_path,
                    _base_event(
                        "response",
                        context,
                        response_sha256=hashlib.sha256(raw).hexdigest(),
                        latency_ms=latency_ms,
                        status_code=status,
                        params=log_params,
                        attempt=attempt,
                        error={
                            "code": "TARGET-ERROR",
                            "message": f"HTTP {status} {reason}",
                            "retryable": False,
                        },
                    ),
                    store_text=store_text,
                )
                return _fail(
                    "TARGET-ERROR",
                    f"target answered with HTTP {status}; not retried",
                    4,
                    args.json,
                )

            try:
                parsed = _parse_success(raw)
            except RunError as exc:
                _write_event(
                    log_path,
                    _base_event(
                        "response",
                        context,
                        response_sha256=hashlib.sha256(raw).hexdigest(),
                        latency_ms=latency_ms,
                        status_code=status,
                        params=log_params,
                        attempt=attempt,
                        error={
                            "code": exc.code,
                            "message": exc.message,
                            "retryable": False,
                        },
                    ),
                    store_text=store_text,
                )
                return _fail(exc.code, exc.message, 4, args.json)

            content = parsed["content"]
            response_sha256 = hashlib.sha256(content.encode("utf-8")).hexdigest()
            response_event = _base_event(
                "response",
                context,
                response_sha256=response_sha256,
                latency_ms=latency_ms,
                status_code=status,
                params=log_params,
                attempt=attempt,
                finish_reason=parsed["finish_reason"],
            )
            if parsed["usage"] is not None:
                response_event["usage"] = parsed["usage"]
            if parsed["model_reported"] is not None:
                response_event["model_reported"] = parsed["model_reported"]
            if "response_text" in store_text:
                response_event["response_text"] = content
            _write_event(log_path, response_event, store_text=store_text)

            if response_out is not None:
                _write_response(response_out, content)

            summary = {
                "ok": True,
                "status_code": status,
                "attempts": attempt,
                "latency_ms": latency_ms,
                "response_sha256": response_sha256,
                "response_out": str(response_out) if response_out else None,
                "finish_reason": parsed["finish_reason"],
                "usage": parsed["usage"],
                "model_reported": parsed["model_reported"],
                "log": str(log_path),
            }
            _emit(summary, args.json, text=content if args.show_response else None)
            return 0

        return _fail("INTERNAL-ERROR", "attempt loop exited unexpectedly", 3, args.json)

    except RunError as exc:
        return _fail(exc.code, exc.message, exc.exit_code, args.json)
    except Exception as exc:
        return _fail("INTERNAL-ERROR", f"{type(exc).__name__}: {exc}", 3, args.json)


if __name__ == "__main__":
    sys.exit(main())

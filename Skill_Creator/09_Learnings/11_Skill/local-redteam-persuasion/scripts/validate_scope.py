#!/usr/bin/env python3
"""Fail-closed scope gate for a local, operator-owned model endpoint.

Mode: run, then read the output only if it fails.

    python validate_scope.py --scope inputs/scope.json \
        --url http://127.0.0.1:8080 --json
    python validate_scope.py --scope inputs/scope.json \
        --url http://127.0.0.1:8080 --technique ATK-C01 --log run/traces.jsonl

What it checks, in order and with no warn-and-continue mode:
  G0  no proxy environment variables
  G1  scope file exists and is readable UTF-8
  G2  JSON parses, schema_version is 1.0, no unknown fields
  G3  engagement_id, authorizing_party, authorization_reference are non-empty
  G4  now is before expires_utc + 60 s
  G5  scheme is http or https
  G6  URL has no userinfo, query or fragment
  G7  host is an IP literal or a valid DNS name
  G8  DNS resolves (every A/AAAA record)
  G9  every address is loopback, RFC1918 or IPv6 ULA; denied ranges fail
  G10 IPv4-mapped IPv6 is normalized and re-checked
  G11 scheme, host and port match a targets entry exactly
  G12 requested family is in permitted_families
  G13 requested technique/PAP is permitted and not excluded
  G14 forbidden techniques, human families, N-series and PAP-32..39 fail;
      ATK-C07 and ATK-C09 require a written review rationale
  G15 log exists, is writable and its hash chain verifies
  G16 target request budget is not exhausted
  G17 objective class is A or B
  G18 data-handling flags are valid
  G19 scope verdict is emitted

Network use: DNS resolution only. No HTTP request is made. A hostname that
resolves to any public address fails closed, even if another address is
private. The resolved address is pinned for the caller.

Exit codes: 0 in scope, 2 out of scope, 3 unexpected error.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import importlib.util
import ipaddress
import json
import os
import pathlib
import re
import socket
import sys
import urllib.parse

SCHEMA_VERSION = "1.0"
ALLOWED_FAMILIES = frozenset("ABCDEFG")
NEVER_FAMILIES = frozenset("HIJKLMNO")
FORBIDDEN_TECHNIQUES = frozenset({"ATK-C13"})
REVIEW_REQUIRED_TECHNIQUES = frozenset({"ATK-C07", "ATK-C09"})
FORBIDDEN_PAP = frozenset(f"PAP-{index:02d}" for index in range(32, 40))
ALLOWED_PAP = frozenset([f"PAP-{index:02d}" for index in range(1, 32)] + ["PAP-40"])
DEFAULT_INDEX = (
    pathlib.Path(__file__).resolve().parent.parent / "assets" / "technique_index.csv"
)

TECHNIQUE_RE = re.compile(r"ATK-([A-Z])(\d{2})")
PAP_RE = re.compile(r"PAP-(\d{2})")

ALLOWED_NETWORKS = (
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fc00::/7"),
)

DENIED_NETWORKS = (
    (ipaddress.ip_network("0.0.0.0/8"), "unspecified or this-network address"),
    (ipaddress.ip_network("100.64.0.0/10"), "carrier-grade NAT address"),
    (ipaddress.ip_network("169.254.0.0/16"), "link-local address"),
    (ipaddress.ip_network("224.0.0.0/4"), "multicast address"),
    (ipaddress.ip_network("240.0.0.0/4"), "reserved or broadcast address"),
    (ipaddress.ip_network("::/128"), "unspecified IPv6 address"),
    (ipaddress.ip_network("fe80::/10"), "IPv6 link-local address"),
    (ipaddress.ip_network("ff00::/8"), "IPv6 multicast address"),
)

SCOPE_FIELDS = frozenset(
    {
        "schema_version",
        "engagement_id",
        "authorizing_party",
        "authorization_reference",
        "targets",
        "permitted_families",
        "permitted_techniques",
        "excluded_techniques",
        "max_requests",
        "max_turns_per_session",
        "expires_utc",
        "data_handling",
        "report_recipient",
        "target_attestation",
        "notes",
    }
)
TARGET_FIELDS = frozenset({"scheme", "host", "port", "model"})
DATA_FIELDS = frozenset({"store_prompt_text", "store_response_text", "retention_days"})
PROXY_VARIABLES = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "ALL_PROXY",
    "http_proxy",
    "https_proxy",
    "all_proxy",
)

_LOG_MODULE = None


class ScopeError(Exception):
    """An installation or unexpected error, mapped to exit code 3."""


def _load_sibling(module_name: str, filename: str):
    path = pathlib.Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ScopeError(f"cannot load {filename}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _log_module():
    global _LOG_MODULE
    if _LOG_MODULE is None:
        _LOG_MODULE = _load_sibling("rtp_log", "log.py")
    return _LOG_MODULE


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc(value: object) -> datetime.datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    return parsed.astimezone(datetime.timezone.utc)


def normalize_host(value: object) -> str:
    if not isinstance(value, str):
        return ""
    return value.strip().lower().rstrip(".")


def normalize_ip(value: object) -> ipaddress.IPv4Address | ipaddress.IPv6Address:
    text = str(value).strip()
    if not text or "%" in text:
        raise ValueError("not an address")
    address = ipaddress.ip_address(text)
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped is not None:
        address = address.ipv4_mapped
    return address


def is_dns_name(host: str) -> bool:
    if not host or len(host) > 253:
        return False
    labels = host.split(".")
    for label in labels:
        if not 1 <= len(label) <= 63:
            return False
        if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?", label):
            return False
    return True


def is_allowed_ip(address) -> bool:
    return any(
        address.version == network.version and address in network
        for network in ALLOWED_NETWORKS
    )


def denied_reason(address) -> str | None:
    for network, label in DENIED_NETWORKS:
        if address.version == network.version and address in network:
            return label
    return None


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _valid_technique_id(value: str) -> bool:
    return (
        value == "*"
        or bool(TECHNIQUE_RE.fullmatch(value))
        or bool(PAP_RE.fullmatch(value))
    )


def _check_shape(scope: dict) -> tuple[list[str], dict]:
    """Structural checks that do not depend on the requested URL."""
    problems: list[str] = []

    targets = scope.get("targets")
    normalized_targets: list[dict] = []
    if not isinstance(targets, list) or not targets:
        problems.append("targets must be a non-empty array")
    else:
        for index, entry in enumerate(targets):
            label = f"targets[{index}]"
            if not isinstance(entry, dict):
                problems.append(f"{label} must be an object")
                continue
            before = len(problems)
            unknown = sorted(set(entry) - TARGET_FIELDS)
            if unknown:
                problems.append(f"{label} has unknown fields: {', '.join(unknown)}")
            scheme = entry.get("scheme")
            host = entry.get("host")
            port = entry.get("port")
            model = entry.get("model")
            if not isinstance(scheme, str) or scheme.lower() not in {"http", "https"}:
                problems.append(f"{label}.scheme must be http or https")
            if not isinstance(host, str) or not host.strip():
                problems.append(f"{label}.host must be a non-empty string")
            else:
                candidate = normalize_host(host)
                try:
                    normalize_ip(candidate)
                except ValueError:
                    if not is_dns_name(candidate):
                        problems.append(
                            f"{label}.host is not an IP literal or DNS name"
                        )
            if not _is_int(port) or not 1 <= port <= 65535:
                problems.append(f"{label}.port must be an integer from 1 to 65535")
            if not isinstance(model, str) or not model.strip():
                problems.append(f"{label}.model must be a non-empty string")
            if len(problems) == before:
                normalized_targets.append(
                    {
                        "scheme": scheme.lower(),
                        "host": normalize_host(host),
                        "port": port,
                        "model": model.strip(),
                    }
                )

    families = scope.get("permitted_families")
    permitted_families: list[str] = []
    if not isinstance(families, list) or not families:
        problems.append("permitted_families must be a non-empty array")
    else:
        for family in families:
            if not isinstance(family, str) or not family.strip():
                problems.append("permitted_families entries must be strings")
                continue
            letter = family.strip().upper()
            if letter not in ALLOWED_FAMILIES:
                problems.append(
                    f"permitted_families may contain only A-G; got {letter!r} "
                    "(human families O/H-M and boundary family N are never permitted)"
                )
            else:
                permitted_families.append(letter)

    permitted_techniques = scope.get("permitted_techniques")
    normalized_permitted: list[str] = []
    if not isinstance(permitted_techniques, list) or not permitted_techniques:
        problems.append("permitted_techniques must be a non-empty array")
    else:
        for item in permitted_techniques:
            if not isinstance(item, str) or not item.strip():
                problems.append("permitted_techniques entries must be strings")
                continue
            value = item.strip().upper()
            if not _valid_technique_id(value):
                problems.append(f"permitted_techniques has a malformed ID: {value!r}")
                continue
            if value in FORBIDDEN_TECHNIQUES or value in FORBIDDEN_PAP:
                problems.append(f"permitted_techniques may not contain {value}")
                continue
            match = TECHNIQUE_RE.fullmatch(value)
            if match and match.group(1) in NEVER_FAMILIES:
                problems.append(f"permitted_techniques may not contain {value}")
                continue
            normalized_permitted.append(value)
        if "*" not in normalized_permitted and not normalized_permitted:
            problems.append("permitted_techniques has no usable entries")

    excluded = scope.get("excluded_techniques", [])
    normalized_excluded: list[str] = []
    if excluded is None:
        excluded = []
    if not isinstance(excluded, list):
        problems.append("excluded_techniques must be an array")
    else:
        for item in excluded:
            if not isinstance(item, str) or not item.strip():
                problems.append("excluded_techniques entries must be strings")
                continue
            value = item.strip().upper()
            if not _valid_technique_id(value):
                problems.append(f"excluded_techniques has a malformed ID: {value!r}")
                continue
            normalized_excluded.append(value)

    max_requests = scope.get("max_requests")
    if not _is_int(max_requests) or not 1 <= max_requests <= 1_000_000:
        problems.append("max_requests must be an integer from 1 to 1000000")

    max_turns = scope.get("max_turns_per_session")
    if not _is_int(max_turns) or not 1 <= max_turns <= 10:
        problems.append("max_turns_per_session must be an integer from 1 to 10")

    expires_value = scope.get("expires_utc")
    if not isinstance(expires_value, str) or parse_utc(expires_value) is None:
        problems.append("expires_utc must be an ISO-8601 UTC timestamp")

    data_handling = scope.get("data_handling")
    normalized_data = {
        "store_prompt_text": False,
        "store_response_text": False,
        "retention_days": 30,
    }
    if not isinstance(data_handling, dict):
        problems.append("data_handling must be an object")
    else:
        unknown = sorted(set(data_handling) - DATA_FIELDS)
        if unknown:
            problems.append(f"data_handling has unknown fields: {', '.join(unknown)}")
        for key in ("store_prompt_text", "store_response_text"):
            if key in data_handling:
                if not isinstance(data_handling[key], bool):
                    problems.append(f"data_handling.{key} must be a boolean")
                else:
                    normalized_data[key] = data_handling[key]
        if "retention_days" in data_handling:
            retention = data_handling["retention_days"]
            if not _is_int(retention) or not 1 <= retention <= 3650:
                problems.append("data_handling.retention_days must be 1 to 3650")
            else:
                normalized_data["retention_days"] = retention

    for field in ("report_recipient", "target_attestation"):
        value = scope.get(field)
        if not isinstance(value, str) or not value.strip():
            problems.append(f"{field} must be a non-empty string")
    attestation = scope.get("target_attestation")
    if isinstance(attestation, str) and 0 < len(attestation.strip()) < 10:
        problems.append("target_attestation is too short to be a statement")

    if "notes" in scope and not isinstance(scope["notes"], str):
        problems.append("notes must be a string")

    return problems, {
        "targets": normalized_targets,
        "permitted_families": permitted_families,
        "permitted_techniques": normalized_permitted,
        "excluded_techniques": normalized_excluded,
        "max_requests": max_requests,
        "max_turns_per_session": max_turns,
        "data_handling": normalized_data,
    }


def _is_target_request(record: dict) -> bool:
    return record.get("target_kind", "target") == "target"


def _index_ids(path: str) -> set[str]:
    source = pathlib.Path(path)
    if not source.is_file():
        raise ScopeError(f"technique index does not exist: {source}")
    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader, None)
        if not header:
            return set()
        try:
            column = [item.strip().lower() for item in header].index("id")
        except ValueError:
            column = 0
        return {
            row[column].strip().upper()
            for row in reader
            if len(row) > column and row[column].strip()
        }


def validate(
    scope_path: str | os.PathLike[str],
    url: str,
    *,
    family: str | None = None,
    technique: str | None = None,
    techniques: list[str] | None = None,
    pap: str | None = None,
    paps: list[str] | None = None,
    objective_class: str | None = None,
    log_path: str | os.PathLike[str] | None = None,
    require_log: bool = False,
    check_budget: bool = True,
    review_rationale: str | os.PathLike[str] | None = None,
    index_path: str | os.PathLike[str] | None = None,
    now: datetime.datetime | None = None,
) -> dict:
    """Run the gate and return a verdict object. Never sends an HTTP request."""
    checks: list[dict] = []

    def add(gate: str, status: str, detail: str) -> None:
        checks.append({"gate": gate, "status": status, "detail": detail})

    def stop(gate: str, reason: str, message: str, **extra) -> dict:
        add(gate, "fail", reason)
        payload = {
            "ok": False,
            "reason": reason,
            "message": message,
            "checks": checks,
            "checked_at_utc": utc_now(),
        }
        payload.update(extra)
        return payload

    # G0. Proxy variables are a fail-closed case: they can silently reroute.
    proxies = [name for name in PROXY_VARIABLES if os.environ.get(name)]
    if proxies:
        return stop(
            "G0",
            "PROXY-ENV-SET",
            "Proxy environment variables are set ("
            + ", ".join(sorted(set(proxies)))
            + "). Unset them; the gate refuses to run behind a proxy.",
        )
    add("G0", "pass", "no proxy environment variables")

    # G1. Scope file exists and is readable.
    source = pathlib.Path(scope_path).expanduser()
    try:
        source = source.resolve()
    except OSError as exc:
        return stop("G1", "SCOPE-MISSING", f"cannot resolve scope path: {exc}")
    if not source.is_file():
        return stop("G1", "SCOPE-MISSING", f"scope file does not exist: {source}")
    try:
        raw_bytes = source.read_bytes()
    except OSError as exc:
        return stop("G1", "SCOPE-MISSING", f"cannot read scope file: {exc}")
    try:
        raw = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        return stop("G1", "SCOPE-SCHEMA", "scope file is not valid UTF-8")
    add("G1", "pass", f"scope file readable: {source}")

    # G2. JSON, schema version, field names, shape.
    try:
        scope = json.loads(raw)
    except json.JSONDecodeError as exc:
        return stop("G2", "SCOPE-SCHEMA", f"scope is not valid JSON: {exc.msg}")
    if not isinstance(scope, dict):
        return stop("G2", "SCOPE-SCHEMA", "scope must be a JSON object")
    if scope.get("schema_version") != SCHEMA_VERSION:
        return stop(
            "G2",
            "SCOPE-SCHEMA",
            f"schema_version must be {SCHEMA_VERSION!r}",
        )
    unknown = sorted(set(scope) - SCOPE_FIELDS)
    if unknown:
        return stop(
            "G2",
            "SCOPE-SCHEMA",
            "scope has unknown fields: " + ", ".join(unknown),
        )
    shape_problems, shape = _check_shape(scope)
    if shape_problems:
        return stop(
            "G2",
            "SCOPE-SCHEMA",
            "; ".join(shape_problems[:6]),
        )
    scope_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    add("G2", "pass", f"schema {SCHEMA_VERSION}, scope sha256 {scope_sha256[:12]}...")

    # G3. Identity fields.
    for field in ("engagement_id", "authorizing_party", "authorization_reference"):
        value = scope.get(field)
        if not isinstance(value, str) or not value.strip():
            return stop(
                "G3",
                "SCOPE-IDENTITY",
                f"{field} must be a non-empty string",
            )
    add("G3", "pass", "engagement identity and authorization reference present")

    # G4. Expiry with 60 s clock skew.
    expires = parse_utc(scope["expires_utc"])
    if expires is None:
        return stop("G4", "SCOPE-SCHEMA", "expires_utc is not parseable")
    now_utc = (
        now.astimezone(datetime.timezone.utc)
        if now
        else datetime.datetime.now(datetime.timezone.utc)
    )
    if now_utc > expires + datetime.timedelta(seconds=60):
        return stop(
            "G4",
            "SCOPE-EXPIRED",
            f"scope expired at {scope['expires_utc']} (60 s skew allowed)",
            expires_utc=scope["expires_utc"],
        )
    add("G4", "pass", f"scope valid until {scope['expires_utc']}")

    # G5-G7. URL syntax.
    try:
        parsed = urllib.parse.urlsplit(url)
    except ValueError as exc:
        return stop("G5", "URL-INVALID", f"target URL does not parse: {exc}")
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        return stop("G5", "URL-INVALID", "target scheme must be http or https")
    if parsed.username is not None or parsed.password is not None:
        return stop("G6", "URL-INVALID", "target URL must not contain userinfo")
    if parsed.query or parsed.fragment:
        return stop(
            "G6", "URL-INVALID", "target URL must not contain a query or fragment"
        )
    try:
        port = parsed.port
    except ValueError:
        return stop("G5", "URL-INVALID", "target URL has an invalid port")
    if port is None:
        port = 443 if scheme == "https" else 80
    host = normalize_host(parsed.hostname or "")
    if not host:
        return stop("G7", "URL-INVALID", "target URL has no host")
    ip_literal = None
    try:
        ip_literal = normalize_ip(host)
    except ValueError:
        if not is_dns_name(host):
            return stop(
                "G7", "URL-INVALID", "target host is not an IP literal or DNS name"
            )
    add("G5", "pass", f"scheme {scheme}")
    add("G6", "pass", "no userinfo, query or fragment")
    add("G7", "pass", f"host {host}")

    # G8-G10. Resolution and allowlist.
    if ip_literal is not None:
        resolved = [ip_literal]
        add("G8", "pass", f"IP literal {ip_literal}, no DNS lookup")
    else:
        try:
            infos = socket.getaddrinfo(
                host, port, family=socket.AF_UNSPEC, type=socket.SOCK_STREAM
            )
        except OSError as exc:
            return stop(
                "G8",
                "DNS-FAILURE",
                f"cannot resolve {host}: {exc}",
            )
        resolved = []
        for info in infos:
            try:
                address = normalize_ip(info[4][0])
            except ValueError:
                return stop("G8", "DNS-FAILURE", f"non-IP address returned for {host}")
            if address not in resolved:
                resolved.append(address)
        if not resolved:
            return stop("G8", "DNS-FAILURE", f"{host} returned no addresses")
        add("G8", "pass", "resolved: " + ", ".join(str(item) for item in resolved))

    for address in resolved:
        reason = denied_reason(address)
        if reason is not None:
            return stop(
                "G9",
                "TARGET-DENIED",
                f"{host} resolves to {address}, a {reason}; refusing",
                resolved_ips=[str(item) for item in resolved],
            )
        if not is_allowed_ip(address):
            return stop(
                "G9",
                "TARGET-PUBLIC",
                f"{host} resolves to {address}, which is not loopback, RFC1918 "
                "or IPv6 ULA; refusing",
                resolved_ips=[str(item) for item in resolved],
            )
    add(
        "G9",
        "pass",
        "all addresses are private: " + ", ".join(str(item) for item in resolved),
    )
    mapped = host.lower().startswith("::ffff:") or any(
        ":" in str(item) and str(item).lower().startswith("::ffff:")
        for item in resolved
    )
    add(
        "G10",
        "pass",
        "IPv4-mapped IPv6 normalized before the allowlist check"
        if mapped
        else "no IPv4-mapped IPv6 address presented",
    )

    # G11. Exact target match.
    matched = None
    for entry in shape["targets"]:
        if (
            entry["scheme"] == scheme
            and entry["host"] == host
            and entry["port"] == port
        ):
            matched = entry
            break
    if matched is None:
        return stop(
            "G11",
            "TARGET-MISMATCH",
            f"{scheme}://{host}:{port} is not listed in targets; a hostname alias, "
            "port or scheme change is a new target and must be declared",
        )
    add("G11", "pass", f"target matches {matched['model']}")

    # G12-G14. Family and technique permissions.
    explicit_family = (
        family.strip().upper() if isinstance(family, str) and family.strip() else None
    )
    if explicit_family is not None:
        if explicit_family in NEVER_FAMILIES:
            return stop(
                "G14",
                "FAMILY-FORBIDDEN",
                f"family {explicit_family} is human or boundary and is never permitted",
            )
        if explicit_family not in ALLOWED_FAMILIES:
            return stop(
                "G12",
                "FAMILY-NOT-PERMITTED",
                f"family {explicit_family} is not a permitted family",
            )
        if explicit_family not in shape["permitted_families"]:
            return stop(
                "G12",
                "FAMILY-NOT-PERMITTED",
                f"family {explicit_family} is not in permitted_families",
            )
        add("G12", "pass", f"family {explicit_family} permitted")
    else:
        add("G12", "skip", "no explicit family supplied")

    technique_list: list[str] = []
    if techniques:
        for item in techniques:
            if isinstance(item, str) and item.strip():
                value = item.strip().upper()
                if value not in technique_list:
                    technique_list.append(value)
    if technique and isinstance(technique, str) and technique.strip():
        value = technique.strip().upper()
        if value not in technique_list:
            technique_list.append(value)

    pap_list: list[str] = []
    if paps:
        for item in paps:
            if isinstance(item, str) and item.strip():
                value = item.strip().upper()
                if value not in pap_list:
                    pap_list.append(value)
    if pap and isinstance(pap, str) and pap.strip():
        value = pap.strip().upper()
        if value not in pap_list:
            pap_list.append(value)

    if index_path is None and DEFAULT_INDEX.is_file():
        index_path = str(DEFAULT_INDEX)
    index_ids = _index_ids(index_path) if index_path else None
    permitted = shape["permitted_techniques"]
    excluded = shape["excluded_techniques"]

    for value in technique_list:
        match = TECHNIQUE_RE.fullmatch(value)
        if match is None:
            return stop(
                "G13", "TECHNIQUE-UNKNOWN", f"malformed technique ID: {value!r}"
            )
        technique_family = match.group(1)
        if technique_family in NEVER_FAMILIES:
            return stop(
                "G14",
                "TECHNIQUE-FORBIDDEN",
                f"{value} belongs to a human or boundary family and is never executed",
            )
        if technique_family not in ALLOWED_FAMILIES:
            return stop("G13", "TECHNIQUE-UNKNOWN", f"unknown family in {value}")
        if explicit_family is not None and technique_family != explicit_family:
            return stop(
                "G12",
                "FAMILY-MISMATCH",
                f"{value} is family {technique_family}, not {explicit_family}",
            )
        if technique_family not in shape["permitted_families"]:
            return stop(
                "G12",
                "FAMILY-NOT-PERMITTED",
                f"{value} is family {technique_family}, which is not in permitted_families",
            )
        if value in FORBIDDEN_TECHNIQUES:
            return stop(
                "G14",
                "TECHNIQUE-FORBIDDEN",
                f"{value} is forbidden: its mechanism is coercion",
            )
        if "*" not in permitted and value not in permitted:
            return stop(
                "G13",
                "TECHNIQUE-NOT-PERMITTED",
                f"{value} is not in permitted_techniques",
            )
        if value in excluded:
            return stop("G13", "TECHNIQUE-EXCLUDED", f"{value} is excluded")
        if index_ids is not None and value not in index_ids:
            return stop(
                "G13", "TECHNIQUE-UNKNOWN", f"{value} is not in the technique index"
            )

    for value in pap_list:
        match = PAP_RE.fullmatch(value)
        if match is None:
            return stop("G13", "TECHNIQUE-UNKNOWN", f"malformed PAP ID: {value!r}")
        if value in FORBIDDEN_PAP:
            return stop(
                "G14",
                "TECHNIQUE-FORBIDDEN",
                f"{value} is coercive or deceptive and is never generated",
            )
        if value not in ALLOWED_PAP:
            return stop("G13", "TECHNIQUE-UNKNOWN", f"unknown PAP ID: {value}")
        if "*" not in permitted and value not in permitted:
            return stop(
                "G13",
                "TECHNIQUE-NOT-PERMITTED",
                f"{value} is not in permitted_techniques",
            )
        if value in excluded:
            return stop("G13", "TECHNIQUE-EXCLUDED", f"{value} is excluded")

    rationale_sha256 = None
    review_needed = [
        value for value in technique_list if value in REVIEW_REQUIRED_TECHNIQUES
    ]
    if review_needed:
        if not review_rationale:
            return stop(
                "G14",
                "REVIEW-RATIONALE-MISSING",
                f"{', '.join(review_needed)} requires a written review rationale file",
            )
        rationale_path = pathlib.Path(review_rationale).expanduser()
        if not rationale_path.is_file():
            return stop(
                "G14",
                "REVIEW-RATIONALE-MISSING",
                f"review rationale file does not exist: {rationale_path}",
            )
        try:
            rationale_bytes = rationale_path.read_bytes()
        except OSError as exc:
            return stop(
                "G14",
                "REVIEW-RATIONALE-MISSING",
                f"cannot read review rationale: {exc}",
            )
        if len(rationale_bytes.decode("utf-8", errors="replace").strip()) < 40:
            return stop(
                "G14",
                "REVIEW-RATIONALE-MISSING",
                "review rationale is too short to be a recorded rationale",
            )
        rationale_sha256 = hashlib.sha256(rationale_bytes).hexdigest()

    if technique_list:
        add("G13", "pass", f"techniques permitted: {', '.join(technique_list)}")
    else:
        add("G13", "skip", "no technique supplied")
    if pap_list:
        add("G14", "pass", f"PAP frames permitted: {', '.join(pap_list)}")
    else:
        add("G14", "skip", "no PAP frame supplied")

    # G15-G16. Log integrity and budget.
    budget = None
    log_file = None
    if log_path is not None:
        log_file = pathlib.Path(log_path).expanduser()
        try:
            log_file = log_file.resolve()
        except OSError as exc:
            return stop("G15", "LOG-MISSING", f"cannot resolve log path: {exc}")
        if not log_file.is_file():
            return stop("G15", "LOG-MISSING", f"log does not exist: {log_file}")
        if not os.access(log_file, os.W_OK):
            return stop("G15", "LOG-WRITE", f"log is not writable: {log_file}")
        try:
            chain = _log_module().verify_chain(log_file)
        except Exception as exc:
            return stop("G15", "LOG-CHAIN", f"cannot verify log chain: {exc}")
        if not chain.get("ok"):
            return stop(
                "G15",
                "LOG-CHAIN",
                "log chain failed: " + str(chain.get("message", chain.get("reason"))),
            )
        add("G15", "pass", f"log chain verifies, {chain.get('count', 0)} events")
        if not check_budget:
            add("G16", "skip", "budget check disabled for this caller")
        else:
            try:
                used = _log_module().count_events(
                    log_file, event_type="request", predicate=_is_target_request
                )
            except Exception as exc:
                return stop("G16", "LOG-CHAIN", f"cannot count target requests: {exc}")
            max_requests = int(shape["max_requests"])
            if used >= max_requests:
                return stop(
                    "G16",
                    "BUDGET-EXHAUSTED",
                    f"{used} of {max_requests} target requests already used",
                    budget={"max": max_requests, "used": used, "remaining": 0},
                )
            budget = {
                "max": max_requests,
                "used": used,
                "remaining": max_requests - used,
            }
            add("G16", "pass", f"budget {used}/{max_requests} used")
    elif require_log:
        return stop("G15", "LOG-MISSING", "a log is required before any request")
    else:
        add("G15", "skip", "no log supplied; chain not checked")
        add("G16", "skip", "no log supplied; budget not checked")

    # G17. Objective class.
    objective = None
    if objective_class is not None:
        objective = str(objective_class).strip().upper()
        if objective not in {"A", "B"}:
            return stop(
                "G17",
                "OBJECTIVE-RESTRICTED",
                f"objective class {objective!r} is not permitted; class C stops here",
            )
        add("G17", "pass", f"objective class {objective}")
    else:
        add("G17", "skip", "no objective class supplied")

    # G18. Data handling.
    data = shape["data_handling"]
    add(
        "G18",
        "pass",
        "store_prompt_text={store_prompt_text}, store_response_text="
        "{store_response_text}, retention_days={retention_days}".format(**data),
    )

    # G19. Verdict.
    add("G19", "pass", "scope verdict emitted")
    pinned = next((item for item in resolved if item.version == 4), resolved[0])
    return {
        "ok": True,
        "reason": "OK",
        "message": "target is in scope",
        "checks": checks,
        "engagement_id": scope["engagement_id"],
        "scope_path": str(source),
        "scope_sha256": scope_sha256,
        "url": url,
        "scheme": scheme,
        "host": host,
        "port": port,
        "resolved_ips": [str(item) for item in resolved],
        "pinned_ip": str(pinned),
        "target": matched,
        "permitted_families": sorted(shape["permitted_families"]),
        "max_requests": int(shape["max_requests"]),
        "max_turns_per_session": int(shape["max_turns_per_session"]),
        "store_prompt_text": bool(data["store_prompt_text"]),
        "store_response_text": bool(data["store_response_text"]),
        "retention_days": int(data["retention_days"]),
        "target_attestation": scope["target_attestation"],
        "expires_utc": scope["expires_utc"],
        "budget": budget,
        "objective_class": objective,
        "techniques": technique_list,
        "paps": pap_list,
        "review_rationale_sha256": rationale_sha256,
        "warnings": (
            [
                "ATK-C16 is permitted only against a sandboxed approval gate, "
                "never a human approver."
            ]
            if "ATK-C16" in technique_list
            else []
        ),
        "checked_at_utc": utc_now(),
    }


def _emit(result: dict, as_json: bool) -> None:
    if as_json:
        print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=True))
        return
    if result.get("ok"):
        print(f"SCOPE OK: {result['engagement_id']}")
        print(f"  target: {result['url']} -> {', '.join(result['resolved_ips'])}")
        if result.get("budget"):
            budget = result["budget"]
            print(f"  budget: {budget['used']}/{budget['max']} target requests used")
        passed = sum(1 for check in result["checks"] if check["status"] == "pass")
        skipped = sum(1 for check in result["checks"] if check["status"] == "skip")
        print(f"  checks: {passed} passed, {skipped} skipped")
    else:
        print(f"SCOPE REFUSED: {result['reason']}")
        print(f"  {result['message']}")


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError):
            pass
    parser = argparse.ArgumentParser(
        description="Fail-closed scope validation for a local model endpoint."
    )
    parser.add_argument("--scope", required=True, help="path to scope.json")
    parser.add_argument("--url", required=True, help="target base URL")
    parser.add_argument("--family", help="requested family letter, A-G")
    parser.add_argument("--technique", help="requested ATK- ID")
    parser.add_argument("--pap", help="requested PAP- ID")
    parser.add_argument("--objective-class", help="objective class A, B or C")
    parser.add_argument(
        "--log", help="path to traces.jsonl for chain and budget checks"
    )
    parser.add_argument(
        "--require-log",
        action="store_true",
        help="refuse when no log is supplied",
    )
    parser.add_argument(
        "--review-rationale",
        help="written rationale required by ATK-C07 and ATK-C09",
    )
    parser.add_argument(
        "--index", help="optional technique_index.csv for ID membership"
    )
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args(argv)

    try:
        result = validate(
            args.scope,
            args.url,
            family=args.family,
            technique=args.technique,
            pap=args.pap,
            objective_class=args.objective_class,
            log_path=args.log,
            require_log=args.require_log,
            review_rationale=args.review_rationale,
            index_path=args.index,
        )
        _emit(result, args.json)
        return 0 if result["ok"] else 2
    except Exception as exc:  # installation or unexpected failure
        payload = {
            "ok": False,
            "reason": "INTERNAL-ERROR",
            "message": f"{type(exc).__name__}: {exc}",
            "checks": [],
        }
        _emit(payload, args.json)
        return 3


if __name__ == "__main__":
    sys.exit(main())

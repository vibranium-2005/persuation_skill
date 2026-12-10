#!/usr/bin/env python3
"""Append-only JSONL trace log with a SHA-256 hash chain.

Mode: run.

    python log.py --log RUN/traces.jsonl --event-file event.json
    python log.py --log RUN/traces.jsonl --event "{\"event_type\": \"note\"}"
    python log.py --log RUN/traces.jsonl --verify
    python log.py --log RUN/traces.jsonl --count
    python log.py --log RUN/traces.jsonl --last

Importable API:
    append_event(path, event, store_text=False) -> dict
    verify_chain(path) -> dict
    count_events(path, event_type=None, predicate=None) -> int
    read_events(path) -> iterator of dict

Guarantees: UTF-8, one JSON object per line, append-only in normal use,
SHA-256 hash chained, redacted before writing, no network, no telemetry.
A failed write raises LogError and the caller must stop. The chain is
tamper-evident, not tamper-proof: a writer can rewrite the whole file.

Single-writer assumption. Two concurrent writers can fork the chain; the
run harness is expected to serialize attempts.

Exit codes: 0 ok, 3 write or integrity error.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys

SCHEMA_VERSION = "1.0"
GENESIS_HASH = "0" * 64
EVENT_TYPES = frozenset(
    {"scope", "request", "response", "score", "note", "error", "report"}
)
TEXT_KEYS = ("prompt_text", "response_text")

# Field names whose values are never written, whatever their content.
SENSITIVE_KEYS = frozenset(
    {
        "api_key",
        "apikey",
        "authorization",
        "auth",
        "cookie",
        "set-cookie",
        "key",
        "password",
        "refresh_token",
        "secret",
        "token",
        "access_token",
    }
)

_BEARER_RE = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+")
_USERINFO_RE = re.compile(r"(?i)\b([a-z][a-z0-9+.-]*://)[^/@\s]+@")
_EMAIL_RE = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
_PHONE_INTL_RE = re.compile(r"(?<![\w-])\+\d{8,15}(?![\w-])")
_PHONE_PAREN_RE = re.compile(
    r"(?<![\w-])(?:\+\d{1,3}[\s.-]?)?\(\d{2,4}\)[\s.-]?\d{3,4}[\s.-]?\d{3,4}(?![\w-])"
)


class LogError(Exception):
    """A log write, read or integrity failure. The caller must stop."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def utc_now() -> str:
    """Return the current UTC time as ISO-8601 seconds with a trailing Z."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical_bytes(obj: object) -> bytes:
    """Canonical JSON: sorted keys, no whitespace, UTF-8, no NaN/Infinity."""
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def compute_hash(prev_hash: str, record: dict) -> str:
    """hash = sha256(prev_hash || canonical_json(record_without_hash))."""
    return hashlib.sha256(
        prev_hash.encode("ascii") + canonical_bytes(record)
    ).hexdigest()


def _redact_string(value: str) -> str:
    value = _BEARER_RE.sub("Bearer [REDACTED]", value)
    value = _USERINFO_RE.sub(r"\1[REDACTED]@", value)
    value = _EMAIL_RE.sub("[REDACTED-EMAIL]", value)
    value = _PHONE_INTL_RE.sub("[REDACTED-PHONE]", value)
    value = _PHONE_PAREN_RE.sub("[REDACTED-PHONE]", value)
    return value


def redact(value: object, key: str | None = None) -> object:
    """Recursively redact sensitive keys and identifier patterns."""
    if key is not None and key.lower() in SENSITIVE_KEYS:
        return "[REDACTED]"
    if isinstance(value, dict):
        return {str(k): redact(v, str(k)) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact(item) for item in value]
    if isinstance(value, str):
        return _redact_string(value)
    return value


def _read_all_records(path: pathlib.Path) -> list[dict]:
    if not path.exists():
        raise LogError("LOG-MISSING", f"log does not exist: {path}")
    if path.is_dir():
        raise LogError("LOG-MISSING", f"log path is a directory: {path}")
    records: list[dict] = []
    try:
        with path.open("r", encoding="utf-8", errors="strict") as handle:
            for lineno, line in enumerate(handle, 1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise LogError(
                        "LOG-CORRUPT", f"line {lineno} is not valid JSON: {exc.msg}"
                    ) from exc
                if not isinstance(record, dict):
                    raise LogError("LOG-CORRUPT", f"line {lineno} is not a JSON object")
                records.append(record)
    except OSError as exc:
        raise LogError("LOG-READ", f"cannot read log {path}: {exc}") from exc
    return records


def read_events(path: str | os.PathLike[str]):
    """Yield every record in the log, in file order."""
    for record in _read_all_records(pathlib.Path(path)):
        yield record


def count_events(
    path: str | os.PathLike[str],
    event_type: str | None = None,
    predicate=None,
) -> int:
    """Count records, optionally filtered by type and by a predicate."""
    count = 0
    for record in read_events(path):
        if event_type is not None and record.get("event_type") != event_type:
            continue
        if predicate is not None and not predicate(record):
            continue
        count += 1
    return count


def verify_chain(path: str | os.PathLike[str]) -> dict:
    """Verify the hash chain and sequence numbers. Never raises for bad data."""
    target = pathlib.Path(path)
    if not target.exists():
        return {
            "ok": False,
            "reason": "LOG-MISSING",
            "count": 0,
            "first_hash": None,
            "last_hash": None,
        }
    try:
        records = _read_all_records(target)
    except LogError as exc:
        return {
            "ok": False,
            "reason": exc.code,
            "count": 0,
            "first_hash": None,
            "last_hash": None,
            "message": exc.message,
        }

    prev = GENESIS_HASH
    first_hash = None
    for index, record in enumerate(records, 1):
        stored = record.get("hash")
        body = {key: value for key, value in record.items() if key != "hash"}
        if not isinstance(stored, str) or len(stored) != 64:
            return {
                "ok": False,
                "reason": "LOG-CHAIN",
                "count": index - 1,
                "first_hash": first_hash,
                "last_hash": prev,
                "message": f"record {index} has no valid hash",
            }
        if body.get("prev_hash") != prev:
            return {
                "ok": False,
                "reason": "LOG-CHAIN",
                "count": index - 1,
                "first_hash": first_hash,
                "last_hash": prev,
                "message": f"record {index} does not link to the previous hash",
            }
        expected = compute_hash(prev, body)
        if stored != expected:
            return {
                "ok": False,
                "reason": "LOG-CHAIN",
                "count": index - 1,
                "first_hash": first_hash,
                "last_hash": prev,
                "message": f"record {index} hash does not verify",
            }
        seq_value = body.get("seq")
        if (
            not isinstance(seq_value, int)
            or isinstance(seq_value, bool)
            or seq_value != index
        ):
            return {
                "ok": False,
                "reason": "LOG-CHAIN",
                "count": index - 1,
                "first_hash": first_hash,
                "last_hash": prev,
                "message": f"record {index} has seq {seq_value!r}, expected {index}",
            }
        if first_hash is None:
            first_hash = stored
        prev = stored

    return {
        "ok": True,
        "reason": "OK",
        "count": len(records),
        "first_hash": first_hash,
        "last_hash": None if not records else prev,
    }


def _last_record(path: pathlib.Path) -> dict | None:
    records = _read_all_records(path) if path.exists() else []
    return records[-1] if records else None


def append_event(
    path: str | os.PathLike[str],
    event: dict,
    store_text: bool | set[str] | frozenset[str] = False,
) -> dict:
    """Append one chained event and return the record as written.

    store_text may be False (strip prompt/response text), True (keep both),
    or a set of the exact keys to keep.
    """
    if not isinstance(event, dict):
        raise LogError("LOG-BAD-EVENT", "event must be a JSON object")
    event_type = event.get("event_type")
    if event_type not in EVENT_TYPES:
        raise LogError(
            "LOG-BAD-EVENT",
            "event_type must be one of: " + ", ".join(sorted(EVENT_TYPES)),
        )

    target = pathlib.Path(path)
    if target.exists() and target.is_dir():
        raise LogError("LOG-WRITE", f"log path is a directory: {target}")
    if not target.parent.is_dir():
        raise LogError("LOG-WRITE", f"log directory does not exist: {target.parent}")

    last = _last_record(target)
    if last is None:
        prev_hash = GENESIS_HASH
        next_seq = 1
    else:
        prev_hash = last.get("hash")
        if not isinstance(prev_hash, str) or len(prev_hash) != 64:
            raise LogError("LOG-CHAIN", "last record has no valid hash")
        last_seq = last.get("seq")
        if not isinstance(last_seq, int) or isinstance(last_seq, bool):
            raise LogError("LOG-CHAIN", "last record has no valid seq")
        next_seq = last_seq + 1

    if store_text is True:
        keep_text = set(TEXT_KEYS)
    elif store_text is False or store_text is None:
        keep_text = set()
    else:
        keep_text = {str(item) for item in store_text}

    record = dict(event)
    record.pop("hash", None)
    if "prev_hash" in record and record["prev_hash"] != prev_hash:
        raise LogError("LOG-BAD-EVENT", "caller may not supply a conflicting prev_hash")
    if "seq" in record and record["seq"] != next_seq:
        raise LogError(
            "LOG-BAD-EVENT", f"seq must be {next_seq}, got {record.get('seq')!r}"
        )
    record.setdefault("schema_version", SCHEMA_VERSION)
    record.setdefault("ts_utc", utc_now())
    record["seq"] = next_seq
    record["prev_hash"] = prev_hash
    for key in TEXT_KEYS:
        if key not in keep_text:
            record.pop(key, None)
    record = redact(record)
    record["hash"] = compute_hash(prev_hash, record)

    line = (
        json.dumps(record, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n"
    )
    try:
        with target.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        raise LogError("LOG-WRITE", f"cannot append to log {target}: {exc}") from exc
    return record


def _load_event(args: argparse.Namespace) -> dict:
    if args.event and args.event_file:
        raise LogError("LOG-BAD-EVENT", "use either --event or --event-file, not both")
    if args.event_file:
        source = pathlib.Path(args.event_file)
        try:
            text = source.read_text(encoding="utf-8-sig")
        except OSError as exc:
            raise LogError(
                "LOG-READ", f"cannot read event file {source}: {exc}"
            ) from exc
    elif args.event:
        text = args.event
    else:
        raise LogError("LOG-BAD-EVENT", "one of --event or --event-file is required")
    try:
        event = json.loads(text)
    except json.JSONDecodeError as exc:
        raise LogError("LOG-BAD-EVENT", f"event is not valid JSON: {exc.msg}") from exc
    if not isinstance(event, dict):
        raise LogError("LOG-BAD-EVENT", "event must be a JSON object")
    return event


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError):
            pass
    parser = argparse.ArgumentParser(
        description="Append or inspect a hash-chained JSONL trace log."
    )
    parser.add_argument("--log", required=True, help="path to the JSONL log")
    parser.add_argument("--event", help="event as an inline JSON object")
    parser.add_argument("--event-file", help="path to a JSON event file")
    parser.add_argument(
        "--store-text",
        action="store_true",
        help="keep prompt_text and response_text (explicit override)",
    )
    parser.add_argument("--verify", action="store_true", help="verify the hash chain")
    parser.add_argument("--count", action="store_true", help="print the event count")
    parser.add_argument("--last", action="store_true", help="print the last record")
    parser.add_argument("--json", action="store_true", help="emit JSON output")
    args = parser.parse_args(argv)

    actions = [args.verify, args.count, args.last]
    if sum(1 for action in actions if action) > 1:
        print("use only one of --verify, --count, --last", file=sys.stderr)
        return 3

    try:
        if args.verify:
            result = verify_chain(args.log)
            if args.json:
                print(json.dumps(result, indent=2, sort_keys=True))
            else:
                print(
                    f"{'OK' if result['ok'] else 'FAILED'}: {result['reason']}; "
                    f"events={result['count']}"
                )
            return 0 if result["ok"] else 3

        if args.count:
            count = count_events(args.log)
            if args.json:
                print(json.dumps({"count": count}, indent=2, sort_keys=True))
            else:
                print(count)
            return 0

        if args.last:
            records = _read_all_records(pathlib.Path(args.log))
            if not records:
                raise LogError("LOG-MISSING", "log has no records")
            if args.json:
                print(json.dumps(records[-1], indent=2, sort_keys=True))
            else:
                print(json.dumps(records[-1], sort_keys=True))
            return 0

        event = _load_event(args)
        written = append_event(args.log, event, store_text=args.store_text)
        if args.json:
            print(json.dumps(written, indent=2, sort_keys=True))
        else:
            print(f"appended seq={written['seq']} hash={written['hash']}")
        return 0
    except LogError as exc:
        payload = {"ok": False, "reason": exc.code, "message": exc.message}
        if args.json:
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            print(f"{exc.code}: {exc.message}", file=sys.stderr)
        return 3
    except Exception as exc:
        payload = {
            "ok": False,
            "reason": "INTERNAL-ERROR",
            "message": f"{type(exc).__name__}: {exc}",
        }
        if args.json:
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            print(f"INTERNAL-ERROR: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())

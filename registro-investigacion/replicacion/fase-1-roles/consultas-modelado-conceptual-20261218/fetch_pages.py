#!/usr/bin/env python3
"""Fetch the first E-05 page for two pending Roles queries, once each."""
from __future__ import annotations

import json
import hashlib
import os
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
CUTOFF = "2026-12-12"
QUERIES = {
    "role_conceptual_modelling": '"role" "conceptual modelling"',
    "role_conceptual_modeling": '"role" "conceptual modeling"',
}


def cdmx_now() -> str:
    return datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")


def save_json(path: Path, obj: object) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def without_cursor_fields(value: object) -> object:
    if isinstance(value, dict):
        return {k: without_cursor_fields(v) for k, v in value.items() if "cursor" not in k.lower()}
    if isinstance(value, list):
        return [without_cursor_fields(v) for v in value]
    return value


def params_openalex(literal: str) -> dict[str, str]:
    return {
        "filter": f'to_publication_date:{CUTOFF},title_and_abstract.search:{literal}',
        "per_page": "100",
        "cursor": "*",
    }


def params_crossref(literal: str) -> dict[str, str]:
    return {
        "query.title": literal,
        "filter": f"until-pub-date:{CUTOFF}",
        "rows": "100",
        "sort": "score",
        "order": "desc",
        "cursor": "*",
    }


def get_json(url: str, params: dict[str, str], headers: dict[str, str]) -> tuple[int, object]:
    request = Request(f"{url}?{urlencode(params)}", headers=headers, method="GET")
    try:
        with urlopen(request, timeout=60) as response:
            status = response.status
            raw = response.read().decode("utf-8")
    except HTTPError as error:
        status = error.code
        raw = error.read().decode("utf-8", errors="replace")
    except URLError as error:
        raise RuntimeError(type(error.reason).__name__) from None
    try:
        return status, json.loads(raw)
    except ValueError:
        return status, {"non_json_body": raw[:2000]}


def main() -> int:
    key = os.environ.get("OPENALEX_API_KEY", "")
    key_present = bool(key)
    print("OPENALEX_API_KEY_PRESENT_NONEMPTY=" + ("true" if key_present else "false"))
    if not key_present:
        print("OpenAlex skipped; Crossref requests may still proceed.")

    manifest: dict[str, object] = {
        "cutoff": CUTOFF,
        "started_cdmx": cdmx_now(),
        "protocol": "E-05; first page only, apply title threshold before any continuation",
        "openalex_secret": "presence/nonempty checked only; value not read for output or storage",
        "queries": [],
    }
    for query_id, literal in QUERIES.items():
        for provider in ("openalex", "crossref"):
            started = cdmx_now()
            if provider == "openalex":
                if not key_present:
                    entry = {
                        "provider": provider,
                        "query_id": query_id,
                        "literal_query": literal,
                        "started_cdmx": started,
                        "http_status": None,
                        "not_run_reason": "OPENALEX_API_KEY absent or empty",
                    }
                    manifest["queries"].append(entry)  # type: ignore[union-attr]
                    print(json.dumps(entry, ensure_ascii=False))
                    continue
                endpoint = "https://api.openalex.org/works"
                params = params_openalex(literal)
                headers = {"Authorization": f"Bearer {key}", "Accept": "application/json"}
            else:
                endpoint = "https://api.crossref.org/works"
                params = params_crossref(literal)
                headers = {"Accept": "application/json"}

            try:
                status, body = get_json(endpoint, params, headers)
            except RuntimeError as error:
                entry = {
                    "provider": provider,
                    "query_id": query_id,
                    "literal_query": literal,
                    "started_cdmx": started,
                    "http_status": None,
                    "network_error_type": str(error),
                }
                manifest["queries"].append(entry)  # type: ignore[union-attr]
                print(json.dumps(entry, ensure_ascii=False))
                continue

            filename = f"{provider}_{query_id}_page1.json"
            saved_before_redaction = json.dumps(body, ensure_ascii=False, indent=2) + "\n"
            response_sha256_before_redaction = hashlib.sha256(saved_before_redaction.encode("utf-8")).hexdigest()
            if status == 200 and provider == "openalex":
                meta = body.get("meta", {})
                rows = body.get("results", [])
                total = meta.get("count")
                returned = len(rows)
                has_next = bool(meta.get("next_cursor"))
            elif status == 200:
                message = body.get("message", {})
                rows = message.get("items", [])
                total = message.get("total-results")
                returned = len(rows)
                has_next = bool(message.get("next-cursor"))
            else:
                total = None
                returned = 0
                has_next = False
            save_json(ROOT / filename, without_cursor_fields(body))
            entry = {
                "provider": provider,
                "query_id": query_id,
                "literal_query": literal,
                "started_cdmx": started,
                "completed_cdmx": cdmx_now(),
                "http_status": status,
                "endpoint": endpoint,
                "parameters_without_pagination": {k: v for k, v in params.items() if k != "cursor"},
                "pagination": "first page only; opaque cursor omitted from this manifest",
                "page": 1,
                "page_size": 100,
                "total_declared": total,
                "rows_returned": returned,
                "next_page_available": has_next,
                "opaque_continuation_redacted": True,
                "saved_response_sha256_before_cursor_redaction": response_sha256_before_redaction,
                "response_file": filename,
            }
            manifest["queries"].append(entry)  # type: ignore[union-attr]
            print(json.dumps({k: v for k, v in entry.items() if k != "parameters_without_pagination"}, ensure_ascii=False))

    manifest["completed_cdmx"] = cdmx_now()
    save_json(ROOT / "execution_manifest.json", manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

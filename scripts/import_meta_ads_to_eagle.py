#!/usr/bin/env python3
"""Import Meta Ad Library leads into Eagle via the local Eagle Web API.

The script reads the CSV generated for plus-size Meta ad research and creates
Eagle bookmark items for each lead. Eagle's local API server must be running;
by default it listens on http://localhost:41595 when the Eagle desktop app is
open.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_API_BASE = "http://localhost:41595"
DEFAULT_INPUT = Path("research/meta_plus_size_ads_eagle_import.csv")
DEFAULT_OUTPUT = Path("research/eagle_api_import_result.json")


def _split_tags(raw: str, brand: str) -> list[str]:
    tags = [tag.strip() for tag in raw.split(",") if tag.strip()]
    brand_tag = brand.strip().lower().replace(" ", "-")
    if brand_tag and brand_tag not in tags:
        tags.append(brand_tag)
    return tags


def _post_json(url: str, payload: dict[str, Any], timeout: float) -> dict[str, Any]:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read().decode("utf-8", errors="replace")
        try:
            parsed: dict[str, Any] = json.loads(body) if body else {}
        except json.JSONDecodeError:
            parsed = {"raw": body}
        parsed.setdefault("http_status", response.status)
        return parsed


def build_payload(row: dict[str, str]) -> dict[str, Any]:
    brand = row["brand"].strip()
    url = row["meta_ad_library_video_search_url"].strip()
    query = row["query"].strip()
    notes = row["selection_notes"].strip()
    tags = _split_tags(row.get("eagle_tags", ""), brand)
    annotation = (
        f"Meta Ad Library lead for 2025–2026 plus-size womenswear UGC try-on ads.\n"
        f"Brand: {brand}\n"
        f"Query: {query}\n"
        f"Verification needed: {notes}"
    )
    return {
        "url": url,
        "name": f"Meta plus-size UGC try-on lead - {brand}",
        "tags": tags,
        "annotation": annotation,
        "modificationTime": int(time.time() * 1000),
    }


def import_rows(api_base: str, rows: list[dict[str, str]], timeout: float, dry_run: bool) -> list[dict[str, Any]]:
    endpoint = api_base.rstrip("/") + "/api/item/addBookmark"
    results: list[dict[str, Any]] = []
    for row in rows:
        payload = build_payload(row)
        result: dict[str, Any] = {
            "brand": row.get("brand", ""),
            "endpoint": endpoint,
            "payload": payload,
            "dry_run": dry_run,
        }
        if dry_run:
            result["status"] = "dry-run"
        else:
            try:
                result["response"] = _post_json(endpoint, payload, timeout)
                result["status"] = "success"
            except urllib.error.URLError as exc:
                result["status"] = "error"
                result["error"] = str(exc)
            except Exception as exc:  # Keep batch import from stopping on one row.
                result["status"] = "error"
                result["error"] = f"{type(exc).__name__}: {exc}"
        results.append(result)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Import Meta ad research leads into Eagle via local API.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="CSV input file")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="JSON result file")
    parser.add_argument("--api-base", default=DEFAULT_API_BASE, help="Eagle API base URL")
    parser.add_argument("--timeout", type=float, default=5.0, help="HTTP timeout in seconds")
    parser.add_argument("--dry-run", action="store_true", help="Write payloads without calling Eagle")
    args = parser.parse_args()

    with args.input.open(newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))

    results = import_rows(args.api_base, rows, args.timeout, args.dry_run)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    successes = sum(1 for item in results if item["status"] in {"success", "dry-run"})
    errors = sum(1 for item in results if item["status"] == "error")
    print(f"Wrote {args.output} ({successes} ok, {errors} errors)")
    if errors:
        print("Eagle API import did not complete. Open Eagle and rerun this command on the machine where Eagle is running.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Build data/sources/registry.jsonl and registry.csv from the parts. Standard library only.

Usage: merge_sources.py
Every part must pass validate_sources.py first. A URL listed in two parts is kept once,
from the part that comes first by name, and the drop is printed. Nothing else is removed.
Adds `link_status` from data/sources/link_check.jsonl when that file exists.
Also writes publishers.csv: every publisher in the registry with its row count and websites.
"""
import collections
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import validate_sources

SOURCES = pathlib.Path(__file__).resolve().parent.parent / "data" / "sources"
COLUMNS = ["id", "country", "languages", "org", "org_en", "org_type", "title", "title_en", "url", "format",
           "year", "topics", "life_stage", "contains", "tier", "access", "license", "fetched_ok",
           "fetch_note", "checked", "part", "link_status", "review", "review_note"]


def norm(url):
    return url.split("#")[0].rstrip("/").replace("http://", "https://").replace("://www.", "://").lower()


def main():
    parts = sorted((SOURCES / "parts").glob("*.jsonl"))
    if any(validate_sources.check_file(str(part)) for part in parts):
        print("fix the failing rows first")
        return 1
    links = {}
    link_file = SOURCES / "link_check.jsonl"
    if link_file.exists():
        for line in link_file.read_text().splitlines():
            item = json.loads(line)
            links[item["url"]] = item.get("status")
    rows, by_url, ids, read_in = [], {}, set(), 0
    for part in parts:
        for line in part.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            read_in += 1
            row = json.loads(line)
            key = norm(row["url"])
            if key in by_url:
                print(f"duplicate url, kept {by_url[key]}, dropped {row['id']} ({part.stem})")
                continue
            if row["id"] in ids:
                row["id"] = f"{row['id']}-{part.stem}"
            ids.add(row["id"])
            by_url[key] = row["id"]
            row["part"] = part.stem
            row["link_status"] = links.get(row["url"])
            rows.append(row)
    with (SOURCES / "registry.jsonl").open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    with (SOURCES / "registry.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: "; ".join(v) if isinstance(v := row.get(k), list) else v for k in COLUMNS})
    publishers = collections.defaultdict(lambda: {"rows": 0, "countries": set(), "sites": set(), "name": ""})
    for row in rows:
        entry = publishers[row["org_en"]]
        entry["rows"] += 1
        entry["name"] = row["org"]
        entry["countries"].add(row["country"])
        entry["sites"].add(row["url"].split("/")[2])
    with (SOURCES / "publishers.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["publisher_en", "publisher", "countries", "rows", "sites"])
        for name, entry in sorted(publishers.items(), key=lambda item: (-item[1]["rows"], item[0])):
            writer.writerow([name, entry["name"], "; ".join(sorted(entry["countries"])), entry["rows"],
                             "; ".join(sorted(entry["sites"]))])
    print(f"read {read_in} rows, wrote {len(rows)}, dropped {read_in - len(rows)} duplicates")
    print("review", dict(collections.Counter(r.get("review") or "not checked (no saved page)" for r in rows)))
    print("fetched_ok", dict(collections.Counter(r["fetched_ok"] for r in rows)))
    print("link_status", dict(collections.Counter(str(r["link_status"]) for r in rows)))
    for field in ("part", "country", "tier", "access"):
        print(field, dict(collections.Counter(r[field] for r in rows).most_common(40)))
    print("languages", dict(collections.Counter(l for r in rows for l in r["languages"]).most_common(60)))
    print("topics", dict(collections.Counter(t for r in rows for t in r["topics"]).most_common()))
    print("life_stage", dict(collections.Counter(s for r in rows for s in r["life_stage"]).most_common()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

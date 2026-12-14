#!/usr/bin/env python3
"""Fetch the text of rows whose web page is a script shell, through the publisher's own data route.

Usage: fetch_alt.py
Routes   laws.e-gov.go.jp       Japan e-Gov law API v2 (law_data, JSON)
         Socrata open data      /api/views/<id>.json metadata and a row count
         elegislation.gov.hk    the RTF download of the chapter (needs macOS textutil)
         wetten.overheid.nl     the official XML repository
Targets  rows a checker marked "unsupported" on one of those hosts
Writes   data/raw/docs_archive/<id>.txt     the text
         data/sources/alt_check.jsonl       one line a row: route URL, status, text length

One request at a time, 2 seconds apart.
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import check_links

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"
ARCHIVE = ROOT / "raw" / "docs_archive"
OUT = ROOT / "sources" / "alt_check.jsonl"


def get(url, target=None):
    command = ["curl", "-sS", "-L", "--compressed", "--max-time", "90", "-A", check_links.AGENT,
               "-w", "\n%{http_code}"]
    command += ["-o", str(target)] if target else []
    done = subprocess.run(command + [url], capture_output=True, timeout=120)
    body, _, status = done.stdout.decode("utf-8", "replace").rpartition("\n")
    time.sleep(2)
    return body, int(status or 0)


def strings(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for item in node:
            yield from strings(item)
    elif isinstance(node, dict):
        yield from strings(node.get("children") or [])
        if node.get("tag") in ("Article", "Paragraph", "ArticleCaption", "ArticleTitle", "Sentence", "Item",
                               "ChapterTitle", "SupplProvisionLabel", "TableRow", "LawTitle"):
            yield "\n"


def egov(row):
    law_id = row["url"].rstrip("/").split("/")[-1]
    route = f"https://laws.e-gov.go.jp/api/2/law_data/{law_id}?response_format=json"
    body, status = get(route)
    if status != 200:
        return route, status, ""
    data = json.loads(body)
    head = json.dumps({"law_info": data.get("law_info"), "revision_info": data.get("revision_info")},
                      ensure_ascii=False, indent=1)
    text = re.sub(r"\n\s*\n+", "\n", "".join(strings(data.get("law_full_text"))))
    return route, status, head + "\n\n" + text


def socrata(row):
    parts = urllib.parse.urlsplit(row["url"])
    match = re.search(r"[a-z0-9]{4}-[a-z0-9]{4}", parts.path)
    if not match:
        return row["url"], 0, ""
    route = f"https://{parts.netloc}/api/views/{match.group(0)}.json"
    body, status = get(route)
    if status != 200:
        return route, status, ""
    data = json.loads(body)
    count_body, count_status = get(f"https://{parts.netloc}/resource/{match.group(0)}.json?$select=count(*)")
    stamp = lambda value: datetime.datetime.fromtimestamp(value, datetime.timezone.utc).date().isoformat() if value else ""
    lines = [f"Dataset name: {data.get('name')}", f"Description: {data.get('description')}",
             f"Attribution: {data.get('attribution')}", f"License: {(data.get('license') or {}).get('name')}",
             f"License id: {data.get('licenseId')}", f"Category: {data.get('category')}",
             f"Created: {stamp(data.get('createdAt'))}", f"Rows last updated: {stamp(data.get('rowsUpdatedAt'))}",
             f"Row count query result: {count_body.strip() if count_status == 200 else 'not available'}", "Columns:"]
    lines += [f"- {c.get('name')} ({c.get('dataTypeName')}): {c.get('description') or ''}" for c in data.get("columns") or []]
    return route, status, "\n".join(lines)


def hongkong(row):
    route = row["url"].rstrip("/") + "!en.rtf"
    target = ARCHIVE / f"{row['id']}.rtf"
    _, status = get(route, target)
    if status != 200 or not target.exists() or not target.read_bytes().startswith(b"{\\rtf"):
        return route, status, ""
    done = subprocess.run(["textutil", "-convert", "txt", "-stdout", str(target)], capture_output=True, timeout=120)
    return route, status, done.stdout.decode("utf-8", "replace")


def netherlands(row):
    law_id = row["url"].rstrip("/").split("/")[-1]
    base = f"https://repository.officiele-overheidspublicaties.nl/bwb/{law_id}/"
    manifest, status = get(base)
    latest = re.search(r'_latestItem="([^"]+)"', manifest)
    if status != 200 or not latest:
        return base, status, ""
    route = base + latest.group(1)
    body, status = get(route)
    return route, status, check_links.html_to_text(body) if status == 200 else ""


ROUTES = {"laws.e-gov.go.jp": egov, "www.elegislation.gov.hk": hongkong, "wetten.overheid.nl": netherlands}


def main():
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    unsupported = set()
    for file in (ROOT / "sources" / "review").glob("*.jsonl"):
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.strip() and json.loads(line)["verdict"] == "unsupported":
                unsupported.add(json.loads(line)["id"])
    done = set()
    if OUT.exists():
        done = {json.loads(line)["id"] for line in OUT.read_text().splitlines() if line.strip()}
    seen = set()
    with OUT.open("a") as handle:
        for part in sorted((ROOT / "sources" / "parts").glob("*.jsonl")):
            for line in part.read_text(encoding="utf-8").splitlines():
                row = json.loads(line) if line.strip() else None
                if not row or row["id"] not in unsupported or row["id"] in done or row["id"] in seen:
                    continue
                seen.add(row["id"])
                host = urllib.parse.urlsplit(row["url"]).netloc
                route = ROUTES.get(host) or (socrata if re.search(r"/d/|/[a-z0-9]{4}-[a-z0-9]{4}$", row["url"])
                                             and host.startswith(("data.", "health.data.", "www.dallasopendata")) else None)
                if not route:
                    continue
                try:
                    used, status, text = route(row)
                except (ValueError, subprocess.TimeoutExpired) as error:
                    used, status, text = row["url"], 0, ""
                    print(row["id"], "failed:", error)
                if text:
                    (ARCHIVE / f"{row['id']}.txt").write_text(text, encoding="utf-8")
                result = {"id": row["id"], "url": row["url"], "route": used, "status": status,
                          "text_chars": len(text), "checked": datetime.date.today().isoformat()}
                handle.write(json.dumps(result, ensure_ascii=False) + "\n")
                print(row["id"], status, len(text), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Fetch an Internet Archive copy for registry rows whose live page could not be saved.

Usage: fetch_archive.py
Targets  rows with no saved text, saved text under 600 characters, or a checker verdict "unsupported"
Reads    data/sources/parts/*.jsonl, data/sources/review/*.jsonl, data/raw/docs/<id>.txt
Writes   data/sources/archive_check.jsonl     one line a row: snapshot URL and date, status, text length
         data/raw/docs_archive/<id>.<ext>     the archived page or PDF (not for redistribution)
         data/raw/docs_archive/<id>.txt       its text

One request at a time, 4 seconds apart. A row already in archive_check.jsonl is skipped.
"""
import datetime
import json
import pathlib
import shutil
import subprocess
import sys
import time
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import check_links

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"
DOCS = ROOT / "raw" / "docs"
ARCHIVE = ROOT / "raw" / "docs_archive"
OUT = ROOT / "sources" / "archive_check.jsonl"
PAUSE = 4.0
THIN = 600


def curl(url, target=None):
    command = ["curl", "-sS", "-L", "--compressed", "--max-time", "60", "-A", check_links.AGENT,
               "-w", "\n%{http_code}\t%{content_type}"]
    command += ["-o", str(target)] if target else []
    done = subprocess.run(command + [url], capture_output=True, text=not target, timeout=90)
    out = done.stdout if isinstance(done.stdout, str) else done.stdout.decode("utf-8", "replace")
    body, _, tail = out.rpartition("\n")
    status, _, content_type = tail.partition("\t")
    return body, int(status or 0), content_type


def targets():
    unsupported = set()
    for file in (ROOT / "sources" / "review").glob("*.jsonl"):
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.strip() and json.loads(line)["verdict"] == "unsupported":
                unsupported.add(json.loads(line)["id"])
    rows = []
    for part in sorted((ROOT / "sources" / "parts").glob("*.jsonl")):
        for line in part.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            text = DOCS / f"{row['id']}.txt"
            thin = not text.exists() or len(text.read_text(errors="replace")) < THIN
            if thin or row["id"] in unsupported or row.get("review") == "unsupported":
                rows.append(row)
    return rows


def fetch(row):
    result = {"id": row["id"], "url": row["url"], "checked": datetime.date.today().isoformat(),
              "snapshot_url": "", "snapshot_time": "", "status": 0, "text_chars": 0}
    lookup = "https://archive.org/wayback/available?url=" + urllib.parse.quote(row["url"], safe="")
    try:
        body, status, _ = curl(lookup)
        closest = (json.loads(body).get("archived_snapshots") or {}).get("closest") or {}
    except (ValueError, subprocess.TimeoutExpired):
        result["error"] = "availability lookup failed"
        return result
    if not closest.get("available"):
        result["error"] = "no snapshot"
        return result
    stamp = closest["timestamp"]
    result.update(snapshot_time=stamp, snapshot_url=f"https://web.archive.org/web/{stamp}/{row['url']}")
    time.sleep(PAUSE)
    target = ARCHIVE / f"{row['id']}.bin"
    status, content_type = 0, ""
    for attempt in range(3):
        try:
            _, status, content_type = curl(f"https://web.archive.org/web/{stamp}id_/{row['url']}", target)
        except subprocess.TimeoutExpired:
            result["error"] = "snapshot fetch timed out"
            return result
        if status != 429:
            break
        time.sleep(90)  # the archive asked us to slow down
    result["status"] = status
    if status != 200 or not target.exists():
        target.unlink(missing_ok=True)
        return result
    is_pdf = target.read_bytes()[:4] == b"%PDF" or "pdf" in content_type.lower()
    saved = target.with_suffix(".pdf" if is_pdf else ".html")
    target.replace(saved)
    text_file = saved.with_suffix(".txt")
    if is_pdf:
        if shutil.which("pdftotext"):
            subprocess.run(["pdftotext", "-layout", str(saved), str(text_file)], capture_output=True, timeout=120)
        text = text_file.read_text(errors="replace") if text_file.exists() else ""
    else:
        text = check_links.html_to_text(saved.read_bytes().decode("utf-8", errors="replace"))
        text_file.write_text(text)
    result["text_chars"] = len(text)
    return result


def main():
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    done = set()
    if OUT.exists():
        done = {json.loads(line)["id"] for line in OUT.read_text().splitlines() if line.strip()}
    todo = [row for row in targets() if row["id"] not in done]
    print(f"{len(todo)} rows to look up", flush=True)
    with OUT.open("a") as handle:
        for number, row in enumerate(todo, 1):
            result = fetch(row)
            handle.write(json.dumps(result, ensure_ascii=False) + "\n")
            handle.flush()
            if number % 10 == 0:
                print(f"  {number} of {len(todo)}", flush=True)
            time.sleep(PAUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

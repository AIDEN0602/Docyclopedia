#!/usr/bin/env python3
"""Open every URL in the source registry parts once, save the page, and record what came back.

Usage: check_links.py [--retry-failed]
Reads   data/sources/parts/*.jsonl
Writes  data/sources/link_check.jsonl   one line a URL: status, type, size, final URL, page title
        data/raw/docs/<id>.<ext>        the page or PDF as served (not for redistribution)
        data/raw/docs/<id>.txt          its text, for checking a row against what the page says

One request at a time per host, a second apart. A URL already saved is skipped.
Needs curl. Uses pdftotext for PDFs when it is installed.
"""
import collections
import concurrent.futures
import datetime
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import time
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"
DOCS = ROOT / "raw" / "docs"
OUT = ROOT / "sources" / "link_check.jsonl"
AGENT = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) "
         "Chrome/126.0 Safari/537.36")
MAX_BYTES = 40 * 1024 * 1024


def html_to_text(raw):
    text = re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>", " ", raw)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def fetch(row):
    doc_id, url = row["id"], row["url"]
    body = DOCS / f"{doc_id}.bin"
    result = {"id": doc_id, "url": url, "checked": datetime.date.today().isoformat()}
    try:
        done = subprocess.run(
            ["curl", "-sS", "-L", "--compressed", "--max-time", "60", "--max-filesize", str(MAX_BYTES),
             "-A", AGENT, "-H", "Accept-Language: en,*;q=0.5", "-o", str(body),
             "-w", "%{http_code}\t%{content_type}\t%{size_download}\t%{url_effective}", url],
            capture_output=True, text=True, timeout=90)
        parts = (done.stdout or "").split("\t")
        if len(parts) == 4:
            result.update(status=int(parts[0] or 0), content_type=parts[1], bytes=int(float(parts[2] or 0)),
                          final_url=parts[3])
        else:
            result.update(status=0, content_type="", bytes=0, final_url="")
        if done.returncode:
            result["error"] = (done.stderr or "").strip()[:200]
    except subprocess.TimeoutExpired:
        result.update(status=0, content_type="", bytes=0, final_url="", error="timeout after 90s")
    if result["status"] != 200 or not body.exists():
        body.unlink(missing_ok=True)
        return result
    head = body.read_bytes()[:2048]
    is_pdf = head.startswith(b"%PDF") or "pdf" in result["content_type"].lower()
    saved = body.with_suffix(".pdf" if is_pdf else ".html")
    body.replace(saved)
    result["saved_as"] = saved.name
    text_file = saved.with_suffix(".txt")
    if is_pdf:
        if shutil.which("pdftotext"):
            subprocess.run(["pdftotext", "-layout", str(saved), str(text_file)], capture_output=True, timeout=120)
        text = text_file.read_text(errors="replace") if text_file.exists() else ""
    else:
        raw = saved.read_bytes()
        charset = re.search(rb"charset=[\"']?([\w-]+)", raw[:4096])
        try:
            decoded = raw.decode(charset.group(1).decode() if charset else "utf-8", errors="replace")
        except LookupError:
            decoded = raw.decode("utf-8", errors="replace")
        title = re.search(r"(?is)<title[^>]*>(.*?)</title>", decoded)
        result["page_title"] = re.sub(r"\s+", " ", html.unescape(title.group(1))).strip()[:200] if title else ""
        text = html_to_text(decoded)
        text_file.write_text(text)
    result["text_chars"] = len(text)
    return result


def host_worker(rows):
    results = []
    for row in rows:
        results.append(fetch(row))
        time.sleep(1.0)
    return results


def main():
    retry_failed = "--retry-failed" in sys.argv
    DOCS.mkdir(parents=True, exist_ok=True)
    rows, seen = [], set()
    for part in sorted((ROOT / "sources" / "parts").glob("*.jsonl")):
        for line in part.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if row["url"] not in seen:
                seen.add(row["url"])
                rows.append(row)
    previous = {}
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            item = json.loads(line)
            previous[item["url"]] = item
    todo = [r for r in rows if r["url"] not in previous
            or (retry_failed and previous[r["url"]].get("status") != 200)]
    by_host = collections.defaultdict(list)
    for row in todo:
        by_host[urllib.parse.urlsplit(row["url"]).netloc.lower()].append(row)
    print(f"{len(rows)} urls, {len(todo)} to fetch across {len(by_host)} hosts", flush=True)
    finished = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
        for results in pool.map(host_worker, by_host.values()):
            for item in results:
                previous[item["url"]] = item
            finished += len(results)
            print(f"  {finished} of {len(todo)}", flush=True)
    with OUT.open("w") as handle:
        for row in rows:
            if row["url"] in previous:
                handle.write(json.dumps(previous[row["url"]], ensure_ascii=False) + "\n")
    statuses = collections.Counter(previous[r["url"]].get("status") for r in rows if r["url"] in previous)
    print("status counts:", dict(statuses.most_common()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

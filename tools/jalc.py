#!/usr/bin/env python3
"""Pull article records of Japanese small-animal journals from the Japan Link Center (JaLC) REST API.

These J-STAGE journals register their DOIs with JaLC only, so Crossref and Europe PMC do not have them.
The JaLC API is open and needs no key. One request a second, one at a time. Resumable.

Terms read 2026-12-14 (general data service terms, in force 2025-11-19): DOI, bibliographic data and URI
may be used freely for any purpose; abstracts are not taken; heavy load on the service is forbidden.

The journals were picked on 2026-12-14 by searching the J-STAGE journal list by title for
獣医, 動物, ペット, 犬, イヌ, 小動物, 補助犬, veterinary, animal, pet, dog, canine (79 titles found),
then keeping the companion-animal ones that Crossref does not carry.

Usage: jalc.py            pull the journals in JOURNALS
       jalc.py discover   one sample record a J-STAGE prefix -> data/raw/jalc/journals.jsonl
Writes data/raw/jalc/<prefix>.jsonl   one line an article, slimmed (no author names, no abstract)
"""
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

RAW = pathlib.Path(__file__).resolve().parent.parent / "data" / "raw" / "jalc"
API = "https://api.japanlinkcenter.org"
AGENT = "dog-literature-index/0.1 (research script; python-urllib)"
JOURNALS = {  # DOI prefix -> journal, as registered at JaLC by J-STAGE
    "10.11252": "Journal of Animal Clinical Medicine (動物臨床医学)",
    "10.11266": "Journal of Pet Animal Nutrition (ペット栄養学会誌)",
    "10.11276": "Advances in Animal Cardiology (動物の循環器)",
    "10.3373": "Japanese Journal of Service Dog Research (日本補助犬科学研究)",
    "10.24678": "Japanese Journal of Veterinary Nephrology and Urology (日本獣医腎泌尿器学会誌)",
    "10.11254": "Animal Eye Research (比較眼科研究)",
    "10.69186": "Journal of Human and Animal Relations (ヒトと動物の関係学会誌)",
    "10.20652": "Animal Behaviour and Management (動物の行動と管理学会誌, 日本家畜管理学会誌・応用動物行動学会誌)",
    "10.34452": "Veterinary Nursing (動物看護)",
}


def get(url):
    for attempt in range(2):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(request, timeout=60) as reply:
                data = json.loads(reply.read().decode("utf-8"))
            time.sleep(0.5)
            return data
        except (urllib.error.URLError, TimeoutError, ValueError) as error:
            if getattr(error, "code", None) == 404:
                return None
            print("retry", url, error, flush=True)
            time.sleep(5)
    return None


def slim(data, journal):
    titles = {item.get("lang"): " ".join(filter(None, [item.get("title"), item.get("subtitle")]))
              for item in data.get("title_list") or []}
    names = {item.get("lang"): item.get("journal_title_name") for item in data.get("journal_title_name_list") or []
             if item.get("type") in (None, "full")}
    return {"doi": data.get("doi"), "title": [titles["en"]] if titles.get("en") else [],
            "original_title": [titles["ja"]] if titles.get("ja") else [],
            "journal": names.get("en") or journal, "journal_ja": names.get("ja"),
            "issn": [item.get("journal_id") for item in data.get("journal_id_list") or [] if item.get("type") == "ISSN"],
            "publisher": next((p.get("publisher_name") for p in data.get("publisher_list") or [] if p.get("lang") == "en"), None),
            "year": int((data.get("publication_date") or {}).get("publication_year") or 0) or None,
            "language": data.get("content_language"), "type": data.get("content_type"),
            "has_abstract": False, "license": [], "cited_by": None}


def encoded(doi):
    return urllib.parse.quote(doi, safe="").replace("%", "%25")  # the API wants the slash double-encoded


def discover():
    """One sample record for every J-STAGE prefix, to learn which journal sits behind it."""
    out = RAW / "journals.jsonl"
    done = {json.loads(line)["prefix"] for line in out.read_text(encoding="utf-8").splitlines()} if out.exists() else set()
    listing = get(f"{API}/prefixes?ra=JaLC")
    prefixes = [item["prefix"] for item in listing["data"]["items"] if item.get("siteId") == "SI/JST.JSTAGE"]
    with out.open("a", encoding="utf-8") as handle:
        for number, prefix in enumerate(prefixes, 1):
            if prefix in done:
                continue
            first = get(f"{API}/doilist/{prefix}?rows=1&page=1")
            items = ((first or {}).get("data") or {}).get("items") or []
            row = {"prefix": prefix, "dois": ((first or {}).get("message") or {}).get("total")}
            if items:
                record = get(f"{API}/dois/{encoded(items[0]['dois']['doi'])}")
                if record and record.get("data"):
                    row.update(slim(record["data"], None))
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            handle.flush()
            if number % 100 == 0:
                print(f"discover: {number} of {len(prefixes)}", flush=True)
    print("discover: finished", flush=True)
    return 0


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:] == ["discover"]:
        return discover()
    for prefix, journal in JOURNALS.items():
        out = RAW / f"{prefix}.jsonl"
        done = {json.loads(line)["doi"] for line in out.read_text(encoding="utf-8").splitlines()} if out.exists() else set()
        dois, page = [], 1
        while True:
            listing = get(f"{API}/doilist/{prefix}?rows=1000&page={page}")
            items = ((listing or {}).get("data") or {}).get("items") or []
            dois += [item["dois"]["doi"] for item in items]
            if not items or page >= ((listing or {}).get("message") or {}).get("totalPages", 1):
                break
            page += 1
        with out.open("a", encoding="utf-8") as handle:
            for number, doi in enumerate(dois, 1):
                if doi in done:
                    continue
                record = get(f"{API}/dois/{encoded(doi)}")
                if record and record.get("data"):
                    handle.write(json.dumps(slim(record["data"], journal), ensure_ascii=False) + "\n")
                    handle.flush()
                if number % 100 == 0:
                    print(f"{journal}: {number} of {len(dois)}", flush=True)
        print(f"{journal}: finished, {len(dois)} DOIs", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

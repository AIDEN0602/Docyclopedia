#!/usr/bin/env python3
"""Pull veterinary and companion-animal journal records from Crossref. Standard library only.

Crossref metadata is open and needs no key. This adds what Europe PMC lacks: Japanese, Korean, Chinese
and European-language veterinary journals (J-STAGE journals register their DOIs with Crossref).

Usage: crossref.py discover     list journals whose title has a veterinary or pet word, in any language
       crossref.py harvest      pull every work of each listed journal (resumable)
Writes data/raw/crossref/journals.jsonl
       data/raw/crossref/works/<issn>.jsonl.gz   one line a work, slimmed
       data/raw/crossref/works/<issn>.done

The public pool allows 5 requests a second. This script sends 1 a second, one at a time.
"""
import gzip
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

RAW = pathlib.Path(__file__).resolve().parent.parent / "data" / "raw" / "crossref"
API = "https://api.crossref.org"
AGENT = "dog-literature-index/0.1 (research script; python-urllib)"
PAUSE = 1.0
WORDS = ["veterinary", "veterinaria", "veterinária", "vétérinaire", "veterinaire", "veterinär", "veterinar",
         "veterinarni", "veterinární", "veterinarski", "veteriner", "veterinarija", "tierärztliche",
         "tierarztliche", "tiermedizin", "tierheilkunde", "kleintier", "kleintierpraxis", "diergeneeskunde",
         "diergeneeskundig", "weterynaryjna", "weterynaryjne", "weterynaria", "állatorvos", "zooterapia",
         "small animal", "companion animal", "canine", "dog", "dogs", "pet", "pets", "animal clinical",
         "animal hospital", "anthrozoology", "anthrozoös", "human-animal", "animal behavior", "animal behaviour",
         "animal welfare", "animal psychology", "zoonoses", "zoonosis", "rabies", "animal cardiology",
         "animal nutrition", "parasitology veterinary", "zootecnia veterinaria", "medicina veterinaria",
         "medicina veterinária", "médecine vétérinaire", "veterinärmedizin", "veteriner hekimliği",
         "ветеринар", "ветеринария", "兽医", "獸醫", "수의"]


def get(path, **params):
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(6):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(request, timeout=120) as reply:
                data = json.loads(reply.read().decode("utf-8"))
            time.sleep(PAUSE)
            return data["message"]
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as error:
            code = getattr(error, "code", None)
            if code == 404:
                return None
            time.sleep(20 * (attempt + 1))
    raise RuntimeError(f"Crossref kept failing for {url}")


def discover():
    RAW.mkdir(parents=True, exist_ok=True)
    found = {}
    for word in WORDS:
        offset = 0
        while True:
            message = get("/journals", query=word, rows=500, offset=offset)
            items = (message or {}).get("items") or []
            for journal in items:
                key = "|".join(sorted(journal.get("ISSN") or [])) or journal.get("title")
                found.setdefault(key, {"issn": sorted(journal.get("ISSN") or []), "title": journal.get("title"),
                                       "publisher": journal.get("publisher"),
                                       "dois": (journal.get("counts") or {}).get("total-dois", 0),
                                       "matched": word})
            offset += len(items)
            if len(items) < 500 or offset >= 5000:
                break
        print(f"{word}: {len(found)} journals so far", flush=True)
    with (RAW / "journals.jsonl").open("w", encoding="utf-8") as handle:
        for journal in sorted(found.values(), key=lambda j: -j["dois"]):
            handle.write(json.dumps(journal, ensure_ascii=False) + "\n")
    print(f"{len(found)} journals, {sum(j['dois'] for j in found.values()):,} DOIs")


def slim(work):
    year = ((work.get("issued") or {}).get("date-parts") or [[None]])[0][0]
    return {"doi": work.get("DOI"), "title": work.get("title") or [], "original_title": work.get("original-title") or [],
            "journal": (work.get("container-title") or [None])[0], "issn": work.get("ISSN") or [],
            "publisher": work.get("publisher"), "year": year, "language": work.get("language"),
            "type": work.get("type"), "has_abstract": bool(work.get("abstract")),
            "license": [item.get("URL") for item in work.get("license") or []],
            "cited_by": work.get("is-referenced-by-count")}


def harvest():
    works = RAW / "works"
    works.mkdir(parents=True, exist_ok=True)
    journals = [json.loads(line) for line in (RAW / "selected.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    for number, journal in enumerate(journals, 1):
        if not journal["issn"]:
            continue
        issn = journal["issn"][0]
        if (works / f"{issn}.done").exists():
            continue
        cursor, total, count = "*", None, 0
        with gzip.open(works / f"{issn}.jsonl.gz", "wt", encoding="utf-8") as handle:
            while True:
                message = get(f"/journals/{issn}/works", rows=1000, cursor=cursor)
                if not message or not message.get("items"):
                    break
                total = message.get("total-results")
                for work in message["items"]:
                    handle.write(json.dumps(slim(work), ensure_ascii=False) + "\n")
                count += len(message["items"])
                cursor = message.get("next-cursor")
                if not cursor or count >= (total or 0):
                    break
        (works / f"{issn}.done").write_text(f"{count} of {total}\n")
        print(f"{number} of {len(journals)}: {journal['title']} {count:,}", flush=True)


if __name__ == "__main__":
    {"discover": discover, "harvest": harvest}[sys.argv[1]]()

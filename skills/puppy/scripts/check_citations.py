#!/usr/bin/env python3
"""Check that every 'Author Year, PMID n' or 'Author Year, DOI x' link in the references is a real paper by that author and year."""
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

from search_pubmed import get, parse_articles

CITE = re.compile(r"\[([^\],]+?) (\d{4}), (PMID|DOI) ([^\]]+)\]")
REFS = pathlib.Path(__file__).resolve().parent.parent / "references"


def norm(text):
    return re.sub(r"[^a-z]", "", text.lower().replace("í", "i"))


def crossref(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    request = urllib.request.Request(url, headers={"User-Agent": "puppy-brief/0.1"})
    with urllib.request.urlopen(request, timeout=40) as response:
        work = json.load(response)["message"]
    time.sleep(0.3)
    family = (work.get("author") or [{}])[0].get("family", "")
    years = {str(work[k]["date-parts"][0][0]) for k in ("issued", "published-print", "published-online") if k in work and work[k]["date-parts"][0][0]}
    return family, years


def main():
    cites = {(a, y, k, v.strip()) for f in REFS.glob("*.md") for a, y, k, v in CITE.findall(f.read_text())}
    pmids = sorted({v for _, _, k, v in cites if k == "PMID"})
    pubmed = {}
    for i in range(0, len(pmids), 100):
        pubmed.update({r["pmid"]: r for r in parse_articles(get("efetch.fcgi", db="pubmed", retmode="xml", id=",".join(pmids[i:i + 100])))})
    bad = 0
    for author, year, kind, value in sorted(cites):
        if kind == "PMID":
            record = pubmed.get(value)
            found, years = (record["first_author"], {record["year"]}) if record else ("", set())
        else:
            found, years = crossref(value)
        if not found or norm(author).replace("etal", "") not in norm(found) and norm(found) not in norm(author) or year not in years:
            print(f"BAD {author} {year} {kind} {value}: found '{found}' {sorted(years)}")
            bad += 1
    print(f"{len(cites)} citations checked, {bad} bad")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

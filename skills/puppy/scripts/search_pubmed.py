#!/usr/bin/env python3
"""Search PubMed for dog research and print title, citation and abstract. Standard library only."""
import argparse
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
SPECIES = "(dog[tiab] OR dogs[tiab] OR puppy[tiab] OR puppies[tiab] OR canine[tiab])"
SIZE_TERMS = {
    "small": '("small breed" OR "small breeds" OR "toy breed" OR "toy breeds" OR "small dog" OR "small dogs")',
    "large": '("large breed" OR "large breeds" OR "giant breed" OR "giant breeds" OR "large dog" OR "large dogs")',
}
DOG_WORD = re.compile(r"\b(dog|dogs|puppy|puppies|canine|canines)\b", re.I)


def build_query(terms, size="any", since=None):
    parts = [f"({terms})", SPECIES]
    if size in SIZE_TERMS:
        parts.append(SIZE_TERMS[size])
    if since:
        parts.append(f"{since}:3000[dp]")
    return " AND ".join(parts)


def get(path, **params):
    url = BASE + path + "?" + urllib.parse.urlencode({"tool": "puppy-brief", **params})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=40) as response:
                data = response.read()
            time.sleep(0.4)  # NCBI allows 3 requests a second without a key
            return data
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))


def parse_articles(xml_bytes):
    records = []
    for node in ET.fromstring(xml_bytes).findall("PubmedArticle"):
        article = node.find("MedlineCitation/Article")
        date = article.find("Journal/JournalIssue/PubDate")
        year = date.findtext("Year") or (date.findtext("MedlineDate") or "")[:4]
        author = article.find("AuthorList/Author/LastName")
        records.append({
            "pmid": node.findtext("MedlineCitation/PMID"),
            "title": "".join(article.find("ArticleTitle").itertext()),
            "year": year,
            "journal": article.findtext("Journal/ISOAbbreviation") or "",
            "first_author": author.text if author is not None else "",
            "types": [t.text for t in article.findall("PublicationTypeList/PublicationType")],
            "abstract": " ".join("".join(a.itertext()) for a in article.findall("Abstract/AbstractText")),
        })
    return records


def is_about_dogs(record):
    return bool(DOG_WORD.search(record["title"] + " " + record["abstract"]))


def search(terms, size="any", since=None, limit=10):
    import json
    query = build_query(terms, size, since)
    ids = json.loads(get("esearch.fcgi", db="pubmed", retmode="json", term=query, retmax=limit * 2, sort="relevance"))["esearchresult"]["idlist"]
    if not ids:
        return []
    records = parse_articles(get("efetch.fcgi", db="pubmed", retmode="xml", id=",".join(ids)))
    return [r for r in records if is_about_dogs(r)][:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms")
    parser.add_argument("--size", choices=["small", "large", "any"], default="any")
    parser.add_argument("--since", type=int, help="earliest publication year")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    results = search(args.terms, args.size, args.since, args.limit)
    if not results:
        print("No dog studies found for this search. Report that, and name the terms used.")
        return 0
    for r in results:
        print(f"{r['first_author']} {r['year']}, PMID {r['pmid']} | {r['journal']} | {', '.join(r['types'][:2])}")
        print(f"https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/")
        print(r["title"])
        print(r["abstract"] or "(no abstract in PubMed: do not cite findings from this record)")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())

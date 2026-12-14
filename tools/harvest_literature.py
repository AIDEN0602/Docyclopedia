#!/usr/bin/env python3
"""Pull every dog-keeping paper from Europe PMC for a span of years.

Usage: harvest_literature.py START_YEAR END_YEAR
Writes data/raw/epmc/<start>-<end>/page_NNNNN.jsonl.gz, 500 records a page.
Rerunning a finished span does nothing. A span cut off midway resumes from its saved cursor.

data/raw holds abstracts, which belong to their publishers: it stays out of git.
"""
import gzip
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import epmc

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data" / "raw" / "epmc"


def slim(r):
    journal = (r.get("journalInfo") or {}).get("journal") or {}
    mesh = (r.get("meshHeadingList") or {}).get("meshHeading") or []
    urls = (r.get("fullTextUrlList") or {}).get("fullTextUrl") or []
    return {
        "id": r.get("id"), "source": r.get("source"), "pmid": r.get("pmid"), "pmcid": r.get("pmcid"),
        "doi": r.get("doi"), "title": r.get("title"), "authors": r.get("authorString"),
        "journal": journal.get("title"), "journal_abbr": journal.get("isoabbreviation"),
        "issn": journal.get("issn") or journal.get("essn"),
        "year": r.get("pubYear"), "date": r.get("firstPublicationDate"), "language": r.get("language"),
        "pub_types": (r.get("pubTypeList") or {}).get("pubType") or [],
        "mesh": [m.get("descriptorName") for m in mesh],
        "mesh_major": [m.get("descriptorName") for m in mesh if m.get("majorTopic_YN") == "Y"],
        # MeSH marks animal-patient papers with the subheading "veterinary" (Surgery/veterinary).
        "mesh_vet": any(q.get("qualifierName") == "veterinary"
                        for m in mesh for q in (m.get("meshQualifierList") or {}).get("meshQualifier") or []),
        "keywords": (r.get("keywordList") or {}).get("keyword") or [],
        "abstract": r.get("abstractText"),
        "open_access": r.get("isOpenAccess") == "Y", "license": r.get("license"),
        "in_pmc": r.get("inPMC") == "Y", "has_pdf": r.get("hasPDF") == "Y",
        "cited_by": r.get("citedByCount"),
        "free_urls": [u.get("url") for u in urls if u.get("availabilityCode") in ("OA", "F")],
    }


def main():
    start, end = int(sys.argv[1]), int(sys.argv[2])
    out = ROOT / f"{start}-{end}"
    done = out / "DONE"
    if done.exists():
        print(f"{start}-{end}: already done, {done.read_text().strip()}")
        return 0
    out.mkdir(parents=True, exist_ok=True)
    # Resume from the saved cursor if a run was cut off.
    state_file = out / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {"cursor": "*", "page": 0, "total": 0}
    # From 2000 on, take every dog paper: newer records often have no MeSH yet, and
    # Europe PMC's JOURNAL field only matches a full title. Before 2000 most dog papers
    # are physiology experiments, so keep the MeSH filter there. Tagging sorts the rest.
    base = epmc.DOG if start >= 2000 else epmc.QUERY
    query = f"{base} AND PUB_YEAR:[{start} TO {end}]"
    total = state["total"]
    for records, hits, next_cursor in epmc.pages(query, page_size=500, cursor=state["cursor"]):
        state["page"] += 1
        with gzip.open(out / f"page_{state['page']:05d}.jsonl.gz", "wt", encoding="utf-8") as handle:
            for record in records:
                handle.write(json.dumps(slim(record), ensure_ascii=False) + "\n")
        total += len(records)
        state.update(cursor=next_cursor, total=total)
        state_file.write_text(json.dumps(state))
        print(f"{start}-{end}: {total:,} of {hits:,}", flush=True)
    done.write_text(f"{total} records\n")
    print(f"{start}-{end}: finished, {total:,} records")
    return 0


if __name__ == "__main__":
    sys.exit(main())

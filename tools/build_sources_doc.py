#!/usr/bin/env python3
"""Write data/SOURCES.md and data/literature/journals.csv: where every row in this repository came from.

Usage: build_sources_doc.py
Reads the merged registry, the two paper indexes and the fetch logs. Every count in the document is
computed here, so run it again after any rebuild. Standard library only.
"""
import collections
import csv
import gzip
import json
import pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
SOURCES = DATA / "sources"
LITERATURE = DATA / "literature"


def lines(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def cell(text):
    return str(text or "").replace("|", "/").replace("\n", " ").strip()


def main():
    registry = list(lines(SOURCES / "registry.jsonl"))
    archive_rows = sum("Internet Archive copy" in (row.get("fetch_note") or "") for row in registry)
    routes = collections.Counter(item["route"].split("/")[2] for item in lines(SOURCES / "alt_check.jsonl"))
    socrata = sum(count for host, count in routes.items()
                  if host not in ("laws.e-gov.go.jp", "www.elegislation.gov.hk", "repository.officiele-overheidspublicaties.nl"))

    journals = collections.defaultdict(lambda: collections.Counter())
    via_total = collections.Counter()
    via_kept = collections.Counter()
    for name in ("index.jsonl.gz", "index_crossref.jsonl.gz"):
        for row in lines(LITERATURE / name):
            via = row.get("via") or "Europe PMC"
            via_total[via] += 1
            if row.get("scope") == "kept":
                via_kept[via] += 1
                journals[(row.get("journal") or "(no journal named)").strip()][via] += 1
    with (LITERATURE / "journals.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["journal", "kept_papers", "via"])
        for journal, counts in sorted(journals.items(), key=lambda item: (-sum(item[1].values()), item[0])):
            writer.writerow([journal, sum(counts.values()),
                             "; ".join(f"{via} {count}" for via, count in counts.most_common())])

    publishers = collections.defaultdict(lambda: {"rows": 0, "sites": set(), "name": "", "tiers": collections.Counter()})
    for row in registry:
        entry = publishers[(row["country"], row["org_en"])]
        entry["rows"] += 1
        entry["name"] = row["org"]
        entry["sites"].add(row["url"].split("/")[2])
        entry["tiers"][row["tier"]] += 1
    countries = collections.Counter(row["country"] for row in registry)
    names = len({row["org_en"] for row in registry})

    out = ["# Sources", "",
           "Where every row in this repository came from. All pulls and checks were made on 2026-12-14. "
           "This file is written by `tools/build_sources_doc.py`; do not edit it by hand.", "",
           "## How a row shows its source", "",
           "| Collection | Fields that carry the source |", "|---|---|",
           "| `sources/registry.jsonl`, `registry.csv` | `url` (the document), `org` and `org_en` (publisher), `checked` (date read), "
           "`license` (reuse line printed on the page), `fetch_note` (which copy was read when the live page was blocked), "
           "`review` and `review_note` (result of the second reading) |",
           "| `literature/index.jsonl.gz`, `index_crossref.jsonl.gz` | `via` (the service the record was pulled from), "
           "`record_url` (the record or DOI page), `retrieved` (date), `journal`, `doi`, `pmid` |", "",
           "## Services the rows were pulled from", "",
           "| Service | Address | What was taken | Rows | Access and terms as found |", "|---|---|---|---|---|",
           f"| Europe PMC | https://www.ebi.ac.uk/europepmc/webservices/rest/search | identifiers, title, journal, year, language, "
           f"subject headings and license flag of papers that mention dogs | {via_total['Europe PMC']:,} papers | open REST service, no key; abstracts and full text were not copied |",
           f"| Crossref | https://api.crossref.org/journals/{{issn}}/works | DOI, title, original-language title, journal, year of every "
           f"article in 569 veterinary and pet journals; papers whose title names dogs were kept | {via_total['Crossref']:,} papers | "
           "open REST service, no key; the public pool allowed 5 requests a second and the script sent 1 |",
           f"| JaLC (Japan Link Center) | https://api.japanlinkcenter.org | DOI, Japanese and English title, journal, year for Japanese "
           f"small-animal journals that register DOIs only at JaLC | {via_total['JaLC (Japan Link Center)']:,} papers | open REST service, no key; "
           "the general data service terms (in force 2025-11-19, Article 5) let DOI, bibliographic data and URI be used freely for any purpose; abstracts were not taken |",
           f"| The publishers' own pages | the `url` of each registry row | the row describes the document; the document stays with its publisher | "
           f"{len(registry):,} registry rows from {names:,} publishers | each row's `license` column quotes the reuse line on the page, or says not stated |",
           f"| Internet Archive Wayback Machine | https://web.archive.org | an archived copy, read when the live page blocked the download; "
           f"the snapshot address is in `fetch_note` | {archive_rows} registry rows | public archive, read only |",
           f"| e-Gov law API, Japan | https://laws.e-gov.go.jp/api/2/law_data/{{law_id}} | statute text, to check the row | "
           f"{routes['laws.e-gov.go.jp']} registry rows | government open API, no key |",
           f"| Hong Kong e-Legislation | https://www.elegislation.gov.hk | the official RTF copy of an ordinance | {routes['www.elegislation.gov.hk']} registry rows | government site |",
           f"| Dutch official publications repository | https://repository.officiele-overheidspublicaties.nl | the XML copy of a statute | "
           f"{routes['repository.officiele-overheidspublicaties.nl']} registry row | government site |",
           f"| City and state open-data portals (Socrata) | `/api/views/{{id}}.json` on each portal | dataset description and row count | {socrata} registry rows | open-data portals, no key |",
           "",
           "Not used, and why: J-STAGE WebAPI (its terms forbid keeping a bulk copy), OpenAlex and KCI (a key is required), "
           "CNKI (paid), law.go.kr open API (a registered key is required).", "",
           "## Paper index by source", "",
           "| Service | Papers in the index | Of which about dogs people keep (`scope` kept) |", "|---|---|---|"]
    for via, total in via_total.most_common():
        out.append(f"| {via} | {total:,} | {via_kept[via]:,} |")
    out += ["", f"Every journal with its paper count is in `literature/journals.csv` ({len(journals):,} journals). The 40 largest:", "",
            "| Journal | Kept papers | Pulled from |", "|---|---|---|"]
    for journal, counts in sorted(journals.items(), key=lambda item: -sum(item[1].values()))[:40]:
        out.append(f"| {cell(journal)} | {sum(counts.values()):,} | {'; '.join(f'{via} {count:,}' for via, count in counts.most_common())} |")

    out += ["", "## Registry publishers by country", "",
            f"{len(registry):,} rows from {names:,} publishers in {len(countries)} country and region codes "
            "(INT is an international body, EU the European Union). The same list as a spreadsheet is `sources/publishers.csv`. "
            "The address of every single document is the `url` column of `sources/registry.csv`.", ""]
    for country, total in sorted(countries.items(), key=lambda item: (-item[1], item[0])):
        out += [f"### {country} ({total} row{'s' if total > 1 else ''})", "", "| Publisher | Name as published | Rows | Kind | Sites |", "|---|---|---|---|---|"]
        mine = [(key[1], entry) for key, entry in publishers.items() if key[0] == country]
        for name, entry in sorted(mine, key=lambda item: (-item[1]["rows"], item[0])):
            kinds = ", ".join(tier for tier, _ in entry["tiers"].most_common())
            original = "" if cell(entry["name"]) == cell(name) else cell(entry["name"])
            out.append(f"| {cell(name)} | {original} | {entry['rows']} | {kinds} | {', '.join(sorted(entry['sites']))} |")
        out.append("")
    (DATA / "SOURCES.md").write_text("\n".join(out), encoding="utf-8")
    print(f"wrote data/SOURCES.md ({len(out)} lines) and data/literature/journals.csv ({len(journals)} journals)")
    print("papers by service", dict(via_total), "kept", dict(via_kept))


if __name__ == "__main__":
    main()

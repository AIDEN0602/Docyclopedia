#!/usr/bin/env python3
"""Tag the Crossref journal records and write the dog papers that Europe PMC does not have.

Usage: tag_crossref.py
Reads   data/raw/crossref/works/*.jsonl.gz      (from crossref.py harvest)
        data/raw/jalc/*.jsonl                   (from jalc.py)
        data/literature/index.jsonl.gz          (to skip papers already indexed, matched by DOI)
Writes  data/literature/index_crossref.jsonl.gz one line a paper whose title names dogs, in any language
        data/literature/summary_crossref.json

Rules only. A paper gets in when its title or original-language title has a word for dog.
Topics are matched on the English title, so papers with no English title mostly have no topic.
"""
import collections
import gzip
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import tag_literature as base

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"
DOG = re.compile(
    r"犬|イヌ|ドッグ|반려견|강아지|애견|\bdogs?\b|\bcanines?\b|\bcanis\b|\bpupp(y|ies)\b|"
    r"\bchiens?\b|\bchiennes?\b|\bchiots?\b|\bcanin(e|s|es)\b|\bhund(e|en|es|ar|er|ene|ens)?\b|\bhündin|"
    r"\bwelpen?\b|\bperr[oa]s?\b|\bcachorr[oa]s?\b|\bcanin[oa]s?\b|\bcane\b|\bcani\b|\bcuccioli?\b|"
    r"\bhond(en|je|jes)?\b|\bpies\b|\bps[aóy]\b|\bpsów\b|\bps[ůiy]\b|\bcão\b|\bcães\b|\bcadelas?\b|"
    r"\bköpe[kğ]|собак|\bkoira|\bkuty[aá]|\bcâin[ei]", re.I)
STAGE_EXTRA = {
    "puppy": re.compile(r"子犬|仔犬|幼犬|幼齢|\bwelpen?\b|\bchiots?\b|\bcachorr[oa]s?\b|\bcuccioli?\b|\bpups?\b|"
                        r"\bszczeni|\bštěn|\bvalp", re.I),
    "senior": re.compile(r"老犬|高齢|老齢|\balte[rn]? hunde?\b|\bâgés?\b|geriatr|gériatr|\bsenior|\banzian|\bidos[oa]s?\b", re.I),
    "breeding": re.compile(r"繁殖|妊娠|分娩|交配|\bträchtig|\bgestat|\bgestac|\bzucht\b|\bélevage\b|\ballevament", re.I),
}
OPEN = re.compile(r"creativecommons\.org/(licenses/by(-sa)?/|publicdomain/)", re.I)


THREE = {"en": "eng", "de": "ger", "fr": "fre", "es": "spa", "pt": "por", "tr": "tur", "ja": "jpn", "ko": "kor",
         "pl": "pol", "ru": "rus", "it": "ita", "nl": "dut", "cs": "cze", "zh": "chi"}  # the codes Europe PMC uses


def language(row, titles):
    if re.search(r"[぀-ヿ]", titles):
        return "jpn"
    if re.search(r"[가-힣]", titles):
        return "kor"
    if re.search(r"[一-鿿]", titles):
        return "jpn or chi"
    if re.search(r"[Ѐ-ӿ]", titles):
        return "rus or other Cyrillic"
    return THREE.get(row.get("language"), row.get("language")) or "unknown"


def plain(title):
    return re.sub(r"[^a-z0-9]+", " ", (title or "").lower()).strip()


def main():
    have = set()
    same_title = {}  # (title, year) -> Europe PMC id, to flag a paper that may be in both indexes under two DOIs
    with gzip.open(ROOT / "literature" / "index.jsonl.gz", "rt", encoding="utf-8") as handle:
        for line in handle:
            paper = json.loads(line)
            if paper.get("doi"):
                have.add(paper["doi"].lower())
            key = (plain(paper.get("title")), paper.get("year"))
            if len(key[0]) > 25:
                same_title.setdefault(key, paper["id"])
    files = sorted((ROOT / "raw" / "crossref" / "works").glob("*.jsonl.gz"))
    files += sorted((ROOT / "raw" / "jalc").glob("10.*.jsonl"))  # Japanese journals registered at JaLC only
    counts = {key: collections.Counter() for key in ("via", "journal", "language", "topic", "life_stage", "decade", "scope")}
    read = already = no_dog = written = possible = 0
    seen = set()
    with gzip.open(ROOT / "literature" / "index_crossref.jsonl.gz", "wt", encoding="utf-8") as out:
        for file in files:
            via = "Crossref" if file.suffix == ".gz" else "JaLC (Japan Link Center)"
            with (gzip.open if file.suffix == ".gz" else open)(file, "rt", encoding="utf-8") as handle:
                for line in handle:
                    row = json.loads(line)
                    doi = (row.get("doi") or "").lower()
                    if not doi or doi in seen:
                        continue
                    seen.add(doi)
                    read += 1
                    if doi in have:
                        already += 1
                        continue
                    titles = " ; ".join([*row.get("title", []), *row.get("original_title", [])])
                    if not DOG.search(titles):
                        no_dog += 1
                        continue
                    lowered = titles.lower()
                    scope = "lab" if base.LAB_TEXT.search(titles) else "kept"
                    stages = {name for name, pattern in base.STAGES.items() if pattern.search(lowered)}
                    stages |= {name for name, pattern in STAGE_EXTRA.items() if pattern.search(titles)}
                    licenses = row.get("license") or []
                    record = {
                        "id": doi, "source": "CROSSREF" if via == "Crossref" else "JALC", "pmid": None, "pmcid": None, "doi": doi,
                        "title": html.unescape((row.get("title") or [""])[0]),
                        "original_title": (row.get("original_title") or [None])[0],
                        "journal": html.unescape(row.get("journal") or "").strip(), "year": row.get("year"),
                        "language": language(row, titles), "scope": scope, "study_type": "not classified",
                        "topics": [name for name, pattern in base.TOPICS.items() if pattern.search(lowered)],
                        "life_stage": sorted(stages), "has_abstract": bool(row.get("has_abstract")),
                        "open_access": None, "license": licenses[0] if licenses else None,
                        "full_text_reusable": any(OPEN.search(url or "") for url in licenses),
                        "cited_by": row.get("cited_by") or 0,
                        "via": via, "record_url": f"https://doi.org/{doi}", "retrieved": "2026-12-14",
                    }
                    twin = same_title.get((plain(record["title"]), record["year"]))
                    if twin:
                        record["possible_duplicate_of"] = twin
                        possible += 1
                    out.write(json.dumps(record, ensure_ascii=False) + "\n")
                    written += 1
                    counts["scope"][scope] += 1
                    counts["via"][via] += 1
                    counts["journal"][record["journal"] or "unknown"] += 1
                    counts["language"][record["language"]] += 1
                    if record["year"]:
                        counts["decade"][f"{record['year'] // 10 * 10}s"] += 1
                    for topic in record["topics"] or ["(no topic matched)"]:
                        counts["topic"][topic] += 1
                    for stage in record["life_stage"] or ["(not stated)"]:
                        counts["life_stage"][stage] += 1
    summary = {"journals_read": len(files), "records_read": read, "already_in_europe_pmc_index": already,
               "title_does_not_name_dogs": no_dog, "dog_papers_added": written,
               "added_with_same_title_and_year_as_a_europe_pmc_paper": possible,
               **{key: dict(counter.most_common(200)) for key, counter in counts.items()}}
    (ROOT / "literature" / "summary_crossref.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if not isinstance(v, dict)}, indent=1))
    print("languages", dict(counts["language"].most_common(12)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Data

Two collections, built on 2026-12-14. Both are lists of where good dog information lives. Neither one copies the documents.

## 1. Source registry: `sources/registry.jsonl` and `sources/registry.csv`

1,285 documents and datasets about raising puppies, adult dogs and senior dogs, from 103 country and region codes in 46 languages. One row a document: who published it, what it covers, how it may be reused, and whether a checker confirmed the row against the page.

| Tier | Rows |
|---|---|
| official_guidance (ministries, agencies, cities) | 411 |
| expert_org (charities, kennel clubs, university hospitals) | 244 |
| law (statutes, regulations, official codes) | 219 |
| guideline (veterinary associations and specialist colleges) | 209 |
| dataset | 132 |
| industry | 42 |
| peer_reviewed | 28 |

Row format and the 43 topic codes are in `sources/SCHEMA.md`.

### How the rows were checked

1. `tools/check_links.py` opened every URL once and saved the page text locally (not in this repository, since the pages belong to their publishers).
2. `tools/check_contains.py` looked for every figure in a row's description in the saved text.
3. A second reader compared each row with the saved text and wrote a verdict to `sources/review/*.jsonl`. `tools/apply_review.py` applied the verdicts and logged every change in `sources/review/changes.log`.
4. Pages that blocked the download were read from an Internet Archive copy (`tools/fetch_archive.py`) or from the publisher's own data route (`tools/fetch_alt.py`). The row's `fetch_note` names the copy used.

The `review` column carries the result:

| `review` | Rows | Meaning |
|---|---|---|
| `ok` | 733 | the row matched the saved page |
| `fixed` | 510 | the checker corrected one or more fields; the old and new values are in `changes.log` |
| `unsupported` | 14 | the saved page was a shell or a block page; `contains` is "not read" and the unchecked description sits in `contains_unverified` |
| empty | 28 | no page could be saved, live or archived, so nobody checked the row |

56 rows were removed as bare homepages, generic portals, news items or pages with no dog content. They are kept in `sources/dropped.jsonl` with the reason.

Known limits:

- Two checkers read the same 94 rows independently and gave the same verdict on 64 (68%). Most disagreements were over year, license wording and scope. Treat `year` and `license` as the least reliable columns.
- `license` is the reuse line printed on the page. 804 rows say "not stated", which means no line was printed, not that reuse is allowed.
- Thin coverage: 25 countries have 1 row. No official dog document was found online for Zimbabwe, Ghana, Senegal, Cameroon, Ivory Coast, Jordan, Lebanon, Kuwait, Bahrain, Iraq, Laos, Malawi, Mozambique, Panama, Venezuela, Honduras, Jamaica, Trinidad and Tobago, Barbados or the Bahamas.
- The Korean statute pages on law.go.kr could not be read (script shell, and the open API needs a registered key), so the 5 Korean statute rows are `unsupported`.

## 2. Literature index: `literature/index.jsonl.gz`

188,969 papers that mention dogs, pulled from Europe PMC (which mirrors PubMed) with `tools/harvest_literature.py` and tagged by fixed rules in `tools/tag_literature.py`. No model read these. The index holds identifiers, title, journal, year, language and tags. It does not hold abstracts.

| `scope` | Papers | Meaning |
|---|---|---|
| `kept` | 121,202 | about dogs people keep: a veterinary patient, a pet, a working dog, a shelter dog |
| `lab` | 14,538 | the dog is a laboratory model for human medicine |
| `unsorted` | 53,229 | no signal either way, mostly cell lines, canine teeth in dentistry, and patents |

Within `kept`: 95,848 have an abstract at the source, and 20,577 have full text under CC BY, CC BY-SA or CC0. Life stage tags: 5,302 puppy, 3,049 senior, 6,225 breeding. Counts by topic, study type, language and decade are in `literature/summary.json`.

Known limits:

- From 2000 on, every paper that mentions dogs was pulled. Before 2000, only papers with a pet or veterinary subject heading were pulled.
- 94% of `kept` papers are in English. Europe PMC indexes few Korean, Japanese and Chinese journals. KCI (Korea), J-STAGE (Japan) and CNKI (China) were not harvested: KCI and CNKI need a key or payment, and the J-STAGE terms do not allow keeping a bulk copy.
- Tags come from words in the title, subject headings and keywords, so 9,392 `kept` papers have no topic.

## Rebuilding

```sh
printf '2024 2027\n2020 2023\n2015 2019\n2009 2014\n2000 2008\n0 1999\n' | xargs -P 6 -L 1 python3 tools/harvest_literature.py
python3 tools/tag_literature.py
python3 tools/validate_sources.py data/sources/parts/*.jsonl
python3 tools/check_links.py
python3 tools/check_contains.py
python3 tools/apply_review.py
python3 tools/merge_sources.py
```

Downloads land in `data/raw/`, which git ignores.

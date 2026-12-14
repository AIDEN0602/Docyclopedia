# Data

Two collections, built on 2026-12-14. Both are lists of where good dog information lives. Neither one copies the documents. Where each row came from, service by service and publisher by publisher, is in `SOURCES.md`.

## 1. Source registry: `sources/registry.jsonl` and `sources/registry.csv`

1,551 documents and datasets about raising puppies, adult dogs and senior dogs, from 689 publishers in 103 country and region codes and 48 languages. One row a document: who published it, what it covers, how it may be reused, and whether a checker confirmed the row against the page.

| Tier | Rows |
|---|---|
| official_guidance (ministries, agencies, cities) | 445 |
| expert_org (charities, kennel clubs, university hospitals) | 263 |
| law (statutes, regulations, official codes) | 219 |
| guideline (veterinary associations and specialist colleges) | 209 |
| dataset (statistics tables, registers, survey files) | 302 |
| industry (insurers, pet food associations) | 85 |
| peer_reviewed | 28 |

Row format and the 43 topic codes are in `sources/SCHEMA.md`. Japan has 193 rows, 68 of them statistics tables: the Ministry of the Environment's yearly animal-welfare administration tables, the Anicom insurance white papers, the Japan Pet Food Association ownership survey, Japan Kennel Club registrations and Tokyo's ward tables. Europe has 564 rows, 117 of them datasets.

### How the rows were checked

1. `tools/check_links.py` opened every URL once and saved the page text locally (not in this repository, since the pages belong to their publishers).
2. `tools/check_contains.py` looked for every figure in a row's description in the saved text.
3. A second reader compared each row with the saved text and wrote a verdict to `sources/review/*.jsonl`. `tools/apply_review.py` applied the verdicts and logged every change in `sources/review/changes.log`.
4. Pages that blocked the download were read from an Internet Archive copy (`tools/fetch_archive.py`) or from the publisher's own data route (`tools/fetch_alt.py`). The row's `fetch_note` names the copy used.

The `review` column carries the result:

| `review` | Rows | Meaning |
|---|---|---|
| `ok` | 901 | the row matched the saved page |
| `fixed` | 608 | the checker corrected one or more fields; the old and new values are in `changes.log` |
| `unsupported` | 14 | the saved page was a shell or a block page; `contains` is "not read" and the unchecked description sits in `contains_unverified` |
| empty | 28 | no page could be saved, live or archived, so nobody checked the row |

60 rows were removed as bare homepages, generic portals, news items or pages with no dog content. They are kept in `sources/dropped.jsonl` with the reason.

Known limits:

- Two checkers read the same 94 rows independently and gave the same verdict on 64 (68%). Most disagreements were over year, license wording and scope. Treat `year` and `license` as the least reliable columns.
- `license` is the reuse line printed on the page. 1,111 rows say "not stated", which means no line was printed, not that reuse is allowed.
- Thin coverage: 25 countries have 1 row. No official dog document was found online for Zimbabwe, Ghana, Senegal, Cameroon, Ivory Coast, Jordan, Lebanon, Kuwait, Bahrain, Iraq, Laos, Malawi, Mozambique, Panama, Venezuela, Honduras, Jamaica, Trinidad and Tobago, Barbados or the Bahamas.
- The Korean statute pages on law.go.kr could not be read (script shell, and the open API needs a registered key), so the 5 Korean statute rows are `unsupported`.
- `year` on a statistics table is the data year printed in the file. Japanese fiscal-year tables carry the fiscal year, so a 令和6年度 table has 2024.
- Searched and not found as open tables: Japan Kennel Club hip and elbow results by breed, Japanese police-dog counts, and national dog population counts for Greece, Czechia, Slovakia, Romania, Bulgaria, Croatia, Slovenia, Estonia, Latvia and Lithuania beyond the Fédération Cynologique Internationale (FCI) country tables.

## 2. Literature index: `literature/index.jsonl.gz` and `literature/index_crossref.jsonl.gz`

Two files, 223,984 papers. Every row names the service it came from (`via`), the page of the record (`record_url`) and the date.

### `index.jsonl.gz`

188,969 papers that mention dogs, pulled from Europe PMC (which mirrors PubMed) with `tools/harvest_literature.py` and tagged by fixed rules in `tools/tag_literature.py`. No model read these. The index holds identifiers, title, journal, year, language and tags. It does not hold abstracts.

| `scope` | Papers | Meaning |
|---|---|---|
| `kept` | 121,202 | about dogs people keep: a veterinary patient, a pet, a working dog, a shelter dog |
| `lab` | 14,538 | the dog is a laboratory model for human medicine |
| `unsorted` | 53,229 | no signal either way, mostly cell lines, canine teeth in dentistry, and patents |

Within `kept`: 95,848 have an abstract at the source, and 20,577 have full text under CC BY, CC BY-SA or CC0. Life stage tags: 5,302 puppy, 3,049 senior, 6,225 breeding. Counts by topic, study type, language and decade are in `literature/summary.json`.

### `index_crossref.jsonl.gz`

35,015 more papers that the first file does not have, from journals Europe PMC does not index. `tools/crossref.py` pulled every article record of 569 veterinary and pet journals from Crossref (581,000 records), `tools/jalc.py` pulled 9 Japanese small-animal journal groups from JaLC, the Japan Link Center (5,083 records), and `tools/tag_crossref.py` kept the papers whose title names dogs in any language.

| Pulled from | Papers | Largest journals, with `kept` papers |
|---|---|---|
| Crossref | 33,839 | Journal of the Japan Veterinary Medical Association 1,215, Veterinary Record Case Reports 1,197, Journal of Veterinary Behavior 977, Arquivo Brasileiro de Medicina Veterinária e Zootecnia 903, Journal of Veterinary Clinics (Korea) 578 |
| JaLC | 1,176 | Journal of Animal Clinical Medicine 343, Journal of Pet Animal Nutrition 267, Advances in Animal Cardiology 209 (25 under its older name), Japanese Journal of Service Dog Research 130 |

2,633 of these papers have a Japanese title (the first file has 131), 888 are German, 605 French, 498 Cyrillic, 325 Turkish. 3,722 carry the title in the paper's own language in `original_title`. 34,852 are `kept` and 163 `lab`. Life stage tags: 758 puppy, 228 senior, 427 breeding. 2,861 have an open license on the full text. Counts are in `literature/summary_crossref.json`, and every journal with its count is in `literature/journals.csv`.

Known limits:

- From 2000 on, every paper that mentions dogs was pulled. Before 2000, only papers with a pet or veterinary subject heading were pulled.
- 94% of `kept` papers in the first file are in English, because Europe PMC indexes few Korean, Japanese and Chinese journals. The second file closes part of that gap for Japan and Korea. KCI (Korea) and CNKI (China) were not harvested: they need a key or payment. The J-STAGE WebAPI was not used because its terms do not allow keeping a bulk copy; the same journals' title records were taken from Crossref and JaLC, whose terms allow it.
- The second file is picked by title only. A paper about dogs whose title does not say so is missing, and 11,835 papers have no topic because topics are matched on English words.
- 1,696 papers in the second file have the same title and year as a Europe PMC paper under another DOI. They carry `possible_duplicate_of` and were left in.
- Crossref gives no language for 14,108 papers; their `language` is `unknown`.
- Tags come from words in the title, subject headings and keywords, so 9,392 `kept` papers have no topic.

## Rebuilding

```sh
printf '2024 2027\n2020 2023\n2015 2019\n2009 2014\n2000 2008\n0 1999\n' | xargs -P 6 -L 1 python3 tools/harvest_literature.py
python3 tools/tag_literature.py
python3 tools/crossref.py discover   # then pick journals into data/raw/crossref/selected.jsonl
python3 tools/crossref.py harvest
python3 tools/jalc.py
python3 tools/tag_crossref.py
python3 tools/validate_sources.py data/sources/parts/*.jsonl
python3 tools/check_links.py
python3 tools/check_contains.py
python3 tools/apply_review.py
python3 tools/merge_sources.py
python3 tools/build_sources_doc.py
```

Downloads land in `data/raw/`, which git ignores.

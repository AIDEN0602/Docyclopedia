# Source registry

One row per document, dataset or database about keeping a dog at any age: puppy, adult, senior. Any country, any language. A row exists only if someone opened the page and read it.

Files: `parts/<key>.jsonl` hold the rows as collected. `registry.jsonl` is the merged file, built by `tools/merge_sources.py`. Do not edit `registry.jsonl` by hand.

## Row format

One JSON object per line, UTF-8, no trailing commas.

| Field | Type | Rule |
|---|---|---|
| `id` | string | lowercase slug, unique in the file, starts with the country code: `kr-mafra-animal-protection-act` |
| `country` | string | ISO 3166-1 alpha-2 of the publisher (`KR`, `JP`, `DE`), or `INT` for an international body |
| `languages` | list | ISO 639-1 codes of the languages the document exists in |
| `org` | string | publisher name in its own language |
| `org_en` | string | publisher name in English |
| `org_type` | enum | see below |
| `title` | string | title in the original language |
| `title_en` | string | English title or your translation |
| `url` | string | the deepest stable URL: the PDF or the page that holds the content, never a homepage when a deeper page exists |
| `format` | enum | `html`, `pdf`, `dataset`, `api`, `database`, `video`, `book` |
| `year` | int or null | year published or last revised, as printed on the document |
| `topics` | list | 1 to 6 codes from the topic list below |
| `life_stage` | list | any of `puppy`, `adult`, `senior`, `breeding`, `all` |
| `contains` | string | English, 1 to 3 sentences. What is in it that a dog owner question could be answered from: name the tables, numbers, schedules or rules. No praise. |
| `tier` | enum | see below |
| `access` | enum | `free`, `free_registration`, `paid`, `members_only` |
| `license` | string | the reuse terms exactly as the page states them, or `not stated` |
| `fetched_ok` | bool | true only if you opened this URL in this session and read the content |
| `fetch_note` | string | empty when fine. Otherwise what blocked it and what you tried: `403 on WebFetch and on curl, 2026-12-14` |
| `checked` | string | `2026-12-14` |

`org_type`: `government`, `intergovernmental`, `vet_association`, `specialist_college`, `university`, `research_cohort`, `charity`, `kennel_club`, `breed_health_scheme`, `standards_body`, `poison_center`, `insurer`, `industry`, `trainer_body`, `publisher`, `other`

`tier`:
- `guideline`: clinical or care guideline from a professional body
- `law`: statute, regulation, official code of practice
- `official_guidance`: government or public agency advice to owners
- `peer_reviewed`: journal, cohort study home page, published consensus statement
- `dataset`: downloadable or queryable data
- `expert_org`: owner guidance from a vet school, vet association, major welfare charity or kennel club
- `industry`: trade body or company material, kept only when it holds data nobody else publishes (insurer claims statistics, pet food standards)

## Topic codes

`vaccination`, `parasites`, `nutrition`, `growth`, `obesity`, `behavior_training`, `socialization`, `fear_separation`, `aggression_bites`, `housing_sleep`, `exercise`, `dental`, `skin_coat_grooming`, `orthopedic`, `neutering`, `breeding_neonatal`, `genetics_breed_health`, `infectious_disease`, `zoonoses`, `toxicology`, `emergency_first_aid`, `internal_medicine`, `oncology`, `senior_cognitive`, `pain`, `end_of_life`, `drugs`, `anesthesia_surgery`, `lab_reference_values`, `welfare_law`, `travel_import`, `id_licensing`, `adoption_shelter`, `cost_insurance`, `demographics_longevity`, `cognition_science`, `human_dog_bond`, `working_sport_assistance`, `heat_cold`, `pet_food_regulation`, `complementary`, `wearables_tech`, `professional_standards`

## What gets in

- Guidelines, laws, codes of practice, government owner guidance, vet association and vet school client information, kennel club and breed health scheme data, national statistics, insurer claims reports, cohort study pages, open datasets, poison center lists, drug label databases, national pet food rules, travel and import rules.
- The original-language document comes first. If an official translation exists, list its language in `languages` and keep one row.
- A document that is paid or members-only still gets a row, with `access` set and `fetched_ok` true only for the part you could read.

## What stays out

- Blogs, forums, social posts, product marketing, breeder sites, affiliate pet sites, AI-written pages, news articles about a document in place of the document.
- Anything you did not open. If a search result names a document and the link fails twice, write the row with `fetched_ok: false` and a `fetch_note` that says what you tried. Do not describe contents you did not read: leave `contains` as `not read`.
- Single journal articles. Papers are collected separately from Europe PMC. A journal or a cohort study as a whole can have a row.

## Check before handing in

```sh
python3 tools/validate_sources.py data/sources/parts/<key>.jsonl
```

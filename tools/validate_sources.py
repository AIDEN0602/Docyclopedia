#!/usr/bin/env python3
"""Check source registry rows against data/sources/SCHEMA.md. Standard library only.

Usage: validate_sources.py FILE.jsonl [FILE.jsonl ...]
Exit code 1 if any row fails.
"""
import json
import re
import sys

ORG_TYPES = {
    "government", "intergovernmental", "vet_association", "specialist_college", "university",
    "research_cohort", "charity", "kennel_club", "breed_health_scheme", "standards_body",
    "poison_center", "insurer", "industry", "trainer_body", "publisher", "other",
}
TIERS = {"guideline", "law", "official_guidance", "peer_reviewed", "dataset", "expert_org", "industry"}
FORMATS = {"html", "pdf", "dataset", "api", "database", "video", "book"}
ACCESS = {"free", "free_registration", "paid", "members_only"}
STAGES = {"puppy", "adult", "senior", "breeding", "all"}
TOPICS = {
    "vaccination", "parasites", "nutrition", "growth", "obesity", "behavior_training", "socialization",
    "fear_separation", "aggression_bites", "housing_sleep", "exercise", "dental", "skin_coat_grooming",
    "orthopedic", "neutering", "breeding_neonatal", "genetics_breed_health", "infectious_disease",
    "zoonoses", "toxicology", "emergency_first_aid", "internal_medicine", "oncology", "senior_cognitive",
    "pain", "end_of_life", "drugs", "anesthesia_surgery", "lab_reference_values", "welfare_law",
    "travel_import", "id_licensing", "adoption_shelter", "cost_insurance", "demographics_longevity",
    "cognition_science", "human_dog_bond", "working_sport_assistance", "heat_cold",
    "pet_food_regulation", "complementary", "wearables_tech", "professional_standards",
}
STRINGS = ["id", "country", "org", "org_en", "org_type", "title", "title_en", "url", "format",
           "contains", "tier", "access", "license", "fetch_note", "checked"]
REQUIRED = STRINGS + ["languages", "year", "topics", "life_stage", "fetched_ok"]


def check_row(row):
    errors = []
    for key in REQUIRED:
        if key not in row:
            errors.append(f"missing {key}")
    if errors:
        return errors
    for key in STRINGS:
        if not isinstance(row[key], str):
            errors.append(f"{key} must be a string")
    if errors:
        return errors
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", row["id"]):
        errors.append("id is not a lowercase slug")
    if not re.fullmatch(r"[A-Z]{2}|INT", row["country"]):
        errors.append("country is not ISO alpha-2 or INT")
    elif not row["id"].startswith(row["country"].lower() + "-"):
        errors.append("id does not start with the country code")
    if not (isinstance(row["languages"], list) and row["languages"]
            and all(isinstance(x, str) and re.fullmatch(r"[a-z]{2}", x) for x in row["languages"])):
        errors.append("languages must be a list of ISO 639-1 codes")
    if not re.match(r"https?://[^\s]+\.[^\s]+", row["url"]):
        errors.append("url is not http(s)")
    for key, allowed in (("org_type", ORG_TYPES), ("tier", TIERS), ("format", FORMATS), ("access", ACCESS)):
        if row[key] not in allowed:
            errors.append(f"{key} '{row[key]}' is not in the list")
    if row["year"] is not None and not (isinstance(row["year"], int) and 1800 <= row["year"] <= 2027):
        errors.append("year must be an int or null")
    if not (isinstance(row["topics"], list) and 1 <= len(row["topics"]) <= 6):
        errors.append("topics needs 1 to 6 codes")
    else:
        bad = [t for t in row["topics"] if t not in TOPICS]
        if bad:
            errors.append(f"unknown topics {bad}")
    if not (isinstance(row["life_stage"], list) and row["life_stage"] and set(row["life_stage"]) <= STAGES):
        errors.append("life_stage has an unknown value or is empty")
    if not isinstance(row["fetched_ok"], bool):
        errors.append("fetched_ok must be true or false")
    elif not row["fetched_ok"] and not row["fetch_note"].strip():
        errors.append("fetched_ok is false with no fetch_note")
    for key in ("org", "org_en", "title", "title_en", "contains", "license"):
        if not row[key].strip():
            errors.append(f"{key} is empty")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["checked"]):
        errors.append("checked is not a date")
    return errors


def check_file(path):
    failures = 0
    seen_ids, seen_urls, rows = set(), set(), 0
    with open(path, encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            rows += 1
            try:
                row = json.loads(line)
            except json.JSONDecodeError as error:
                print(f"{path}:{number}: not JSON: {error}")
                failures += 1
                continue
            errors = check_row(row) if isinstance(row, dict) else ["row is not an object"]
            if isinstance(row, dict) and isinstance(row.get("id"), str):
                if row["id"] in seen_ids:
                    errors.append("duplicate id")
                seen_ids.add(row["id"])
            if isinstance(row, dict) and isinstance(row.get("url"), str):
                if row["url"] in seen_urls:
                    errors.append("duplicate url")
                seen_urls.add(row["url"])
            for error in errors:
                print(f"{path}:{number}: {error}")
            failures += bool(errors)
    print(f"{path}: {rows} rows, {failures} failing")
    return failures


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    return 1 if sum(check_file(path) for path in sys.argv[1:]) else 0


if __name__ == "__main__":
    sys.exit(main())

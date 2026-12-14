#!/usr/bin/env python3
"""Europe PMC client for the dog literature harvest. Standard library only.

Europe PMC mirrors all of PubMed and adds open-access flags and licenses.
No key is needed. One request at a time, with a pause and backoff on errors.
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
PAUSE = 1.0  # seconds between requests

# A record is about dogs if MeSH or the title says so.
DOG = '(KW:"Dogs" OR TITLE:(dog OR dogs OR canine OR canines OR puppy OR puppies))'

# ...and about dogs as animals people keep, which drops the decades of
# physiology experiments that used dogs as a stand-in for humans.
KEPT = (
    '(KW:"Dog Diseases" OR KW:"Veterinary Medicine" OR KW:"veterinary" OR KW:"Pets"'
    ' OR KW:"Behavior, Animal" OR KW:"Human-Animal Bond" OR KW:"Animal Welfare" OR KW:"Animal Feed"'
    ' OR KW:"Animal Nutritional Physiological Phenomena" OR KW:"Ownership" OR KW:"Animal Husbandry"'
    ' OR KW:"Breeding" OR KW:"Pedigree" OR KW:"Animals, Domestic" OR KW:"Bites and Stings"'
    ' OR KW:"Rabies" OR KW:"Zoonoses"'
    ' OR KW:"Housing, Animal" OR KW:"Euthanasia, Animal" OR KW:"Vocalization, Animal"'
    ' OR KW:"Animal Communication" OR KW:"Animal Assisted Therapy" OR KW:"Working Dogs"'
    ' OR KW:"Service Animals" OR KW:"Hospitals, Animal" OR KW:"Veterinarians"'
    ' OR KW:"Animal Identification Systems" OR KW:"Longevity" OR KW:"Aging"'
    ' OR KW:"Anxiety, Separation" OR KW:"Aggression" OR KW:"Walking" OR KW:"Pet Food"'
    ' OR TITLE_ABS:("companion dog" OR "companion dogs" OR "pet dog" OR "pet dogs" OR "dog owner"'
    ' OR "dog owners" OR "client-owned" OR "owned dogs" OR "shelter dogs" OR "working dogs"'
    ' OR "dog breed" OR "dog breeds" OR "domestic dog" OR "domestic dogs" OR "Canis familiaris"'
    ' OR "Canis lupus familiaris"))'
)
QUERY = f"{DOG} AND {KEPT}"


def get(params, tries=6):
    url = BASE + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "dog-literature-harvest/0.1"})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                data = json.loads(response.read())
            time.sleep(PAUSE)
            return data
        except (urllib.error.URLError, OSError, json.JSONDecodeError) as error:
            if attempt == tries - 1:
                raise
            wait = 15 * (attempt + 1)
            print(f"  retry in {wait}s: {error}", flush=True)
            time.sleep(wait)


def count(query):
    return get({"query": query, "format": "json", "pageSize": 1, "resultType": "idlist"})["hitCount"]


def pages(query, page_size=1000, cursor="*"):
    """Yield (records, hit_count, next_cursor) one page at a time."""
    while True:
        data = get({"query": query, "format": "json", "pageSize": page_size,
                    "resultType": "core", "cursorMark": cursor})
        records = data.get("resultList", {}).get("result", [])
        if not records:
            return
        next_cursor = data.get("nextCursorMark")
        yield records, data["hitCount"], next_cursor
        if not next_cursor or next_cursor == cursor:
            return
        cursor = next_cursor


if __name__ == "__main__":
    for label, query in [
        ("dog, any", DOG),
        ("dog as a kept animal", QUERY),
        ("  1990 or later", f"{QUERY} AND PUB_YEAR:[1990 TO 2027]"),
        ("  not in English", f"{QUERY} NOT LANG:eng"),
        ("  open access", f"{QUERY} AND OPEN_ACCESS:y"),
        ("  with abstract", f"{QUERY} AND HAS_ABSTRACT:y"),
    ]:
        print(f"{label}: {count(query):,}", flush=True)

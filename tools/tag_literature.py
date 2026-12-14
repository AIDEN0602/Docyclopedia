#!/usr/bin/env python3
"""Sort the harvested dog papers by scope, topic, life stage and study type. Rules only, no model.

Reads   data/raw/epmc/*/page_*.jsonl.gz   (with abstracts, not for redistribution)
Writes  data/literature/index.jsonl.gz    (one line a paper, no abstract)
        data/literature/summary.json      (counts)

Tags come from the title, MeSH terms and author keywords. The abstract is used only
for life stage and for telling a pet-dog study from a laboratory one.
A paper can carry several topics. A paper with no topic is still kept.
"""
import collections
import gzip
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"

KEPT_MESH = {
    "Dog Diseases", "Veterinary Medicine", "Pets", "Human-Animal Bond", "Animal Welfare", "Ownership",
    "Animals, Domestic", "Working Dogs", "Service Animals", "Hospitals, Animal", "Veterinarians",
    "Euthanasia, Animal", "Animal Assisted Therapy", "Animal Husbandry", "Breeding", "Pedigree",
    "Housing, Animal", "Bites and Stings", "Rabies", "Pet Food", "Animal Identification Systems",
    "Education, Veterinary", "Veterinary Drugs", "Surgery, Veterinary", "Animal Technicians",
    "Pathology, Veterinary", "Anesthesia, Veterinary",
}
LAB_MESH = {"Disease Models, Animal", "Models, Animal", "Animals, Laboratory", "Animal Experimentation",
            "Animal Testing Alternatives", "Drug Evaluation, Preclinical"}
KEPT_JOURNAL = re.compile(
    r"veterin|\bvet\b|tierarzt|tierärzt|kleintier|small animal|canine|\banimals?\b|anthrozo|"
    r"theriogenology|zoonos|parasit|comparative (medicine|pathology|oncology)", re.I)
KEPT_TEXT = re.compile(
    r"client[- ]owned|privately[- ]owned|\bpet dogs?\b|companion dogs?|companion animals?|\bdog owners?\b|"
    r"owned dogs|shelter dogs?|working dogs?|dog breeds?|domestic dogs?|canis (lupus )?familiaris|"
    r"veterinary (hospital|clinic|practice|teaching)|referred to|presented (to|with|for)|"
    r"stray dogs?|free[- ]roaming dogs?|household dogs?|family dogs?", re.I)
TITLE_EXTRA = re.compile(
    r"\bdogs? (and|or) cats?\b|\bcats? (and|or) dogs?\b|pet food|dog bites?|\bpuppy\b|\bpuppies\b|"
    r"veterinar|\brabies\b|welfare|stray|kennel|\bdog breeds?\b|\bpets?\b", re.I)
LAB_TEXT = re.compile(
    r"\b(beagle|mongrel|purpose[- ]bred|laboratory) dogs? (were|was) (used|anesthetized|anaesthetized|"
    r"randomly|divided|instrumented)|canine model|dog model|\bin dogs and (rats|monkeys|pigs|minipigs)|"
    r"anesthetized (open[- ]chest )?dogs|anaesthetized dogs|preclinical|toxicokinetic", re.I)

# topic -> pattern, matched on title + MeSH + keywords, lowercased
TOPICS = {
    "vaccination": r"vaccin|immuniz|immunis",
    "parasites": r"parasit|helminth|heartworm|dirofilari|\bfleas?\b|\bticks?\b|toxocar|giardi|leishman|"
                 r"echinococc|babesi|ehrlichi|anaplasm|\bmites?\b|mange|demode|sarcopt|anthelmint|"
                 r"hookworm|ancylostom|trichuris|angiostrongyl|neospor|hepatozoon|tapeworm|nematod",
    "nutrition": r"nutri|\bdiets?\b|dietary|feeding|pet food|kibble|raw meat|vitamin|\bfeed\b|"
                 r"energy (requirement|intake)|caloric|protein (intake|requirement)|fatty acid|fiber|fibre",
    "growth": r"growth (curve|rate|chart|standard|pattern)|growing (dogs|puppies)|growth plate|"
              r"skeletal (development|maturity)|weaning|body weight gain",
    "obesity": r"obes|overweight|body condition|weight (loss|management|reduction)|adipos",
    "behavior_training": r"behavio|training|trainer|obedience|reinforcement|punish|aversive|clicker|"
                         r"temperament|personality|trainab",
    "socialization": r"socializ|socialis|puppy (class|part|school)|early[- ]life (experience|environment)|"
                     r"sensitive period",
    "fear_separation": r"separation|anxiet|\bfear|phobi|noise (sensitiv|avers|react)|firework|thunderstorm",
    "aggression_bites": r"aggress|dog[- ]bites?\b|bite (injur|wound)|bites and stings|dangerous dog|"
                        r"breed[- ]specific legislation|dog attack",
    "housing_sleep": r"housing|kennel|\bcrate|\bsleep|confinement|enrichment|indoor|outdoor|tether",
    "exercise": r"exercise|physical activity|\bwalking\b|dog walk|activity (monitor|level)|agility|"
                r"fitness|treadmill|locomot",
    "dental": r"dental|periodont|\btooth\b|\bteeth\b|oral health|gingiv|plaque|calculus|malocclus|"
              r"stomatitis|endodont",
    "skin_coat_grooming": r"dermat|\bskin\b|atopic|prurit|otitis|\bcoat\b|alopeci|pyoderma|groom|"
                          r"malassezia|\bhair\b|cutaneous",
    "orthopedic": r"orthop|osteoarthr|dysplasia|cruciate|patella|fracture|lameness|\bjoints?\b|"
                  r"intervertebral|\bdisc\b|spinal|stifle|\bgait\b|arthroplast|osteotom|tibial|femor|"
                  r"radius|ulna|humer",
    "neutering": r"neuter|spay|gonadectom|castrat|ovariohysterectom|ovariectom|steriliz|sterilis|"
                 r"deslorelin|contracepti",
    "breeding_neonatal": r"pregnan|whelp|parturi|dystoci|neonat|lactat|semen|sperm|inseminat|estrus|"
                         r"oestrus|estrous|pyometra|litter|\bbitch|caesarean|cesarean|newborn|colostrum",
    "genetics_breed_health": r"genetic|genom|inherit|heredit|mutation|predispos|inbreeding|pedigree|"
                             r"brachycephal|\bvariant|\bgene\b|polymorphism|breed[- ]related|conformation",
    "infectious_disease": r"virus|viral|bacteri|infection|infectious|parvo|distemper|leptospir|"
                          r"bordetella|influenza|antimicrobial|antibiotic|resistan|sepsis|fung|"
                          r"brucell|coronavirus|adenovirus|herpesvirus|mycoplasm|staphylococc|"
                          r"escherichia|salmonell|campylobact",
    "zoonoses": r"zoono|rabies|public health|one health|human (exposure|infection|cases)",
    "toxicology": r"toxic|poison|intoxicat|xylitol|chocolate|theobromin|rodenticid|\bgrapes?\b|"
                  r"raisin|ingestion|envenom|snake|mushroom|cyanobacter|ethylene glycol|overdose",
    "emergency_first_aid": r"emergenc|critical care|trauma|\bshock\b|resuscitat|gastric dilat|"
                           r"heat ?stroke|triage|hemorrhag|haemorrhag|transfusion|foreign body|intensive care",
    "internal_medicine": r"cardi|\bheart|mitral|renal|kidney|hepat|\bliver|diabet|endocrin|cushing|"
                         r"adrenocort|thyroid|addison|pancrea|gastro|enteropath|diarrh|vomit|urinar|"
                         r"urolith|respirat|pulmon|epilep|seizure|neurolog|immune[- ]mediated|anemia|"
                         r"anaemia|ophthalm|ocular|\beye|glaucoma|cataract|trache|laryn|hypertens",
    "oncology": r"tumou?r|cancer|neoplas|lymphoma|carcinoma|sarcoma|mast cell|chemotherap|oncolog|"
                r"melanoma|metasta|leukemia|leukaemia",
    "senior_cognitive": r"cognitive dysfunction|geriatr|senior|\baged dogs|\baging\b|\bageing\b|"
                        r"old(er)? dogs|elderly|dementia|frailty|senescen",
    "pain": r"\bpain|analges|nsaid|anti-inflammatory|opioid|gabapentin|nocicept",
    "end_of_life": r"euthanas|end[- ]of[- ]life|palliat|hospice|grief|bereave|pet loss|quality of life",
    "drugs": r"pharmacokinet|pharmacodynam|\bdos(e|es|age|ing)\b|adverse (drug|event|effect)|"
             r"drug (therapy|interaction)|efficacy (and|of)|safety (and|of)|bioavailab",
    "anesthesia_surgery": r"anesth|anaesth|sedat|surg|postoperat|perioperat|laparoscop|sutur",
    "lab_reference_values": r"reference (interval|range|value|limit)|hematolog|haematolog|"
                            r"clinical patholog|biochemical (profile|parameter|analyte)|blood (count|chemistry)|"
                            r"urinalysis|normal values",
    "welfare_law": r"welfare|legislat|\blaws?\b|regulat|ethic|cruelty|abuse|neglect|puppy (farm|mill)|"
                   r"illegal|policy|jurisprud",
    "travel_import": r"import|travel|transport|translocat|relocat|border|quarantine",
    "id_licensing": r"microchip|registr|licens|identification system",
    "adoption_shelter": r"shelter|adopt|rehom|relinquish|stray|free[- ]roaming|\brescue|abandon|"
                        r"population (management|control)|dog population",
    "cost_insurance": r"insuran|\bcosts?\b|expenditure|economic|willingness to pay|financ",
    "demographics_longevity": r"longevity|lifespan|life[- ]span|life expectancy|mortality|life table|"
                              r"demograph|cause of death|survival analysis|epidemiolog",
    "cognition_science": r"cognit|problem[- ]solving|memory|social learning|\bgaze|pointing|attention|"
                         r"olfact|\bscent|communicat|vocali|\bbark|emotion|perception",
    "human_dog_bond": r"human[- ]animal bond|attachment|ownership|dog owners?|pet owners?|pet[- ]keeping|"
                      r"human[- ]dog|dog[- ]human|child|loneliness|animal[- ]assisted|\bpets\b",
    "working_sport_assistance": r"working dog|service (dog|animal)|guide dog|assistance dog|"
                                r"detection dog|police dog|military|sled|racing|greyhound racing|"
                                r"hunting dog|search and rescue|herding|\bsport",
    "heat_cold": r"heat ?stroke|hypertherm|heat stress|hypotherm|thermoregulat|cold exposure|"
                 r"hot (weather|car)|ambient temperature",
    "pet_food_regulation": r"pet food|recall|contamin|mycotoxin|aflatoxin|raw (meat|food|diet)|"
                           r"labell?ing|commercial diets?",
    "complementary": r"acupunct|herbal|homeopath|cannabidiol|\bcbd\b|nutraceutic|supplement|probiotic|"
                     r"physiotherap|rehabilitat|hydrotherap|laser therap|glucosamin|chondroitin|omega-3",
    "wearables_tech": r"wearable|sensor|accelerom|machine learning|deep learning|artificial intelligence|"
                      r"neural network|computer vision|telemedicine|telehealth|smartphone",
    "professional_standards": r"veterinary (education|student|curricul|profession|nurs|practice management)|"
                              r"education, veterinary|veterinarians|client communication",
}
TOPICS = {name: re.compile(pattern) for name, pattern in TOPICS.items()}

STAGES = {
    "puppy": re.compile(r"\bpupp(y|ies)\b|\bpups?\b|juvenile dog|young dogs|growing dogs|"
                        r"animals, newborn|neonat|weaning|pediatric|paediatric"),
    "senior": re.compile(r"geriatr|senior dogs?|\baged dogs|old(er)? dogs|elderly dogs|aging dogs|"
                         r"ageing dogs|cognitive dysfunction|\baging\b|\bageing\b|longevity"),
    "breeding": re.compile(r"pregnan|whelp|parturi|dystoci|lactat|semen|inseminat|estrus|oestrus|"
                           r"\bbitch(es)?\b|stud dog|\blitters?\b"),
}

OPEN_LICENSES = {"cc by", "cc0", "cc by-sa"}


def study_type(types, mesh):
    joined = " | ".join(types).lower()
    if "guideline" in joined or "consensus" in joined:
        return "guideline"
    if "meta-analysis" in joined or "systematic review" in joined:
        return "systematic_review"
    if "randomized controlled trial" in joined:
        return "randomized_trial"
    if "clinical trial" in joined or "controlled clinical trial" in joined:
        return "clinical_trial"
    if "review" in joined:
        return "review"
    if "case reports" in joined:
        return "case_report"
    if mesh & {"Cohort Studies", "Longitudinal Studies", "Prospective Studies", "Follow-Up Studies"}:
        return "cohort"
    if mesh & {"Retrospective Studies", "Case-Control Studies"}:
        return "retrospective"
    if mesh & {"Cross-Sectional Studies", "Surveys and Questionnaires", "Prevalence"}:
        return "survey_or_cross_sectional"
    if any(word in joined for word in ("letter", "comment", "editorial", "news", "erratum", "retract")):
        return "letter_or_notice"
    if "preprint" in joined:
        return "preprint"
    return "other_study"


def scope(record, mesh, text, abstract):
    """kept = about dogs people keep. lab = dog used as a model. unsorted = no signal either way."""
    vet_patient = bool(record.get("mesh_vet")) or "Dog Diseases" in mesh
    strong = vet_patient or bool(mesh & KEPT_MESH) or bool(KEPT_JOURNAL.search(record.get("journal") or ""))
    weak = bool(KEPT_TEXT.search(text)) or bool(KEPT_TEXT.search(abstract))
    lab_mesh = bool(mesh & LAB_MESH)
    lab_text = bool(LAB_TEXT.search(text)) or bool(LAB_TEXT.search(abstract))
    if strong:
        return "lab" if lab_mesh and not vet_patient else "kept"
    if lab_mesh or lab_text:
        return "lab"
    if weak:
        return "kept"
    # last chance: a plain pet or veterinary word in the title of a paper that is not a patent
    title_hit = record.get("source") != "PAT" and TITLE_EXTRA.search(record.get("title") or "")
    return "kept" if title_hit else "unsorted"


def tag(record):
    mesh = {m for m in record.get("mesh") or [] if m}
    title = record.get("title") or ""
    abstract = record.get("abstract") or ""
    text = " ; ".join([title, *sorted(mesh), *(k for k in record.get("keywords") or [] if k)]).lower()
    stage_text = text + " ; " + abstract.lower()
    license_ = (record.get("license") or "").lower() or None
    return {
        "id": record["id"], "source": record.get("source"), "pmid": record.get("pmid"),
        "pmcid": record.get("pmcid"), "doi": record.get("doi"), "title": title,
        "journal": record.get("journal"), "year": int(record["year"]) if record.get("year") else None,
        "language": record.get("language"),
        "scope": scope(record, mesh, text, abstract),
        "study_type": study_type(record.get("pub_types") or [], mesh),
        "topics": [name for name, pattern in TOPICS.items() if pattern.search(text)],
        "life_stage": [name for name, pattern in STAGES.items() if pattern.search(stage_text)],
        "has_abstract": bool(abstract), "open_access": bool(record.get("open_access")),
        "license": license_, "full_text_reusable": license_ in OPEN_LICENSES,
        "cited_by": record.get("cited_by") or 0,
        "via": "Europe PMC", "record_url": f"https://europepmc.org/article/{record.get('source')}/{record['id']}",
        "retrieved": "2026-12-14",
    }


def main():
    pages = sorted((ROOT / "raw" / "epmc").glob("*/page_*.jsonl.gz"))
    if not pages:
        print("no harvested pages under data/raw/epmc")
        return 1
    seen = set()
    counts = {key: collections.Counter() for key in
              ("scope", "study_type", "topic", "life_stage", "language", "decade", "license")}
    kept_total = reusable = with_abstract = total = 0
    out_path = ROOT / "literature" / "index.jsonl.gz"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(out_path, "wt", encoding="utf-8") as out:
        for page in pages:
            with gzip.open(page, "rt", encoding="utf-8") as handle:
                for line in handle:
                    record = json.loads(line)
                    key = (record.get("source"), record.get("id"))
                    if key in seen:
                        continue
                    seen.add(key)
                    row = tag(record)
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
                    total += 1
                    counts["scope"][row["scope"]] += 1
                    if row["scope"] != "kept":
                        continue
                    kept_total += 1
                    reusable += row["full_text_reusable"]
                    with_abstract += row["has_abstract"]
                    counts["study_type"][row["study_type"]] += 1
                    counts["language"][row["language"] or "unknown"] += 1
                    counts["license"][row["license"] or "none"] += 1
                    if row["year"]:
                        counts["decade"][f"{row['year'] // 10 * 10}s"] += 1
                    for topic in row["topics"] or ["(no topic matched)"]:
                        counts["topic"][topic] += 1
                    for stage in row["life_stage"] or ["(not stated)"]:
                        counts["life_stage"][stage] += 1
    summary = {
        "papers_total": total, "papers_kept_scope": kept_total, "kept_with_abstract": with_abstract,
        "kept_full_text_reusable": reusable,
        "note": "Every count below scope is over papers with scope = kept.",
        **{key: dict(counter.most_common()) for key, counter in counts.items()},
    }
    (ROOT / "literature" / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps({k: summary[k] for k in ("papers_total", "papers_kept_scope", "kept_with_abstract",
                                               "kept_full_text_reusable", "scope")}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

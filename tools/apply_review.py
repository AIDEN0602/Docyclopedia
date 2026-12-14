#!/usr/bin/env python3
"""Apply the checker verdicts in data/sources/review/*.jsonl to the part files. Standard library only.

Usage: apply_review.py
  ok            row gets "review": "ok"
  fix           the corrected fields replace the old ones, row gets "review": "fixed"
  unsupported   row stays, `contains` becomes "not read" (the old text moves to `contains_unverified`),
                fetched_ok false, "review": "unsupported"
  out_of_scope  row is moved to data/sources/dropped.jsonl with the checker's note

Every change is appended to data/sources/review/changes.log with the old and new value.
Running it twice changes nothing the second time.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import validate_sources

SOURCES = pathlib.Path(__file__).resolve().parent.parent / "data" / "sources"
ALLOWED = {"languages", "org", "org_en", "org_type", "title", "title_en", "format", "year", "topics",
           "life_stage", "contains", "tier", "access", "license", "fetched_ok", "fetch_note"}


def combine(items):
    """One verdict for a row that one or more checkers read.

    Any checker's fix is applied (a later file wins on the same field). A row is dropped only when
    every checker called it out of scope. Otherwise ok beats unsupported.
    """
    if len(items) == 1:
        return items[0]
    kinds = [item["verdict"] for item in items]
    note = " | ".join(f"{item['verdict']}: {item.get('note', '')}" for item in items)
    if "fix" in kinds:
        fix = {}
        for item in items:
            fix.update(item.get("fix") or {})
        return {"id": items[0]["id"], "verdict": "fix", "fix": fix, "note": note}
    for kind in ("out_of_scope",) if set(kinds) == {"out_of_scope"} else ("ok", "unsupported"):
        if kind in kinds:
            return {"id": items[0]["id"], "verdict": kind, "fix": {}, "note": note}
    return {"id": items[0]["id"], "verdict": "unsupported", "fix": {}, "note": note}


def main():
    seen = {}
    for file in sorted((SOURCES / "review").glob("*.jsonl")):
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                seen.setdefault(item["id"], []).append(item)
    verdicts = {doc_id: combine(items) for doc_id, items in seen.items()}
    # A row read again from an Internet Archive copy: only that second reading counts.
    snapshots = {}
    archive_log = SOURCES / "archive_check.jsonl"
    if archive_log.exists():
        for line in archive_log.read_text(encoding="utf-8").splitlines():
            if line.strip():
                snapshots[json.loads(line)["id"]] = json.loads(line).get("snapshot_url", "")
    routes = {}
    route_log = SOURCES / "alt_check.jsonl"
    if route_log.exists():
        for line in route_log.read_text(encoding="utf-8").splitlines():
            if line.strip() and json.loads(line).get("text_chars"):
                routes[json.loads(line)["id"]] = json.loads(line)["route"]
    second = {}
    for file in sorted((SOURCES / "review").glob("archive_*.jsonl")):
        for line in file.read_text(encoding="utf-8").splitlines():
            if line.strip():
                second.setdefault(json.loads(line)["id"], []).append(json.loads(line))
    lead = SOURCES / "review" / "lead_scope.jsonl"
    kept = {}
    if lead.exists():
        for line in lead.read_text(encoding="utf-8").splitlines():
            if line.strip():
                kept.setdefault(json.loads(line)["id"], []).append(json.loads(line))
    for doc_id, items in second.items():
        verdicts[doc_id] = combine(items + kept.get(doc_id, []))
    counts = {"ok": 0, "fixed": 0, "unsupported": 0, "dropped": 0, "already": 0, "fix_rejected": 0}
    log = (SOURCES / "review" / "changes.log").open("a", encoding="utf-8")
    dropped = (SOURCES / "dropped.jsonl").open("a", encoding="utf-8")
    for part in sorted((SOURCES / "parts").glob("*.jsonl")):
        kept = []
        for line in part.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            item = verdicts.get(row["id"])
            if row["id"] in second and row.get("review"):
                row["contains"] = row.pop("contains_unverified", row["contains"])
                row.pop("review")
                log.write(f"{row['id']}\tREOPENED\tread again from {snapshots.get(row['id'], 'archive copy')}\n")
            if row["id"] in second and not row.get("review") and (routes.get(row["id"]) or snapshots.get(row["id"])):
                stamp = (f"Checked 2026-12-14 against the publisher's data route {routes[row['id']]}."
                         if row["id"] in routes else
                         f"Checked 2026-12-14 against the Internet Archive copy {snapshots[row['id']]}.")
                if stamp not in (row.get("fetch_note") or ""):
                    row["fetch_note"] = ((row.get("fetch_note") or "") + " " + stamp).strip()
            if not item or row.get("review"):
                counts["already"] += bool(item)
                kept.append(row)
                continue
            verdict = item["verdict"]
            if verdict == "out_of_scope":
                row["dropped_because"] = item.get("note", "")
                dropped.write(json.dumps(row, ensure_ascii=False) + "\n")
                log.write(f"{row['id']}\tDROPPED\t{item.get('note', '')}\n")
                counts["dropped"] += 1
                continue
            if verdict == "fix":
                trial = dict(row)
                trial.update({k: v for k, v in (item.get("fix") or {}).items() if k in ALLOWED})
                if validate_sources.check_row(trial):
                    log.write(f"{row['id']}\tFIX REJECTED\t{validate_sources.check_row(trial)}\n")
                    counts["fix_rejected"] += 1
                    row["review"] = "fix_rejected"
                else:
                    for key, value in (item.get("fix") or {}).items():
                        if key in ALLOWED and row.get(key) != value:
                            log.write(f"{row['id']}\t{key}\t{json.dumps(row.get(key), ensure_ascii=False)}"
                                      f"\t->\t{json.dumps(value, ensure_ascii=False)}\n")
                    row = trial
                    row["review"] = "fixed"
                    counts["fixed"] += 1
            elif verdict == "unsupported":
                log.write(f"{row['id']}\tcontains\t{json.dumps(row['contains'], ensure_ascii=False)}\t->\t\"not read\"\n")
                if row["contains"] != "not read":
                    row["contains_unverified"] = row["contains"]
                row.update(contains="not read", fetched_ok=False, review="unsupported",
                           fetch_note=(row["fetch_note"] + " " if row["fetch_note"] else "")
                           + "Checker 2026-12-14: saved page did not support the description. " + item.get("note", ""))
                counts["unsupported"] += 1
            else:
                row["review"] = "ok"
                counts["ok"] += 1
            row["review_note"] = item.get("note", "")
            kept.append(row)
        part.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in kept), encoding="utf-8")
    print(counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Check each row's `contains` text against the saved page: are the figures it quotes on the page?

Usage: check_contains.py
Reads   data/sources/parts/*.jsonl, data/sources/link_check.jsonl, data/raw/docs/<id>.txt
Writes  data/sources/content_check.jsonl   one line a row with a verdict:

  figures_found     every figure quoted in `contains` is in the saved text
  figures_partial   some are missing (listed)
  figures_missing   none of them are in the saved text
  no_figures        `contains` quotes no figure, so there is nothing a script can match
  thin_page         the saved page has under 400 characters of text (script-built page, cookie wall)
  no_saved_page     the link test did not get the page

A script cannot tell whether a description is fair. It can tell that a number is absent.
Rows that are not figures_found go to a reader.
"""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "data"
FIGURE = re.compile(r"\d[\d,.]*\d|\d")


def figures(text):
    found = []
    for raw in FIGURE.findall(text):
        digits = raw.replace(",", "").rstrip(".")
        if len(digits.replace(".", "")) >= 2 and digits not in found:  # one-digit figures match anything
            found.append(digits)
    return found


def main():
    links = {}
    for line in (ROOT / "sources" / "link_check.jsonl").read_text().splitlines():
        item = json.loads(line)
        links[item["url"]] = item
    verdicts = collections.Counter()
    with (ROOT / "sources" / "content_check.jsonl").open("w") as out:
        for part in sorted((ROOT / "sources" / "parts").glob("*.jsonl")):
            for line in part.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                row = json.loads(line)
                link = links.get(row["url"], {})
                result = {"id": row["id"], "part": part.stem, "status": link.get("status")}
                text_file = ROOT / "raw" / "docs" / f"{row['id']}.txt"
                wanted = figures(row["contains"])
                if link.get("status") != 200 or not text_file.exists():
                    result["verdict"] = "no_saved_page"
                else:
                    page = text_file.read_text(errors="replace")
                    squeezed = re.sub(r"(?<=\d)[,\s .](?=\d{3}\b)", "", page)  # 30,563 / 30 563 / 30.563
                    result["text_chars"] = len(page)
                    if len(page) < 400:
                        result["verdict"] = "thin_page"
                    elif not wanted:
                        result["verdict"] = "no_figures"
                    else:
                        missing = [f for f in wanted if f not in page and f not in squeezed]
                        result["figures"] = len(wanted)
                        result["missing"] = missing
                        result["verdict"] = ("figures_found" if not missing else
                                             "figures_missing" if len(missing) == len(wanted) else "figures_partial")
                verdicts[(part.stem, result["verdict"])] += 1
                out.write(json.dumps(result, ensure_ascii=False) + "\n")
    parts = sorted({p for p, _ in verdicts})
    names = ["figures_found", "figures_partial", "figures_missing", "no_figures", "thin_page", "no_saved_page"]
    print(f"{'part':26s}" + "".join(f"{n:>17s}" for n in names))
    for part in parts:
        print(f"{part:26s}" + "".join(f"{verdicts[(part, n)]:17d}" for n in names))
    print(f"{'all':26s}" + "".join(f"{sum(verdicts[(p, n)] for p in parts):17d}" for n in names))
    return 0


if __name__ == "__main__":
    sys.exit(main())

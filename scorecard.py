"""Turn a weekly AI search audit (CSV) into a one-page scorecard (Markdown).

Usage:
  python3 scorecard.py this_week.csv --previous last_week.csv --brand "Your Brand"
"""
import argparse
import csv
from collections import Counter

REQUIRED = ["question", "priority", "mentioned", "cited", "who_gets_cited", "accuracy_notes"]


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit(f"{path} has no rows")
    missing = [c for c in REQUIRED if c not in rows[0]]
    if missing:
        raise SystemExit(f"{path} is missing columns: {', '.join(missing)}")
    return [{k: (v or "").strip() for k, v in r.items() if k} for r in rows]


def is_checked(row):
    return row["mentioned"].lower() in ("yes", "no")


def is_mentioned(row):
    return row["mentioned"].lower() == "yes"


def changes(current, previous):
    """Questions won and lost, using only questions checked in both weeks."""
    before = {r["question"]: is_mentioned(r) for r in previous if is_checked(r)}
    both = [r for r in current if is_checked(r) and r["question"] in before]
    won = [r["question"] for r in both if is_mentioned(r) and not before[r["question"]]]
    lost = [r["question"] for r in both if not is_mentioned(r) and before[r["question"]]]
    return won, lost


def bullets(items, empty):
    return [f"- {i}" for i in items] or [f"- {empty}"]


def build(rows, brand, previous=None):
    checked = [r for r in rows if is_checked(r)]
    skipped = [r for r in rows if not is_checked(r)]
    own = [r for r in checked if r["cited"].lower() == "own site"]
    gaps = [r for r in checked if r["priority"].upper() == "P1" and not is_mentioned(r)]
    rivals = Counter()
    for r in checked:
        names = {n.strip() for n in r["who_gets_cited"].split(";") if n.strip()}
        rivals.update(n for n in names if n.lower() != brand.lower())

    out = [
        f"# AI search scorecard: {brand}",
        "",
        "| Measure | Result |",
        "|---|---|",
        f"| Questions that mention {brand} | {sum(map(is_mentioned, checked))} of {len(checked)} |",
        f"| Questions that cite its own site | {len(own)} of {len(checked)} |",
        f"| Questions not checked | {len(skipped)} |",
    ]
    if previous:
        won, lost = changes(rows, previous)
        out += ["", "## Since last week", ""]
        out += [f"- Won: {q}" for q in won] + [f"- Lost: {q}" for q in lost]
        if not won and not lost:
            out.append("- No change")
    out += ["", "## Fix first: top-priority questions where the brand is missing", ""]
    out += bullets(
        [f"**{r['question']}** Showing instead: {r['who_gets_cited'] or 'nobody recorded'}" for r in gaps],
        "None",
    )
    out += ["", "## Who shows up most", ""]
    out += bullets([f"{n}: {c} of {len(checked)} questions" for n, c in rivals.most_common(5)], "Nobody recorded")
    out += ["", "## Wrong or outdated descriptions", ""]
    out += bullets([f"{r['question']} {r['accuracy_notes']}" for r in checked if r["accuracy_notes"]], "None found")
    if skipped:
        out += ["", "## Not checked", ""]
        out += bullets([f"{r['question']} {r['accuracy_notes']}".strip() for r in skipped], "")
    out += ["", "_Based on web search results, used as a proxy for AI answer tools._", ""]
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("current")
    p.add_argument("--previous")
    p.add_argument("--brand", required=True)
    p.add_argument("--out", help="write to a file instead of the screen")
    a = p.parse_args()
    text = build(load(a.current), a.brand, load(a.previous) if a.previous else None)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text)


if __name__ == "__main__":
    main()

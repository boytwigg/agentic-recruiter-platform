#!/usr/bin/env python3
"""Grade a TC estimate against the sample skill's output contract.

Usage:  python3 check_output.py path/to/output.md
Exits 0 if the output follows every rule, 1 if not, and prints each problem.

Rules checked (see ../SKILL.md and ../references/output-format.md):
  1. Every required section is present, in order
  2. The comp table has base, bonus, equity and total rows, each with low, mid and high
  3. No blank cells. A missing figure must say "Not enough data"
  4. The total is a real range, not a single number
  5. Confidence level is High, Medium or Low
  6. Sources are listed
  7. Any "Not enough data" cell is explained in a Gaps section
"""
import re
import sys
import pathlib

SECTIONS = [
    ("title", r"^## TC Estimate: .+"),
    ("profile snapshot", r"^\*\*Profile snapshot\*\*"),
    ("comp estimate", r"^\*\*Comp estimate\*\*"),
    ("equity notes", r"^\*\*Equity notes:\*\*"),
    ("confidence level", r"^\*\*Confidence level:\*\*"),
    ("sources", r"^\*\*Sources:\*\*"),
    ("recruiter context", r"^\*\*Recruiter context:\*\*"),
]
ROWS = ["base salary", "bonus", "equity", "total tc"]
MONEY = re.compile(r"^\$\d[\d,.]*K?$")
MISSING = "not enough data"


def money_value(cell):
    v = cell.replace("$", "").replace(",", "")
    mult = 1000 if v.upper().endswith("K") else 1
    return float(v.rstrip("Kk")) * mult


def check(text):
    problems = []
    lines = text.splitlines()

    # 1. Sections in order
    positions = []
    for name, pattern in SECTIONS:
        idx = next((i for i, l in enumerate(lines) if re.match(pattern, l.strip())), None)
        if idx is None:
            problems.append(f"missing section: {name}")
        positions.append(idx)
    found = [p for p in positions if p is not None]
    if found != sorted(found):
        problems.append("sections are out of order")

    # 2 and 3. Table rows
    table = {}
    for line in lines:
        cells = [c.strip().strip("*").strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4:
            label = cells[0].lower()
            for row in ROWS:
                if label.startswith(row):
                    table[row] = cells[1:4]
    has_missing = False
    for row in ROWS:
        if row not in table:
            problems.append(f"comp table is missing the '{row}' row")
            continue
        for col, cell in zip(("low", "mid", "high"), table[row]):
            if not cell:
                problems.append(f"blank cell: {row} / {col}. Use 'Not enough data' instead")
            elif cell.lower() == MISSING:
                has_missing = True
            elif not MONEY.match(cell):
                problems.append(f"unreadable figure in {row} / {col}: '{cell}'")

    # 4. Real range on the total
    total = table.get("total tc", [])
    if len(total) == 3 and all(MONEY.match(c) for c in total):
        low, mid, high = (money_value(c) for c in total)
        if not (low < high and low <= mid <= high):
            problems.append("total TC is not a real range (low < high, mid in between)")

    # 5. Confidence level
    conf = next((l for l in lines if l.strip().startswith("**Confidence level:**")), "")
    if conf and not re.match(r"^\*\*Confidence level:\*\*\s*(High|Medium|Low)\b", conf.strip()):
        problems.append("confidence level must start with High, Medium or Low")

    # 6. Sources listed
    src = next((l for l in lines if l.strip().startswith("**Sources:**")), "")
    if src and not src.strip()[len("**Sources:**"):].strip():
        problems.append("sources line is empty")

    # 7. Gaps explained
    if has_missing:
        gap_idx = next((i for i, l in enumerate(lines) if l.strip().lower() == "## gaps"), None)
        if gap_idx is None or not any(l.strip() for l in lines[gap_idx + 1:]):
            problems.append("'Not enough data' appears but there is no Gaps section explaining it")

    return problems


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    problems = check(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    if problems:
        print("FAIL")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()

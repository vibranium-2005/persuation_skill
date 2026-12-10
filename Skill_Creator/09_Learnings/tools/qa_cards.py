import pathlib, csv, re

LB = pathlib.Path(r"C:\Users\harsh\OneDrive\Desktop\Skill_Creator\09_Learnings")
CARD_DIRS = ["papers", "books", "docs", "repos"]
REQUIRED = [f"## {i}." for i in range(0, 12)]

rows = []
for d in CARD_DIRS:
    for p in sorted((LB / "01_cards" / d).glob("*.md")):
        s = p.read_text(encoding="utf-8", errors="replace")
        size = len(s)
        missing = [h for h in REQUIRED if h not in s]
        insights = len(re.findall(r"\*\*\[I\d+\]\*\*", s))
        locators = len(re.findall(r"\((?:p\.|pp\.|§|page|pages)\s*[\d]", s))
        examples = len(re.findall(r"\*\*Context:\*\*", s))
        has_s12 = "## 12." in s
        if missing or insights < 10:
            status = "review"
        elif not has_s12:
            status = "needs_examples"
        else:
            status = "ok"
        rows.append(
            [
                p.stem,
                d,
                size,
                insights,
                locators,
                examples,
                has_s12,
                "|".join(missing),
                status,
                str(p),
            ]
        )

out = LB / "01_QA_inventory.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "id",
            "type",
            "chars",
            "insights",
            "locators",
            "examples",
            "has_section12",
            "missing_sections",
            "status",
            "path",
        ]
    )
    w.writerows(rows)

print(f"cards: {len(rows)}")
from collections import Counter

print(Counter(r[8] for r in rows))
for r in rows:
    if r[8] == "review":
        print("REVIEW", r[0], "insights", r[3], "missing", r[7])

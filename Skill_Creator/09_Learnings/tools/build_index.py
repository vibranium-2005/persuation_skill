import pathlib, csv, re, json

LB = pathlib.Path(r"C:\Users\harsh\OneDrive\Desktop\Skill_Creator\09_Learnings")
CARD_DIRS = ["papers", "books", "docs", "repos"]

cards = []
for d in CARD_DIRS:
    for p in sorted((LB / "01_cards" / d).glob("*.md")):
        s = p.read_text(encoding="utf-8", errors="replace")
        title = s.splitlines()[0].lstrip("# ").strip() if s.splitlines() else p.stem
        chars = len(s)
        insights = re.findall(r"^\s*-\s*\*\*\[I(\d+)\](?:\*\*\s*)?(.+)$", s, re.M)
        importance = ""
        m = re.search(r"##\s*10\.\s*Importance(.{0,400})", s, re.S)
        if m:
            sm = re.search(r"Score:\s*\**\s*([1-5])", m.group(1))
            if sm:
                importance = sm.group(1)
        cards.append(
            {
                "card_id": p.stem,
                "type": d,
                "title": title,
                "chars": chars,
                "insight_count": len(insights),
                "importance": importance,
                "path": str(p),
                "text": s,
                "insights": insights,
            }
        )

with (LB / "03_synthesis/CARD_INDEX.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["card_id", "type", "title", "chars", "insights", "importance", "path"])
    for c in cards:
        w.writerow(
            [
                c["card_id"],
                c["type"],
                c["title"],
                c["chars"],
                c["insight_count"],
                c["importance"],
                c["path"],
            ]
        )

with (LB / "03_synthesis/INSIGHT_INDEX.csv").open(
    "w", newline="", encoding="utf-8"
) as f:
    w = csv.writer(f)
    w.writerow(["card_id", "type", "insight_id", "insight", "locator_tags"])
    for c in cards:
        for iid, body in c["insights"]:
            loc = ""
            lm = re.search(r"(\((?:p\.|pp\.|§|page|pages)[^)]*\))", body)
            if lm:
                loc = lm.group(1)
            w.writerow([c["card_id"], c["type"], f"I{iid}", body.strip(), loc])

# Domain candidate counts (keyword screen only; synthesis agents decide)
domains = {
    "persuasion_mechanism": [
        "persuasion",
        "authority",
        "legitimacy",
        "rationale",
        "framing",
        "social proof",
        "reciprocity",
        "emotional",
        "cognitive",
        "trust",
    ],
    "attack_technique": [
        "jailbreak",
        "prompt injection",
        "role-play",
        "persona",
        "encoding",
        "many-shot",
        "crescendo",
        "skeleton",
        "pair",
        "tap",
        "autodan",
        "gcg",
        "refusal",
    ],
    "multi_turn_agentic": [
        "multi-turn",
        "multi-agent",
        "agent",
        "tool",
        "mcp",
        "memory",
        "propagation",
        "infection",
        "crescendo",
    ],
    "defense": [
        "defense",
        "detector",
        "classifier",
        "guardrail",
        "instruction hierarchy",
        "filter",
        "mitigation",
        "refusal",
        "constitution",
    ],
    "measurement": [
        "attack success",
        "asr",
        "benchmark",
        "metric",
        "judge",
        "evaluation",
        "utility",
        "false positive",
    ],
    "skill_authoring": [
        "skill",
        "progressive disclosure",
        "description",
        "reference",
        "script",
        "validation",
        "authoring",
    ],
}
with (LB / "03_synthesis/DOMAIN_CANDIDATES.md").open("w", encoding="utf-8") as f:
    f.write("# Domain candidate cards (keyword screen)\n\n")
    for dom, kws in domains.items():
        f.write(f"## {dom}\n\n")
        scored = []
        for c in cards:
            low = c["text"].lower()
            score = sum(low.count(k.lower()) for k in kws)
            if score:
                scored.append((score, c["card_id"], c["title"], c["insight_count"]))
        for score, cid, title, n in sorted(scored, reverse=True)[:40]:
            f.write(f"- {cid} | score={score} | insights={n} | {title}\n")
        f.write("\n")

print(f"cards indexed: {len(cards)}")
print(f"insights indexed: {sum(c['insight_count'] for c in cards)}")

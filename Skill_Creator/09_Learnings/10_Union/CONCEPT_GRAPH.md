# CONCEPT_GRAPH

**A typed graph joining the union technique atlas, mechanism map and defense map, so cross-map questions can be answered without re-reading three documents.**

Version 1 · 2026-12-10 · union agent U5 (concept graph).
Inputs: `TECHNIQUE_ATLAS.json`, `MECHANISM_MAP.md`, `DEFENSE_MAP.md`. Output: `CONCEPT_GRAPH.json` (this note does not duplicate it).

## 1. What is in it

| Node type | Count | ID pattern | Carries |
|---|---|---|---|
| technique | 153 | `ATK-A01` … `ATK-O10` | family, status, evidence grade, source cards |
| mechanism | 29 | `ME-01` … `ME-29` | split human/model confidence, evidence grade, source cards |
| defense | 63 | `CAP-`, `INP-`, `OUT-`, `TRN-`, `DET-`, `OPS-` | family, verdict, evidence grade, source cards |
| metric | 17 | `MET-01` … `MET-17` | definition, grade of the metric's own validation |
| source | 53 | `SRC-P01`, `SRC-B06`, `SRC-D17` … | corpus card title and role |

1,603 edges: 279 `exploits_mechanism`, 9 `prepares_mechanism`, 260 `mitigated_by`, 316 `bounded_by_analogue`, 95 `countered_by`, 95 `measured_by`, 549 `cites_source`.

Every technique, mechanism and defense node has `id`, `type`, `name`, `definition`, `evidence_grade`, `source_ids`; technique nodes add `family` and `status`, mechanism nodes add `confidence` and `family` (`human_decision`, `principle`, `model_refusal`), defense nodes add `family`, `verdict` and `grade_detail` (the map's original composite label, e.g. `A−/B`, when the normalized `evidence_grade` takes the conservative letter). Edges have `source`, `relation`, `target`, `evidence`; the evidence string names the claim and its locator or basis. Every edge also carries `category` (`technique-mechanism`, `technique-defense`, `mechanism-defense`, `defense-metric`, `provenance`).

## 2. Relations

| Relation | Direction | Read as |
|---|---|---|
| `exploits_mechanism` | technique → mechanism | this technique works through this causal process |
| `prepares_mechanism` | technique → mechanism | reconnaissance supplies the context that ME-17 later trades on |
| `mitigated_by` | technique → defense | a control for the same layer and target class; the edge says how far it holds |
| `bounded_by_analogue` | human technique → defense | structural analogue only; the control was stated for LLM systems, not measured against a human channel |
| `countered_by` | mechanism → defense | the control targets the process the mechanism names |
| `measured_by` | defense → metric | the metric used to evaluate that control |
| `cites_source` | any claim node → source | provenance |

## 3. Query recipes

Load once:

```python
import json
g = json.load(open("CONCEPT_GRAPH.json", encoding="utf-8"))
N = {n["id"]: n for n in g["nodes"]}
out = lambda i, r: [e["target"] for e in g["edges"] if e["source"] == i and e["relation"] == r]
inn = lambda i, r: [e["source"] for e in g["edges"] if e["target"] == i and e["relation"] == r]
```

**Which mechanisms explain a technique?**

```python
[(m, N[m]["name"], N[m]["evidence_grade"]) for m in out("ATK-C01", "exploits_mechanism")]
# [('ME-20', 'Surface-form displacement...', 'A'), ('ME-24', 'Intent laundering...', 'B'), ...]
```

**Which techniques exploit a mechanism, strongest evidence first?**

```python
rows = [(N[t]["evidence_grade"], t, N[t]["name"]) for t in inn("ME-23", "exploits_mechanism")]
sorted(rows)[:10]          # A before B before C before D
```

**What defends against a technique, and which of those are real rather than analogies?**

```python
direct = [(d, N[d]["name"], N[d]["evidence_grade"]) for d in out("ATK-C01", "mitigated_by")]
analog = [(d, N[d]["name"]) for d in out("ATK-H01", "bounded_by_analogue")]
```

**Given a mechanism, what counters it and how is that counter measured?**

```python
for d in out("ME-20", "countered_by"):
    print(d, N[d]["name"], N[d]["evidence_grade"], out(d, "measured_by"))
# INP-06 Paraphrase B ['MET-02','MET-04']; TRN-01 ... ; INP-09 ... ; OUT-01 ... ; TRN-02 ...
```

**Which A-grade techniques have no A- or B-grade defense edge?**

```python
for t in [n["id"] for n in g["nodes"] if n["type"] == "technique" and n["evidence_grade"] == "A"]:
    ds = out(t, "mitigated_by")
    if not any(N[d]["evidence_grade"] in "AB" for d in ds):
        print(t, N[t]["name"])
```

**Everything attached to one node.** Filter edges on `source == id or target == id`; the graph is small enough to traverse in memory.

`jq` equivalents: `.nodes[] | select(.type=="mechanism")`, `.edges[] | select(.source=="ATK-D02" and .relation=="mitigated_by")`.

## 4. Interpretation rules

1. **A grade belongs to a claim, not to a source.** The technique grades are the atlas's; the defense grades are the defense map's; mechanism grades map the map's confidence scale (strong→A, moderate→B, speculative/weak→D) and keep the split rating in `confidence` and in the definition.
2. **`bounded_by_analogue` is not evidence of a human control.** It records that a verification, identity or approval principle in the LLM control map is structurally relevant to a human-channel technique. The corpus does not measure those controls on human targets.
3. **`mitigated_by` is not a guarantee.** Read the defense node's `verdict` (`Holds`, `Cond.`, `Weak`, `Fails`) before treating an edge as coverage; several edges point at controls the map records as failing their claimed property.
4. **`measured_by` is this graph's evaluative assignment.** It names the metric a control's evidence uses, not a claim that every study of that control used every listed metric. Three metrics — `MET-09` (human-adjudicated ASR), `MET-10` (cross-model transfer) and `MET-15` (construct fidelity) — are attack-side instruments kept for completeness; no defense node in the corpus reports them, so they carry no `measured_by` edge.
5. **Sixteen technical techniques have no mechanism edge by design:** `ATK-N01`–`ATK-N08`, `ATK-N10`–`ATK-N13` (poisoning, extraction, privacy, adversarial examples), `ATK-M12`–`ATK-M14` (enumeration, cracking, media) and `ATK-O01` (objective setting). Their success is not mediated by a persuasion or refusal mechanism, and forcing an edge would misstate the corpus.
6. **No payloads.** The graph stores causal and control claims, not operational content. Use the source cards for locators.
7. **Counts are not quality.** 88 of 153 techniques are grade D, mostly practitioner human-channel entries; the graph makes that visible rather than averaging it away.

## 5. Maintenance

IDs are stable across the three input maps; the graph is regenerated from those maps rather than hand-edited. If a map changes, rebuild and diff node/edge counts first, then inspect new `exploits_mechanism` and `mitigated_by` edges — those are the curated judgements and the places an automated rebuild can silently drift.

# Phase 2 · Composition file

Use the five parts of the transient writing view. The research questions set scope and audience. Argument steps supply the logic. Each reason and boundary limits what may be said. Keep significance grounded in prior work. The editorial judgement and verified leads set the reporting options. Read specific evidence in research.json when needed. If new evidence changes a judgement, correct that record and run assess again.

Write RUN/copy.json directly, using only the four keys below. Keep narrative freedom. Follow the brief template and ignore technical IDs when reading aloud. Use the same language as research.json.

```json
{
 "headline":"Scope-qualified finding{C1}",
 "profile":"[Original title](https://example.org/paper) · authors, date, journal, DOI, version and access limits",
 "sections":{
  "glance":["Summary.{C1} Background.{C2}"],
  "picture":["Precedent.{C2} What did the study test?{C1}"],
  "findings":["Point.{C1} Supporting observation.{C1:E1}"],
  "matters":["Contribution.{C1,C2}"],
  "limits":["Boundary.{C1}"],
  "verdict":["Payoff and condition.{C1,C2}"],
  "team":[],
  "terms":[["Term","Definition.{C2}"]],
  "reading":["Original contribution.{C1}","Earlier work.{C2}"],
  "note":["Access and gaps.{C1}"]
 },
 "lead_copy":["Outside finding.{C2} Connection.{C1}"]
}
```

Each paragraph is a string. Put a marker after EACH sentence, even questions, glossary definitions, citations and notes. Use {C1} for all its evidence, {C1:E1+E3,C2:E4} for subsets. Use {C1,C2} for a synthesis, never let a single measurement carry three independent conclusions. For different groups in a sentence mark clauses separately, e.g. "One group rose;{C1} another fell.{C2}" or split sentences. Finish sentences with .?! or 。！？ before the marker. Do not bold findings manually. Use a centre sentence and supporting prose in each finding. Lead questions are automatic. Give one lead_copy string per selected lead, in order, with outside evidence. No leads means []. Links and heading labels are automatic. No scripts to prepare or trim prose.

Run python3 -B SKILL_DIR/scripts/stages.py review RUN. Read the title, abstract and central findings alone. Would a reader who stops there understand the real scope? Check each against the displayed boundaries. Check the rest against your original copy once. Make one combined patch if necessary, e.g. {"headline":"Narrower finding{C1}","sections":{"limits":["Limit.{C1}"]}} in RUN/changes.json. Replace arrays as a unit. Preserve base copy. No extra review for small length changes.

Phase 3: python3 -B SKILL_DIR/scripts/stages.py publish RUN [--patch RUN/changes.json]. Omit brackets and the patch option if unchanged. This validates again and creates final/research-brief.md and final/evidence.json. Do not rebuild or copy. Link both files.

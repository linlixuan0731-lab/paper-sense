# Single-pass authoring contract

Write one UTF-8 draft.json in the workspace. Use this exact shape. Values below describe the content. Replace them. No comments. Use short IDs. All prose follows the request language, except original titles, identifiers and fixed English enums.

```json
{
 "language":"en",
 "headline":"Concrete finding",
 "profile":"Linked paper title, authors, date, DOI, version and access",
 "paper":["Original title","version read","status and notices"],
 "questions":["public","field","study"],
 "context":["actual queries, date, team and gaps","cutoff","prior work and change","significance","independent reporting search and gaps"],
 "sources":{"P":["title","URL or local label","full-text","role","primary record"],"S1":["title","https://example.org","abstract","role","independent research"]},
 "evidence":{"E1":["P","Fig. or passage","inspected","observation","scope"],"E2":["S1","abstract","external","finding","scope"]},
 "claims":{"C1":["claim",["E1"],"supported with qualifications","public rationale","boundary"],"C2":["context",["E2"],"well supported","why","limit"]},
 "argument":[["question","establish","C1","contribution"]],
 "fit":"supporting","review":"editorial check",
 "sections":{
   "glance":[[["Sentence.",["C1"]],["Next sentence.",["C1"]]]],
   "picture":[[["Precedent.",["C2"]],["Question?",["C1"]]]],
   "findings":[[["Point.",["C1"]],["Support.",["C1"]]]],
   "matters":[[["Change.",["C1","C2"]]]],
   "limits":[[["Boundary.",["C1"]]]],
   "verdict":[[["Payoff and condition.",["C1"]]]],
   "team":[],
   "terms":[["Term",["Definition.",["C2"]]]],
   "reading":[[["What to read for.",["C1"]]],[["Earlier work.",["C2"]]]],
   "note":[[["Scope and gaps.",["C1"]]]]
 },
 "leads":[["Public question?","direct","outside fact","bridge","payoff",[["Outside fact.",["C2"]],["Connection.",["C1"]]]]],
 "rejected":[["Question?","thematic","why omitted",[]]],
 "retain":[]
}
```

- Use en or zh. For other languages supply labels in the order of EN in scripts/locale_brief.py and use the appropriate language code. English and Chinese have native budgets. Other languages require manual review of length and punctuation.
- Each section is a list of paragraphs. Each paragraph is a list of sentence rows. One sentence per row, no citations, headings or bold markers. End with punctuation. Optional third element selects an exact evidence subset, e.g. `["Observation.",["C1"],["E1"]]`. Otherwise all evidence for those claims applies. Keep evidence specific. Use separate claims for different sources. Terms and leads have special shapes above. Give 0–2 leads or [] and retain only actual rejected candidates. Use source IDs in rejected rows. Retain rows are [unused detail, claim ID list, reason]. Each claim must be used.
- P is the paper. Access = full-text/excerpt/abstract/metadata. Relationship = independent research/independent context/related research/primary record/institutional account/media/unknown. Basis = inspected/reported/external/calculated. Outcomes = well supported/supported with qualifications/partially supported/inconclusive/speculative/not assessed. Fit = standalone/supporting/defer. Lead relation = direct/explanatory/contextual. Rejected may also use thematic/unresolved. Use direct URLs with literal parentheses percent encoded.
- Each argument row uses a claim published in findings. Role = establish/compare/explain/eliminate/corroborate/extend/qualify. Default sequence depends on the previous row. Optional fifth field lists earlier step IDs such as ["A1","A2"] for actual branches. Converge on a single final answer.
- Run python3 -B SKILL_DIR/scripts/build.py draft.json NEW_FOLDER once. It generates all headings, citations, decision IDs, source index and the schema 3 pair, validating before publication. Fix draft data only on errors. Do not regenerate just to hit a soft target. Review the resulting prose and scientific links. Without Python use the template and records guide manually.

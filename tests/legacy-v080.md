# Claim-first authoring · 0.8

Use write_file directly for one compact JSON draft. No helper code or manual decision records. This complete miniature illustrates syntax only. Replace every placeholder. Each register row also accepts an object with the named fields below. Use short stable IDs. Do not embed sources in prose except the linked paper profile.

```json
{
 "language":"en","headline":"Scope-qualified finding{C1}",
 "profile":"[Original title](https://example.org/paper) · authors, date, journal, DOI, version and access limits",
 "paper":["original title","version","status and notices"],
 "questions":["public","field","study"],
 "context":["queries, services, date, team and gaps","cutoff","prior work and change","significance","reporting search and limits"],
 "sources":{"P":["title","https://example.org/paper","full-text","role","primary record"],"S1":["title","https://example.org/prior","abstract","role","independent research"]},
 "evidence":{"E1":["P","exact figure or passage","inspected","observation with comparator","scope"],"E2":["S1","abstract","external","prior finding","scope"]},
 "claims":{"C1":["claim",["E1"],"supported with qualifications","public reason","boundary"],"C2":["prior claim",["E2"],"well supported","rationale","limit"]},
 "argument":[["question","establish","C1","contribution"]],
 "fit":"supporting","review":"editorial rationale and condition",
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
 "leads":[["Public question?","direct","outside fact","bridge","payoff","Outside finding.{C2} Connection.{C1}"]],
 "rejected":[["Question?","thematic","why omitted",[]]],
 "retain":[]
}
```

Each section is an array of paragraph strings. Each sentence ends with punctuation then a marker. Put one marker after EACH sentence, including questions, reading notes and definitions. Never add bold markers to findings. First sentence automatically bold. Title has a marker and no final period. Mark distinct clauses separately when needed, e.g. "First group rose;{C1} another group fell.{C2}" Use {C1} to reuse the full claim evidence, {C1:E1+E3,C2:E4} for exact subsets. Link every distinct proposition. Do not assign a summary to a single unrelated measurement. Keep each claim's evidence narrow. Verified links automatically follow the sentence. For Chinese write Chinese copy with 。！？ before markers. Use en or zh. For other languages supply labels in EN order in scripts/locale_brief.py and review manually.

Row keys in order:
- paper: title version status. questions: public field study. context: search cutoff findings significance reporting_search.
- sources: title location access role relationship. P is primary. Access full-text/excerpt/abstract/metadata. Relationship independent research/independent context/related research/primary record/institutional account/media/unknown. Use direct URLs, encode parentheses.
- evidence: source locator basis finding scope. Basis inspected/reported/external/calculated. claims: claim evidence outcome reason boundary. Outcome well supported/supported with qualifications/partially supported/inconclusive/speculative/not assessed. Include public reasons for critical interpretations and distinguish observations, author assertions and editorial inferences.
- argument: question role claim contribution. Claim must occur in findings. Role establish/compare/explain/eliminate/corroborate/extend/qualify. Default previous step dependency. Optional fifth field depends_on lists earlier step IDs like ["A1","A2"] for branches. Converge on one answer.
- fit standalone/supporting/defer. leads: question relation discovery connection insight paragraph. Use 0–2 leads, each with external evidence. relation direct/explanatory/contextual. rejected: question relation reason sources (thematic/unresolved also allowed). retain: text claims reason. Omit optional rows with []. Use every claim.

Run python3 -B SKILL_DIR/scripts/workflow.py preview draft.json RUN. This prints the validated preview. Read it once. For revisions write a small changes.json containing only changed keys, e.g. {"sections":{"limits":["Qualified statement.{C1}"]}}. Dictionaries merge, arrays replace as units. Run python3 -B SKILL_DIR/scripts/workflow.py publish draft.json RUN --patch changes.json (omit --patch and its value if unchanged). Use the identical RUN path. Fix structural errors at the named field. No standalone validation or cleanup. Output is RUN/final/.

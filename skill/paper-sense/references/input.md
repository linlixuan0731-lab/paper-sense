# Phase 1 · Research file

Use the host's file writer for RUN/research.json. Use UTF-8 JSON. This synthetic shape is complete. Replace the values. Only short handles are manual. No full prose, report sections or heading markers here.

```json
{
 "language":"en",
 "paper":["original title","version","status and notices"],
 "questions":["public","field","study"],
 "context":["queries, services, date, team and gaps","cutoff","prior work and change","significance","reporting search and limits"],
 "sources":{"P":["title","https://example.org/paper","full-text","role","primary record"],"S1":["title","https://example.org/prior","abstract","role","independent research"]},
 "evidence":{"E1":["P","exact figure or passage","inspected","observation with comparator","scope"],"E2":["S1","abstract","external","prior finding","scope"]},
 "claims":{"C1":["claim",["E1"],"supported with qualifications","public reason","boundary"],"C2":["prior claim",["E2"],"well supported","rationale","limit"]},
 "argument":[["question","establish","C1","contribution"]],
 "fit":"supporting","review":"editorial rationale and condition",
 "leads":[["Public question?","direct","outside fact","bridge","payoff"]],
 "rejected":[["Question?","thematic","why omitted",[]]],
 "retain":[]
}
```

Use arrays in this order or equivalent named objects.
- paper: title version status. questions: public field study. context: search cutoff findings significance reporting_search.
- sources: title location access role relationship. P is primary. Access full-text/excerpt/abstract/metadata. Relationship independent research/independent context/related research/primary record/institutional account/media/unknown. Direct URLs, encode parentheses.
- evidence: source locator basis finding scope. Basis inspected/reported/external/calculated. claims: claim evidence outcome reason boundary. Outcomes well supported/supported with qualifications/partially supported/inconclusive/speculative/not assessed. Include all decisive figures, units, comparison groups, scope, contrary evidence, outside methods criticism and sourced team or term claims. Use distinct records for author interpretation, external checks and your judgement where they differ. State the strongest defensible interpretation and its limiting condition. No private deliberation.
- argument: question role claim contribution. Each step references ONE claim used in findings. Role establish/compare/explain/eliminate/corroborate/extend/qualify. Default sequential dependency, optional fifth field depends_on lists prior steps like ["A1","A2"] for branches. Converge on one answer. Contributions cannot outrun their claims.
- fit standalone/supporting/defer. review states why, the public payoff and reporting condition. leads: question relation discovery connection insight. Use zero to two. Relation direct/explanatory/contextual. rejected: question relation reason sources (thematic/unresolved also allowed). retain: text claims reason. Use [] for none. A claim must be used in copy or retain. Keep facts, sources and reasons concise but complete. English and Chinese use language en/zh. For other languages supply localized labels in EN order in scripts/locale_brief.py.

Run python3 -B SKILL_DIR/scripts/stages.py assess RUN. Read the resulting view before composing. No custom builders, no copies of the view.

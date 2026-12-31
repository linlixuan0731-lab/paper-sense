# Claim-level record extension, version 0.8

For new runs follow the compact input guide. The following schema 3 guide describes the published record, never a second authoring assignment. Store rationale and boundary once per claim. Generated decisions refer to that rationale through their claim IDs and carry section, paragraph, sentence, exact offsets and per-span claim-to-evidence links. A retain row keeps its own reason. Offset pairs count Unicode code points with an exclusive end. The title is mapped. Preserve the source profile and external links. Change semantic markers whenever copy changes meaning. The reverse indexes and copy digest are derived.

Run python3 -B SKILL_DIR/scripts/trace.py RUN/final "short quote" or use the keys headline, verdict, note or a claim ID. Distinguish the span's selected evidence from all evidence registered for its claim. Recheck the original figures and sources for disputed points. Identify specific missing materials. Correct unsupported statements openly. Never assume a compiled record is scientifically accurate.

# Evidence records and targeted answers

Use one record per paper version and analysis. In a writable workspace, save a fresh folder under the requested destination or `research-output/<short-paper-id>-<unique-run-id>/`. Keep the installed package and source documents untouched. Derive safe filenames locally. Avoid overwriting prior runs. Write the two files below together and verify them before pointing to them. If saving fails, retain the response in chat and disclose the gap. Respect requests for chat-only delivery.

- `research-brief.md` contains the language-adaptive report, with no task IDs or drafting instructions.
- `evidence.json` contains linked sections in the format below. Use the exact keys. Use short, factual summaries and public reasons. Exclude hidden deliberation, raw full-text copies, personal contact details, credentials and fabricated fields.

Without file support, keep the same associations in available conversational context. Provide a compact evidence table on request. Do not promise recall across chats. Use the bundled renderer for new runs. For a separate audit run `python3 <skill-directory>/scripts/validate.py --current <run-directory>`. Correct reported problems and rerun before delivery. Without Python, check references manually.

## Record format, version 3

Use one JSON object. All IDs are unique within their collection. Use arrays for multiple IDs. Every value below is a nonempty string unless marked as a list, object or version number.

| Key | Required content |
| --- | --- |
| schema_version | Integer 3 |
| paper | Object with title, version (copy read), status (publication and notices, including unresolved checks) and source (primary source ID). |
| sources | List of objects with id, title, location (verified URL or local source label), access (full-text, excerpt, abstract or metadata), role (what the source supports). Include authors, identifier, date and material overlap when available. |
| context | Object with search (queries, services, date or access limits), cutoff (basis for the historical comparison), findings (field comparison, alternative evidence and later work or gaps) and sources (list of IDs, empty when necessary). |
| evidence | List of objects with id, source (ID), locator (real section, panel or supplied passage), basis (reported, inspected, external or calculated), finding and scope. For calculations give operands and basis. Keep indicators, target, uncertainty and units distinct. |
| assessments | List of objects with id (CL1 etc.), claim, evidence (list of IDs), outcome (R4 label), reason (concise criterion and justification), boundary (R6 limitation or open question). Include applicable R5 context. |
| decisions | List of objects with id, claims (list of assessment IDs), action (include, condense, integrate or retain), text and reason. For each published decision include evidence (the nonempty list of evidence IDs actually used for this sentence, a subset of those linked via its claims). The renderer copies the exact sentence including any bold markers and citation links into text. For retain, describe the unused material and why it stayed out. |

Use as many entries as the source warrants. Ensure all material factual claims, glossary terms, provenance and significant context can be traced. Group closely related statements when they share the same evidence. Include at least one trace per supported major finding. Every assessment must link to a decision, including retained ones. For an unavailable assessment point to the accessible passage that raises the question and name the missing evidence. Do not treat unavailable content as a source observation.

Keep the full source register here, including technical checks, useful conflicting evidence, team verification and references omitted from the curated reading list. Make the background and team search or its access limit visible in context.search. Use context.findings for the prior position, field obstacle and supported change. Link each substantive answer, its field implication and any qualification through the relevant assessment IDs. Map the abstract to the same assessments as the body. Record suppressed routine details together when useful. Keep internal IDs out of the reader’s prose. Legacy schema 1 and 2 files are readable for historical comparisons only.

## Current run fields inside context

Keep schema_version 3. Add these fields to the context object for every new report. Use the exact names. Keep these records separate from the reader-facing prose.

- significance is a nonempty string summarising the R5c counterfactual, one or two contribution types, earlier position, obstacle, change and boundary, or the reason it could not be assessed.
- reporting_search is a nonempty string with the separate E2f query or queries, service, date and material access or verification limits. Explain rejected leads or why search was unavailable if relevant.
- reporting is a list in published order, one object per published direction. Each object has question (the exact question without bold markers, including the question mark), discovery (outside fact), connection (how it relates), insight (what readers could learn), and sources (list of external source IDs for the discovery). All fields except sources are nonempty strings. Include these IDs in context.sources. The linked sources must also occur in that direction’s paragraph and published decision evidence. Use an empty list if no angle was verified and omit that section.

## Additional top-level fields for schema 3

Use the base fields and context above. Use these additional exact keys. Keep explanatory strings short, public and verifiable.

- questions is an object with three nonempty strings public, field and study. Each states a question at its own scale.
- argument is a nonempty array of steps in logical order. Each step has id (unique string), question (sub-question), role (establish, compare, explain, eliminate, corroborate, extend or qualify), claim (assessment ID), depends_on (array of earlier step IDs, empty for an independent starting point) and contribution (how the inference advances or limits the answer). The final step states the supported answer to questions.study through its claim. Connect all essential branches to that step. Every step’s claim must have a published decision within What the Researchers Found. A single step is valid for a simple observation.
- editorial is an object with fit (standalone, supporting or defer), text (the exact Editorial Potential paragraph, including any links), claims (nonempty assessment ID array supporting that judgement) and review (the consequential check made or why further technical detail would not affect coverage).
- candidates is an array of investigated or considered leads. Each has question, relation (direct, explanatory, contextual, thematic or unresolved), reason (short public basis for selection or rejection), sources (external ID array, possibly empty for a dropped idea) and selected (boolean). Match selected questions and source IDs exactly to context.reporting. Drop thematic or unresolved candidates. For no search use an empty array and disclose the gap in context.reporting_search and the verification note.
- Each external source additionally has relationship (independent research, independent context, related research, primary record, institutional account, media or unknown). Record any shared team, data or ownership in role. Independence is assessed relative to the claim. A first-party archive can document a history without confirming a mechanism.

Use the localized equivalent of each template heading. Chinese targets are 1,300–1,700 core units and 400–700 resource units. Each Han character or Latin word or number counts once. The validator reports approximate English word counts for the core and resources separately. Count visible prose from At a Glance to the end of Part III, then resource text including term names and the verification note. Ignore headings, table headers, source labels and profile. Reading time is a model at 150 words per minute. Counts guide revision and never certify comprehension.

## Sentence-level citations

Use the focal article as the only default source. For each assertion drawn even partly from another document, append a compact Markdown hyperlink after the final punctuation, before the next sentence. Include one link per distinct supporting source. Use a short descriptive label such as author and year or agency. Use the pattern “Sentence.” followed by a space and a Markdown link whose label is the author and year or a short source name. Place links outside bold markers and inside the relevant table cell. Use the exact verified HTTP(S) source location, with parentheses in URLs percent-encoded consistently. Never cite a search result or guess a destination.

This applies throughout, even in a short abstract, team histories, definitions, outside comparisons, relevant disclosures, reporting leads and annotated reading. Include independently consulted supplements, earlier versions and works cited by the primary paper. Repeat the link when two successive sentences need it, or compress them into one clear supported assertion. Split claims with different support. Cite every factual premise of an editorial interpretation, making the interpretation clear. Pure editorial questions without external premises need no link. For a linked reading entry put the source link after its annotation. The original paper link in the profile still belongs with its title.

Use a separate decision per externally supported sentence. Reuse a decision only for identical wording and support. Record retained material without publishing links. If no verifiable link exists for an outside claim, omit or narrow it to what the focal text itself reports, with attribution. Log the gap. Do not expose local paths or invent URLs. The validator checks declared dependencies and formatting. Manually verify completeness and source entailment.

## Follow-up procedure

1. Locate the requested sentence or retained topic in decisions. Match its claim IDs, retrieve the assessment and the supporting observations, then look up the source and version. Check dates and changed notices if relevant.
2. Answer directly with the original quantity or distinction, where it appears, the basis for the assessment and its limit. Explain an editorial omission if asked. Show only relevant details. Revisit an original source for a disputed or missing fact. A linked record supports recall, never automatic trust.
3. If a new source changes the result, identify the change, preserve the earlier version and save a corrected pair if appropriate. If access is insufficient, state precisely what remains unresolved. Never regenerate the entire brief for a targeted request unless asked.

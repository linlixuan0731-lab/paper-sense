# Paper Sense · Product specification 0.9.0

## Purpose

Help a communicator enter an unfamiliar research area, understand a paper, reconstruct its argument and decide what is worth covering. The process ends at story discovery. It never requires a purpose questionnaire, an interview plan or a choice of reading mode.

## Input and routing

Accept a PDF, title, link, DOI, citation or identifiable preprint. Ask only to resolve identity. Honour the requested edition, otherwise prefer the corrected publication. Identify partial access before analysis. With metadata alone report the barrier and stop. Apply empirical tests only where relevant. Choose the requested language, then the language of the user instruction, then the conversation language, then English. Ignore the paper title and tool syntax. Localize prose, headings, clarification and follow-ups. Preserve identifiers, original titles, keys and enums.

## Reading contract

The five stages and their links to the 14 extraction, eight reasoning and five communication tasks are in the [method overview](../README.md). The [entry point](../skill/paper-sense/SKILL.md) orchestrates them. A new contradiction can reopen an earlier decision. Apply design-specific evidence standards. Stop additional investigation when further detail could no longer change an editorial choice. Record material gaps.

| Reader need | Operating rule | Observable result |
| --- | --- | --- |
| Fast orientation | Check version, team and preliminary claim, then supply necessary background | An abstract that stands alone, a glossary and verified context |
| Scientific understanding | Distinguish public, field and study questions. Check central evidence and qualify the answer | A bounded conclusion with traceable comparisons |
| Narrative reconstruction | Identify each finding’s contribution and dependencies | Bold sentences tell the story even in isolation |
| Editorial discovery | First assess the paper on its own. Investigate outside leads separately | A reasoned coverage judgement and zero to two verified directions |

## Output contract

Produce one localized [Research Brief](../skill/paper-sense/assets/research-brief.md) and, with file support, a paired [evidence record](../skill/paper-sense/references/records.md). Use a fresh destination for each run. The core needs to work unaided for a reader who has skimmed the abstract and has general scientific literacy. No prior reading is required. The target is a five-minute editorial discussion brief. No opening verdict. Keep evidence depth independent of prose length.

| Section | Typical words | Soft range | Reader outcome |
| --- | ---: | ---: | --- |
| At a Glance | 90 | 75–100 | Calibrate the abstract in four or five sentences |
| I · The Bigger Picture | 110 | 90–130 | Move from a public phenomenon to a single answerable question |
| I · What the Researchers Found | 210 | 180–260 | Retell the argument in two to four connected findings |
| II · Why It Matters | 100 | 75–120 | Distinguish the contribution from what was already known |
| II · Limitations & Open Questions | 90 | 65–110 | Identify two or three limits that change an interpretation |
| III · Editorial Potential | 65 | 45–80 | Choose standalone coverage, a supporting role or deferral |
| III · Further Reporting Directions | 85 | 60–140 | Investigate one strong lead, two if equally valuable, none if unsupported |

The table gives English guidance. Aim for 700–850 English core words. Simple studies may take 600 and complex ones up to 900–950. A partial report can be shorter. Divide by 150 words per minute only for an estimated reading time. Use 120–180 for a sensitivity range. Count visible words excluding headings, table headings, title, publication profile and inline citation labels. The validator approximates this with whitespace-delimited words. Resources are separate, usually 190–360 words, with team background (50–80), glossary (60–120), annotated sources (60–120) and verification (20–40). The recommended reading list never caps the full source register.

Read without the glossary, links or paper. Revisit overloaded paragraphs using the density check in [communication](../skill/paper-sense/references/communication.md). First cut repetition, labels and duplicate support. Retain essential data, counterevidence, inferential transitions, caveats and citations.

Version 3 records add question scales, the connected argument, the coverage decision, source relationships and considered reporting leads. Earlier records remain available for historical checks with the validator’s default mode. Never fabricate missing fields to relabel an old report. On follow-up retrieve only relevant decisions, claims, evidence and sources. Recheck material changes before answering.

## Responsibility

Scripts verify structure and declared links. Reviewers must judge whether sources support the words, the steps jointly answer the question and the lead genuinely earns public attention. Keep documentation, tests and examples outside the installed package.

## Language and performance acceptance

Chinese uses 1,300–1,700 core units and 400–700 optional units. Count each Han character or contiguous Latin word or number once. Exclude links and headings. Other languages require a localized label list and editorial review. Do not infer equivalent reading times across languages.

Two inputs together supply claims, evidence subsets, public reasons, argument steps, candidate leads and copy. The renderer assigns decision IDs, emits a reverse lookup, inserts source links and validates the pair. Keep schema 3 compatibility. Validation failures require a targeted fix. Length advice alone should never trigger another generation cycle. On hosts without Python, use the documented manual fallback.

Measure first user message to final answer, tool calls and retry counts. Record the delivery format, host, model and access. Three to five minutes is a provisional goal. A speed improvement fails editorial acceptance if it loses the decisive comparison, the strongest qualification, independent context or the reason for the coverage decision.


## 0.9.0 claim-centred workflow

Use references/input.md for research and references/composition.md for writing. Preserve all 27 tasks, including independent context and reporting research. Source IDs, evidence IDs and claim IDs are stable local handles chosen by the writer. The compiler assigns location IDs, calculates exact code-point offsets, builds reverse indexes and renders external citations. Mark distinct propositions separately when evidence differs. A title must be mapped before publication. Editorial recommendations and investigative questions must remain distinguishable from factual claims.

The indexed extension of schema 3 uses generator paper-sense/0.9.0. Published decisions inherit reasons from linked assessments. Retained material carries its own reason. Readers expecting a reason string on every decision need the corresponding update. Legacy records remain readable. A changed report invalidates its index. A text digest detects accidental changes, without authenticating the author or verifying entailment.

Within a fresh RUN, write research.json and run scripts/stages.py assess RUN. The printed view is a projection, with no additional persistent judgement fields. Research includes the editorial fit and independently verified lead questions. Write only the headline, profile, tagged sections and lead paragraphs in copy.json. Use scripts/stages.py review RUN. Compare the isolated reading with the scientific boundaries and check full prose in context. Consolidate copy changes into one optional JSON patch. Use scripts/stages.py publish RUN with optional --patch RUN/changes.json. A patch can update only copy, recursively merging dictionaries and replacing whole lists. Changes to the research invalidate the assessment. Review a changed base copy again. The writer is responsible for the semantic fidelity of any final patch. Published pairs under RUN/final cannot be replaced by this workflow. Open another run for corrections. Read back one span with scripts/trace.py RUN/final "phrase". The selected links and all relevant claim evidence are returned separately. Verify the disputed passage before answering.

Ideal English core 700–850 words, acceptable 600–950. Ideal Chinese core 1,300–1,700 units, acceptable 1,100–1,900. Allow one combined edit for excess length. Never remove necessary comparisons or weaken a qualification to hit a count. Reopen only for a substantive problem. Model reasoning and host tool behaviour are not enforced by these scripts.

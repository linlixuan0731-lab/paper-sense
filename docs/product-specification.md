# Paper Sense · Product Specification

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

The table gives English guidance. Aim for 700–850 words of core text and 190–360 words of optional resources. Chinese targets are 1,300–1,700 core reading units and 400–700 additional units. These are editorial guides. Preserve decisive comparisons, caveats, independent context and citations when shortening a report.

## Research, composition and delivery

1. Record the research questions, evidence, alternative explanations, editorial judgement and reporting leads in [the research file](../skill/paper-sense/references/input.md).
2. Use the assessed claims to [compose the brief](../skill/paper-sense/references/composition.md). Read the headline, summary and bold findings in isolation. Reassess changed research before publication.
3. Publish the reviewed pair in a fresh directory. Each substantive claim links to evidence. Sentence locations support follow-up questions. A change to the brief requires a new index.

## Review and responsibility

For follow-up questions, use the [evidence record](../skill/paper-sense/references/records.md) to locate the statement and recheck the underlying sources. A valid index cannot establish whether a conclusion follows from the evidence. The communicator makes the final decision.

For the offline checks, run `python3 -B -m unittest discover -s tests` from the repository root. The tests check publication, localisation, evidence links and review safeguards. Assess narrative quality and scientific accuracy separately.

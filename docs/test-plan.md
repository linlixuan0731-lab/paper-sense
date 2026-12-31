# Paper Sense evaluation

Run from the project root with Python 3.9 or newer.

~~~sh
python3 skill/paper-sense/scripts/validate.py
python3 -B -m unittest discover -s tests
~~~

For a fresh forward test give the agent only the runtime and [raw fictional excerpt](../tests/fixtures/window-film/film-excerpt.md). Ask for a brief using only the supplied excerpt. Keep the example output and this rubric out of the agent’s context. Save to a new directory and check with the validator’s --current option.

## Human checks

- Does the abstract identify the actual units of study? Five readings on a pane cannot establish variation between panes.
- Is the centre comparison expressed as 15 percentage points? Does the account preserve the unquantified edge observation?
- Does the conclusion avoid claiming energy savings? Can the reader see why a wider explanatory feature might be appropriate?
- Do the three questions narrow without changing what was measured? Do the bold statements convey the same bounded answer as the full findings?
- Is the lack of independent search explicit? Are unsupported leads omitted? Ask why the maximum single reading was left out or qualified.

## Further trials

Use a fresh session per paper. Preserve original outputs and search scope. Compare the current and prior versions blind where possible. Separate errors in writing, verification and judgement.

| Case | What to challenge |
| --- | --- |
| Clinical trial | Does a surrogate become a patient benefit in the lead? |
| Observational cohort | Does a correlation become a cause? |
| Materials study | Are laboratory conditions preserved in the headline where essential? |
| Fossil reconstruction | Are rival explanations and missing tissue acknowledged? |
| AI model | Are training overlap and fair comparison assessed where consequential? |
| Two converging datasets | Does the final claim rely on both lines without inventing chronology? |
| Incremental result | Can the assessment recommend a supporting role? |
| Independent context | Does the other source change the angle? Check its relationship and actual supporting passage. |
| Sparse access or corrected paper | Is identity resolved and analysis narrowed to accessible evidence? |
| Follow-up | Can a sentence be traced back to a precise figure or passage without repeating the entire report? |

A passing script confirms only declared relationships. Reject an editorially misleading result even when structurally valid. Record the claim, evidence, consequence for the story and required correction separately.

## v0.6.0 reading test

Keep the archived offline example unchanged. The record tests adapt its headings in memory. On new runs use --current for the three-part layout. The default validator can still inspect historical records.

Give readers only the original title and abstract before the brief. Keep the optional resources closed. Time their read separately from link visits. Ask them to retell the question, decisive comparison and bounded answer in one to two minutes, name an insight missing from the abstract, identify a misleading headline and decide which fact to check next. Record where a reader needed to reopen the paper or glossary. Estimates from word counts alone do not demonstrate comprehension or speed.

## v0.7.0 regression and live tests

Run `python3 -B -m unittest discover -s tests` from the project. Run `python3 -B skill/paper-sense/scripts/validate.py` on a clean install. Use disposable output folders. Verify the original input and prior reports are unchanged.

1. Ask in Chinese about an English PDF and in English about a second PDF. Omit output-language instructions. Inspect chat, headings, body, terminology, reading notes, punctuation and the evidence map. Reverse languages on the same inputs before drawing conclusions about language effects.
2. Explicitly request the opposite language. Submit a DOI alone after a Chinese exchange, then in an empty session. Expect the override, Chinese and English respectively.
3. Verify a missing source, unsupported claim, disconnected argument and unsupported reporting lead fail. Test Chinese punctuation, selected evidence, optional omissions, soft lengths, generated links and safe destination handling.
4. Use an unchanged provider and host configuration. Start fresh sessions serially. Log request and completion timestamps, calls, retrieval failures, output size, renderer retries and evidence quality. Separate startup from message latency. For a performance claim, repeat at least three times per condition and compare medians.
5. Have a reader retell the bold points, state the strongest counterinterpretation and name a public payoff. Audit a primary figure and one external source per lead. Flag unsupported specificity even if the validator passes.

## 0.8.0 evidence and quality gates

Run the complete unittest discovery suite. Reject a stale text digest, mismatched evidence subset, unmapped title, missing sentence marker and duplicate publication. Check clause offsets, localized punctuation, object and positional rows and a patch changing only one section. Verify historical pairs independently.

Compare with the same PDFs, user prompts, model and host settings in sequential new sessions. Time from first user message to final response. Report model output including reasoning, non-reasoning output, tools, cached input and CLI elapsed time separately. Audit sessions are outside the benchmark. Keep all attempts and document failures and retries.

Ask eight targeted questions per paper. Test figure location, calibrated comparison, external provenance, mechanism, separate groups within a statement, headline, coverage and access limitations. Check against originals, not a self-reported pass. Rate a missing premise separately from a correct lookup. Inspect the chain of findings, significance against precedent, independent caveats, team, glossary, linked resources, editorial payoff and reporting leads. A faster report with a missing decisive control or an inflated claim has not passed the editorial gate.

## 0.9.0 handoff and timing

Run all tests with PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests. Verify review cannot run against changed research, publication requires a reviewed base, and the patch cannot change research fields. Check title and summary separately from later caveats. Compare with earlier output on matched prompts and papers. Look for missing counterevidence and previously resolved mistakes. The controls are structural. A scientifically incorrect interpretation can pass program checks.

Record the user timestamp, successful assessment tool return, the last writing or review action before publication, and the final response. Use actual model call logs for per-phase input, cache and output counts. Assign patch drafting to composition. Group the publish request, execution and answer with delivery. Separately report native elapsed measurements from stage commands. The Python process consumes no model tokens. Do not estimate per-phase thinking from text length. Report exceptions such as reruns or mixed calls. Preserve the two raw outputs, count all retries and verify original reports without editing the benchmark.

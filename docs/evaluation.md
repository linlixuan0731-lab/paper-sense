# Evaluation history

Development trials used several versions. The following six papers illustrate the range of evidence considered in earlier trials.

| Study | Question for review |
| --- | --- |
| [Chromosome biology](https://doi.org/10.1038/s41586-026-11416-4) | Does the brief connect a molecular interaction to the organisation of DNA? |
| [Fossil evidence](https://doi.org/10.1038/s41586-026-11390-x) | Can a reader distinguish preserved features from an inferred organ? |
| [Superconductivity](https://doi.org/10.1038/s41586-026-11367-w) | Does the account preserve the pressure conditions and meaning of onset? |
| [Ocean circulation](https://doi.org/10.1038/s41586-026-11426-2) | Does it distinguish the measured signal from the route inferred? |
| [Earth as a distant planet](https://doi.org/10.1038/s41586-026-11395-6) | Could clouds explain a signal attributed to oceans? |
| [Protein modelling](https://doi.org/10.1038/s41586-026-11440-4) | Can readers distinguish predictions from observations? |

## Version 0.9.0

A later two-paper trial used English and Chinese requests in Hermes with DeepSeek Flash. The review compared the generated text with earlier outputs, focusing on which qualifications survived compression. One run was faster than in v0.8.0 and the other slower. Individual timings cannot establish a general speed improvement.

The [example and editorial notes](../examples/dna-state-machine/README.md) illustrate how a qualification in the findings can disappear from the headline. The second trial showed that an overstatement can begin in the assessment itself, for example when a non-significant difference is interpreted as equivalence.

## Local checks

Run these commands from the repository root with Python 3.9 or newer.

~~~sh
python3 -B -m unittest discover -s tests
python3 -B skill/paper-sense/scripts/validate.py
python3 -B skill/paper-sense/scripts/validate.py --current examples/dna-state-machine
~~~

The tests include a fictional window-film fixture for offline checks. They do not run a language model or assess scientific accuracy. See the [test plan](test-plan.md) for the separate editorial checks.

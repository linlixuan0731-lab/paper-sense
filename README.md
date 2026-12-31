# Paper Sense

**What makes a scientific paper worth covering?**

Paper Sense is an AI agent skill for science communicators. It helps you understand a study, assess the evidence behind its claims and discover stories worth pursuing.

I developed the reading method behind Paper Sense from my experience as a researcher working across biophysics, chemistry and materials science.

[Quick start](#quick-start) · [Example brief](#see-it-in-action) · [Reading methodology](#the-scientific-reading-methodology) · [Editorial case study](#from-evidence-to-editorial-judgement) · [Documentation](#documentation)

## What you get

A paper catches your eye. You have time to skim the abstract before an editorial meeting. What can you confidently tell an editor? Does the finding deserve a story of its own, a place in a wider feature, or a closer look before you decide?

Give Paper Sense a PDF, DOI, article link, title or citation. You can start without having read the paper. The agent examines the available research, checks the authors’ account against independent sources and produces two connected files.

- **Research Brief** (`research-brief.md`) gives you the research story and an editorial assessment. The main text is designed for about five minutes of focused reading.
- **Evidence Record** (`evidence.json`) lets you follow a statement back to the relevant observations, sources and scientific judgement. Keep it with the brief for follow-up questions.

| Your question | Where to look in the brief |
| --- | --- |
| What did the researchers find? | At a Glance |
| Why did anyone need to do this study? | The Bigger Picture |
| How does one finding lead to the next? | What the Researchers Found |
| What can the field now explain or do? | Why It Matters |
| Where does the evidence run out? | Limitations & Open Questions |
| Is there a story here? | Editorial Potential |
| What else could make that story worth telling? | Further Reporting Directions |
| Who did the work, which terms matter and what should I read next? | Research Resources |

## See it in action

### Can a DNA device remember the order in which signals arrive?

Imagine giving a device the same two signals in a different order. If it responds differently, it has retained something about its past. Could a device made of DNA do that inside a living cell?

**Original paper** · [A temporally resolved DNA framework state machine in living cells](https://doi.org/10.1038/s42256-023-00707-4), *Nature Machine Intelligence* (2023)

**From the generated brief**

> **The device can gate a CRISPR guide in cultured cells, but order-sensing was shown only in test tubes and the editing gain was small.**

**Editorial Potential**

> The public payoff is a clear idea: a nanodevice that, like a cell, responds to the sequence of signals rather than to a checklist. It belongs in a feature on programmable DNA nanodevices or logic-gated gene editing rather than a standalone story. A writer who does cover it must say that order-sensing was shown in test tubes and that editing gains in cells were small.

[Read the full Research Brief](examples/dna-state-machine/research-brief.md) · [Inspect the Evidence Record](examples/dna-state-machine/evidence.json) · [Review the headline](#from-evidence-to-editorial-judgement)

*Original output from Paper Sense v0.9.0 using DeepSeek Flash through Hermes. Both files are preserved as generated. Read the [editorial review](examples/dna-state-machine/README.md) before reusing claims about the clinical trial.*

## Quick start

### 1. Check your setup

Use an agent that can load skills, read and write local files, and run Python 3.9 or later. The bundled scripts use the Python standard library. Independent research requires web search and access to relevant sources.

### 2. Install the skill

Download the repository using **Code → Download ZIP** and extract it. Inside the extracted project, open `skill/` and copy the entire [paper-sense](skill/paper-sense/) folder to the location for your agent.

| Agent | Check that this file exists after installation |
| --- | --- |
| Codex | `~/.agents/skills/paper-sense/SKILL.md` |
| Hermes | `~/.hermes/skills/research/paper-sense/SKILL.md` |

The `~` represents your home directory. Keep one active copy of the skill and start a fresh session. The project documentation, examples and tests can stay outside the skills directory.

[Step-by-step installation and troubleshooting](docs/installation.md)

### 3. Try a paper

Attach a PDF or give the agent a link to an accessible paper.

~~~text
Use Paper Sense to analyse the attached paper.
Is this study worth covering on its own?
Save the Research Brief and Evidence Record in this folder.
~~~

The brief normally follows the language of your request. You can also specify a different language.

~~~text
Use Paper Sense to analyse https://doi.org/10.1038/s42256-023-00707-4
and write the Research Brief in Chinese.
~~~

### 4. Question the brief

Open the two files in the run's `final/` folder or point your agent to that folder. Try asking one of these questions.

- Which figure supports the second finding, and what did the researchers measure?
- Why did you qualify the authors’ explanation of the mechanism?
- Which parts of the editorial assessment depend on sources outside the paper?

## Why I built Paper Sense

During my doctorate, I read papers to learn how a study was built. I wanted to understand why a team had chosen a particular comparison, what an experiment could reveal and how one result had led to the next question. Sometimes I was looking for a technique I could borrow. Sometimes a single detail changed my reading of the entire study.

As I began moving into science communication, I found a new use for those habits.

A detail that once mattered because I wanted to reproduce an experiment might now matter because it changes what I can responsibly put in a headline. An unexpected finding that complicates the authors’ argument might be the most interesting part of the story.

I started asking which of those reading habits I could make explicit. What do I check almost instinctively in a familiar field? How could someone approaching it for the first time locate the same evidence and recognise when a detail matters?

**The scientific reading methodology is the central design contribution. The Agent Skill makes it repeatable.** A language model can help gather context, connect findings and draft an accessible account. The communicator decides which questions deserve further reporting.

## From researcher to science communicator

A researcher might spend an afternoon studying a single figure because it could shape their next experiment. A communicator looking at the same figure needs to decide what a reader would misunderstand if one detail were left out.

I used that change of purpose to design the brief.

| As a researcher, I ask… | As a science communicator, I ask… | Where this appears |
| --- | --- | --- |
| Who did the work, and what does the team specialise in? | What expertise or history helps explain this discovery? | Behind the Research |
| What does the paper claim? | What is the strongest answer the evidence supports? | At a Glance |
| How does this fit into the literature? | What background does a reader need? What might the authors have missed? | The Bigger Picture |
| What specific problem does this study tackle? | How does the question connect to a larger scientific or public concern? | The Bigger Picture |
| Do the experiments support the claims? | Which qualifications would change how I tell the story? | Findings and limitations |
| How did the team build its argument? | How can one discovery lead a reader to the next? | The sequence of bold findings |
| Which techniques could I learn from? | What could the instrument actually reveal, and does the reader need to know? | Findings and key concepts |

## The scientific reading methodology

Three layers organise 27 analytical tasks. A promising story can send the reader back to a figure. A missing comparison can trigger another search.

~~~mermaid
flowchart TD
    P[Scientific paper] --> A[Information extraction]
    S[Independent sources] --> A
    A --> B[Scientific reasoning]
    B --> C[Communication judgement]
    B -. Missing comparison .-> A
    C -. Check the angle .-> B
    C --> D[Research Brief]
    A --> E[Evidence Record]
    B --> E
    C --> E
~~~

### 1. Information extraction

*What do we know, and what else should we check?*

Start with the paper, its figures and any accessible supplementary material. Trace the authors’ account of the field back to earlier work. Search independently for the closest precedent, conflicting findings and developments that could give a wider audience a reason to care.

[Explore the 14 extraction and contextual research tasks](skill/paper-sense/references/extraction.md)

### 2. Scientific reasoning

*What does the evidence establish?*

Reconstruct the argument one finding at a time. Identify the measurement, the comparison and the assumptions that connect them to the claim. Consider other explanations. Compare the result with prior work to see which uncertainty the study resolves and which questions remain open.

[Explore the 8 scientific reasoning tasks](skill/paper-sense/references/reasoning.md)

### 3. Communication judgement

*What is worth explaining, and how should the story unfold?*

Choose a question that gives readers a reason to follow the research. Build a sequence of findings they can retell. Decide which qualifications must survive simplification. Check potential reporting angles against independent evidence and explain what readers could learn from pursuing them.

[Explore the 5 communication judgement tasks](skill/paper-sense/references/communication.md)

### Reading a paper in practice

The five stages below draw on all three layers. The depth of each check depends on whether it could change the account.

| Stage | Guiding question |
| --- | --- |
| Orient | What claim caught my attention? |
| Contextualise | What was already known, and why was this study needed? |
| Reconstruct | How do the findings work together to support the answer? |
| Evaluate | What changes for the field, and what remains uncertain? |
| Discover | Is there a story here, and where could further reporting lead? |

## From evidence to editorial judgement

### What difference can two words make?

Return to the DNA device. The phrase **“in cells”** seems straightforward until you ask which part of the discovery it describes.

| What the researchers examined | What the comparison supports |
| --- | --- |
| Different orders of molecular signals in test tubes | The device could take different paths depending on signal order. |
| A triggering signal in cultured cells | The device could regulate a gene-editing function under the tested conditions. |
| Whether reversing the signals would change the outcome inside cells | The cellular experiments did not establish this. The order was set by the researchers. |

**Original headline generated by Paper Sense**

> A DNA framework that unlocks in sequence and gates CRISPR editing in cultured cells

The summary and final bold finding explain where sequence recognition was demonstrated. Read the headline on its own, though, and both discoveries could appear to have taken place inside cells.

**Suggested editorial revision**

> A DNA device distinguishes signal sequences in test tubes and controls gene editing in cultured cells

A few extra words preserve the most interesting open question. Can the device distinguish signal order inside a living cell?

### Check the judgement yourself

Open the [Evidence Record](examples/dna-state-machine/evidence.json) and search for `D023`, the bold finding quoted above. Follow its link to claim `C9` and compare the supporting evidence with the headline in `D001`.

Then look at `D007` in the summary. It states the same experimental limit, but its direct evidence link covers only part of that statement. This is a useful place to look back at the primary paper. A working link alone cannot tell you whether the source supports every part of a sentence.

## How the skill works

One agent carries out three phases in the same session.

1. **Research and assessment.** The agent investigates the paper, evaluates the claims and records the argument, qualifications and reporting leads.
2. **Brief composition.** A script brings those judgements together for the writer. The agent chooses the narrative and reviews the headline, summary and bold findings in isolation to catch qualifications lost during editing.
3. **Automated delivery.** Python scripts render the brief, link statements to evidence and check that the files and references fit together.

The [skill instructions](skill/paper-sense/SKILL.md) coordinate the work. The [brief template](skill/paper-sense/assets/research-brief.md) guides the writing. The [record guide](skill/paper-sense/references/records.md) and [scripts](skill/paper-sense/scripts/) explain how a reader can trace a published statement.

## Scope and limitations

Paper Sense is best suited to empirical work in the natural, medical and applied sciences. It is designed for studies that build an argument from observations, experiments or measurements. Formal proofs and interpretive research traditions may call for different reading methods.

- **Access matters.** Missing supplementary material or a paywalled paper can limit the assessment. With bibliographic details alone, the agent should explain the access problem and stop.
- **A search can miss important work.** Check the closest precedents and any claims of priority before publication.
- **Compression can change meaning.** Read the headline and summary against the underlying comparisons, especially when findings span several experimental settings.
- **Performance varies.** The model, research tools and available sources affect depth, writing quality and execution time.

**Paper Sense stops at discovering the story.** Verification for publication, conversations with sources and the final editorial decision remain with the communicator.

### Testing and evaluation

During development, I used six *Nature* papers to examine how the method handles different forms of evidence across molecular biology, palaeontology, condensed matter physics, physical oceanography, planetary science and computational biology.

What can a fossil reveal about an organ that decayed? What can the light reflected by Earth tell us about observing distant planets? Questions like these helped me test whether the brief could explain the reasoning behind a discovery to someone unfamiliar with the field.

Later trials with papers on DNA nanotechnology and biomedical research examined how well scientific qualifications survived the transition from evidence to headline. The v0.9.0 two-paper comparison also tracked time and token use across research, writing and delivery.

| Tested during development | Coverage |
| --- | --- |
| Agent environments | Codex and Hermes with DeepSeek Flash |
| Brief languages | English and Chinese |
| Editorial review | Narrative coherence, scientific interpretation, accessibility and reporting angles |

These qualitative trials informed successive revisions. Their scope varies by version. They do not establish comparative performance across disciplines or models.

## Documentation

- [Installation guide](docs/installation.md)
- [Evaluation history](docs/evaluation.md)
- [Release notes](CHANGELOG.md)
- [Product specification](docs/product-specification.md) — design objectives, requirements and workflow
- [Paper anatomy guide](skill/paper-sense/references/paper-anatomy.md) — where to look for evidence
- [Argument reconstruction](skill/paper-sense/references/argument.md) — how findings support a conclusion
- [Example brief](examples/dna-state-machine/research-brief.md) and [evidence record](examples/dna-state-machine/evidence.json) — original outputs for the editorial case study
- [Test plan](docs/test-plan.md) — evaluation criteria and reproducible checks

## Feedback

Which finding became easier to explain? Where did the brief lose a qualification, miss an important precedent or suggest a surprising story?

Please open a GitHub issue with the paper’s DOI or a public link, the passage in question and what you would change. Leave private manuscripts and confidential notes out of public issues.

## License

Paper Sense is released under the [MIT License](LICENSE). The research papers and other publications referenced here retain their own copyright and licensing terms.

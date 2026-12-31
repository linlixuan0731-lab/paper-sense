# Research Brief

## A DNA framework that unlocks in sequence and gates CRISPR editing in cultured cells

*Paper Sense*

**Original research**  
[A temporally resolved DNA framework state machine in living cells](https://www.nature.com/articles/s42256-023-00707-4) · Yan Zhao, Shuting Cao, Yue Wang, Fan Li and colleagues, Nature Machine Intelligence 5, 980–990 (2023), published 14 August 2023, DOI 10.1038/s42256-023-00707-4 · version of record, Supplementary Information and source data inspected; no correction or retraction notice found; some background reviews read as abstracts only

### At a Glance

Cells act on timing: a signal can mean different things depending on what arrived before. DNA circuits in mammalian cells have so far tested which cues are present, not the order they arrive in. [Groves2016](https://www.nature.com/articles/nnano.2015.278) A China-based team built a six-helix DNA bundle held shut by four strand-displacement locks. In test tubes, different key sequences sent it along different paths among six shapes, reversibly. In cultured breast-cancer cells it opened on a membrane protein and, after a delivered key, released a CRISPR guide. The editing gain was modest, and order-sensing itself was shown only outside cells.

## Part I — Understanding the Research

### The Bigger Picture

Cells read their own history: a signal that triggers a decision in one state may do nothing in another, because what a cell does depends on what came before. DNA suits this kind of engineering, because short strands can be designed to displace one another and a folded DNA object can carry several such locks at once. DNA circuits tested inside mammalian cells have nonetheless computed combinations of cues, not sequences. [Groves2016](https://www.nature.com/articles/nnano.2015.278) A DNA state machine that senses the order of inputs had been built only in test tubes. [Liu2022](https://www.science.org/doi/10.1126/sciadv.abm9530) So the question was whether a compact DNA framework could do the same inside a living cell, and use its states to control a gene-editing tool.

### What the Researchers Found

**A six-helix DNA bundle with four strand-displacement locks folds into six shapes that can be told apart by their fluorescence.** Side-lock keys give a half-open rod, end-lock keys a V shape, four keys split the halves. Three dye–quencher pairs distinguish the six states at 95% confidence in nine repeats.

**The path through those shapes depends on the order of the keys, and the switches can be reversed.** Keys 1,2 then 3,4 trace S1–S2–S6; 1,3 then 2,4 trace S1–S4–S6; all four at once jump S1 to S6. Relocking strands close it again, after which another pair can reopen it. The authors report one half-open state equilibrating in under 10 minutes, against over 10 hours cited for a larger origami robot.

**In cultured breast-cancer cells the device opens on a membrane protein and, separately, on a delivered DNA key.** Two AS1411 locks respond to nucleolin on MCF-7 cells, raising the donor-to-acceptor ratio over an hour while a control without them stays closed. The bundle enters cells better than single-stranded DNA, and a key added four hours later meets it in about 44% of puncta.

**The device can gate a CRISPR guide in cultured cells, but order-sensing was shown only in test tubes and the editing gain was small.** Nucleolin then key cut about 68% of plasmids; key first left cutting suppressed. In cells the key gave condensed nuclear dCas9–EGFP spots consistent with telomeres; without it the signal stayed diffuse. With an EGFP guide and key, 19.5% of cells were EGFP-negative against 8.6% without the key and 3.1% untreated. Order-sensing DNA state machines had been shown only in test tubes. [Liu2022](https://www.science.org/doi/10.1126/sciadv.abm9530)

## Part II — Assessing the Findings

### Why It Matters

DNA computing has largely been a test-tube pursuit, and what ran inside cells was combinational logic: gates that check whether cues are present. [Jung2025](https://spj.science.org/doi/10.34133/icomputing.0112) This study adds a small, reversible device whose state depends on what happened before, and shows that it can hold a CRISPR guide in check until a cue arrives in cultured cells. That gives the field a way to make a payload conditional on a sequence of events rather than a single trigger, though order-sensing inside a cell and any effect in a living animal remain untested.

### Limitations & Open Questions

**Order sensitivity was proven in test tubes, not in cells.** In cells the dosing schedule set the sequence: membrane cue first, key four hours later.

**The editing gain is smaller than the headline number suggests.** EGFP-negative cells rose from 8.6% with the device alone to 19.5% with the key, against 3.1% untreated. Off-target cutting, viability and normal cells were not tested.

**The tumour-recognition step relies on a debated aptamer.** [ReyesReyes2010](https://pubmed.ncbi.nlm.nih.gov/20861190/) AS1411's uptake mechanism has been contested since 2010, and its Phase 2b trial failed on clearance and potency. [Carvalho2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6538641/) The paper shows nucleolin is high in MCF-7 and low in MCF-10A but never tests normal-cell delivery or editing.

## Part III — Discovering the Story

### Editorial Potential

The public payoff is a clear idea: a nanodevice that, like a cell, responds to the sequence of signals rather than to a checklist. It belongs in a feature on programmable DNA nanodevices or logic-gated gene editing rather than a standalone story. A writer who does cover it must say that order-sensing was shown in test tubes and that editing gains in cells were small.

### Further Reporting Directions

**Could a gene-editing treatment switch on only when conditions are right?** Independent teams have already built CRISPR carriers that release cargo only when two tumour hallmarks coincide. [Pan2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840398/) One degrades only in acid plus hypoxia and gave about 32% EGFP loss in cells and 25% EGFP-negative cells in mouse tumours. [Pan2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840398/) Such gates test coincidence; this framework asks whether order buys extra control. Comparing the two shows where smart delivery stands. [Pan2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10840398/)

**Is the device's cancer-recognition molecule really cancer-specific?** AS1411 was reported to enter cancer cells by macropinocytosis and to need nucleolin only for later, self-amplified uptake, results its authors called inconsistent with the receptor model. [ReyesReyes2010](https://pubmed.ncbi.nlm.nih.gov/20861190/) Its Phase 2b trial was terminated for rapid clearance and low potency. [Carvalho2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6538641/) This framework uses two AS1411 locks on nucleolin but never tests normal cells. Auditing that step would show how much tumour targeting rests on a contested claim. [Carvalho2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6538641/)

## Research Resources

### Behind the Research

The work was led by Chunhai Fan at Shanghai Jiao Tong University, a CAS academician working on DNA nanotechnology, computing and storage, and by Jiang Li, now at Shanghai University after posts at the Shanghai Institute of Applied Physics and the Shanghai Advanced Research Institute. [FanLab](https://scce.sjtu.edu.cn/en/Faculty_Directory/194.html) [LiLab](https://mbio.shu.edu.cn/EN_Version/Jiang_Li_.htm) Both list earlier DNA-framework, DNA-circuit and nanomachine papers. [FanLab](https://scce.sjtu.edu.cn/en/Faculty_Directory/194.html) [LiLab](https://mbio.shu.edu.cn/EN_Version/Jiang_Li_.htm) The study was funded by Chinese public programmes and declares no competing interests.

### Key Terms & Concepts

| Term | What it means here |
| --- | --- |
| Finite-state machine | A device whose next state depends on its current state as well as the new input, so order can change the outcome. |
| Toehold-mediated strand displacement | A DNA key binds a short exposed toehold and displaces an incumbent strand by competition, opening a lock without enzymes. |
| Six-helix bundle | A rigid DNA framework of two three-helix half-tubes joined into a rod about 22 nm long and 7.5 nm wide. |
| AS1411 aptamer | A DNA aptamer that binds nucleolin, a protein abundant on some tumour cell surfaces and in nucleoli; its selectivity is debated. [ReyesReyes2010](https://pubmed.ncbi.nlm.nih.gov/20861190/) |
| sgRNA and dCas9 | A guide RNA paired with an inactive Cas9 that binds a chosen DNA locus; here the guide is held until the key releases it. |

### Sources & Further Reading

The focal paper — device design, test-tube switching, the cell experiments and their limits in one place. [P](https://www.nature.com/articles/s42256-023-00707-4)

Liu et al. 2022 — the closest precedent, a temporal-order DNA state machine on origami run in test tubes. [Liu2022](https://www.science.org/doi/10.1126/sciadv.abm9530)

Groves et al. 2016 — DNA strand-exchange logic gates operating inside mammalian cells. [Groves2016](https://www.nature.com/articles/nnano.2015.278)

Jung et al. 2025 — independent review of what it takes to run DNA circuits inside cells. [Jung2025](https://spj.science.org/doi/10.34133/icomputing.0112)

Reyes-Reyes et al. 2010 — the study that challenged the nucleolin-receptor account of AS1411 uptake. [ReyesReyes2010](https://pubmed.ncbi.nlm.nih.gov/20861190/)

*Verification note — Based on the paper, its Supplementary Information and source data, plus abstracts or full texts of cited and independent works retrieved on 30 December 2026; no independent replication of the in-cell experiments was found.*

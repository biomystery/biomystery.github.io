---
layout: post
reading: true
title: "Two coding agents, three blind rounds on a Kaggle competition: what I observed"
date: 2027-01-01
permalink: /blog/two-coding-agents-three-blind-rounds-kaggle/
description: "I gave the same Kaggle breast-cancer progression task to Claude and Codex in three blind rounds. Public scores, what each route did, and what I observed — without claiming which model is generally stronger."
image: /assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/banner.png
tags: [agentic-ai, biopharma-ai]
contributions:
  - role: "Experiment design"
    name: "Frank Cheng"
  - role: "Claude route"
    name: "Claude Opus 5.6 via Claude Code (v2.1.358 when checked on 29 December 2026)"
  - role: "Codex route"
    name: "Codex using GPT-6.3 Astra (Codex CLI v0.179.0 when checked on 29 December 2026)"
  - role: "Prompt writing and dispatch"
    name: "Grok Bot (underlying model not exposed)"
  - role: "Background research"
    name: "agy (Antigravity CLI v1.6.4 when checked on 29 December 2026)"
  - role: "Figures"
    name: "prepared by [Muse](https://muse.ai/join) (Muse Spark 1.3; invite code Q6074K)"
  - role: "Submissions"
    name: "[Muse](https://muse.ai/join) (Muse Spark 1.3; invite code Q6074K), representing Frank"
  - role: "Drafting and fact-checking"
    name: "[Muse](https://muse.ai/join) (Muse Spark 1.3; invite code Q6074K), reviewed section by section by Frank Cheng"
revisions:
  - version: "v1.1"
    date: "2027-01-01"
    note: "Corrected same-fold replay values, completed borrowing disclosure, pinned notebook and repo links, updated Figures 1 and 5, and normalized tags."
  - version: "v1.0"
    date: "2027-01-01"
    note: "Initial publication (commit a8a1929), followed by caption and citation formatting (commit 157fbfc)."
    commit: "a8a1929"
---

> **TL;DR.** I gave the same Kaggle breast-cancer progression task to two coding agents, Claude and Codex, in three blind rounds where neither route could see the other. Public scores were Claude 0.70 / 0.69 / 0.70 and Codex 0.67 / 0.67 / 0.66 across V1–V3. Both reached a good level quickly; the harder limit seemed to be the competition data itself, where scores cap around 0.7x. This post records what each route did and what I observed, without claiming which model is generally stronger.

## 0. Background

I ran this mainly to learn how a Kaggle machine-learning competition works. What I found is that AI coding agents can already reach a good level on a real competition task. At the same time, the competition itself seems to have structural limits: scores appear to cap around 0.7x, which suggests some of the factors that decide progression are not captured in the data, and cannot be predicted from it.


**Contents**

- [0. Background](#0-background) — The competition, patients, landmark, and data structure.
  - [0.1 The competition](#01-the-competition)
  - [0.2 Patients and treatment](#02-patients-and-treatment)
  - [0.3 The Day-99 landmark](#03-the-day-99-landmark)
  - [0.4 Two domains, one training domain](#04-two-domains-one-training-domain)
  - [0.5 A conventional approach](#05-a-conventional-approach)
  - [0.6 Clinical coordinates](#06-clinical-coordinates)
- [1. Protocol](#1-protocol) — How the two blind routes were set up and run.
  - [1.1 Motivation](#11-motivation)
  - [1.2 The actual protocol](#12-the-actual-protocol)
- [2. Results](#2-results) — Versions, public scores, build time, and public coordinates.
  - [2.1 What each version was](#21-what-each-version-was)
  - [2.2 Scores and build time](#22-scores-and-build-time)
  - [2.3 Public coordinates](#23-public-coordinates)
- [3. What each route did](#3-what-each-route-did) — Claude and Codex approaches, compared side by side.
  - [3.1 Claude](#31-claude)
  - [3.2 Codex](#32-codex)
  - [3.3 Side-by-side comparison](#33-side-by-side-comparison)
  - [3.4 Common ground](#34-common-ground)
- [4. Observations](#4-observations) — What stood out across the three rounds.
- [5. Possible explanations for the public-score gap](#5-possible-explanations-for-the-public-score-gap) — Why scores differ, and evidence that could distinguish explanations.
  - [5.1 The gap between the routes](#51-the-gap-between-the-routes)
  - [5.2 The gap to the public reference scores](#52-the-gap-to-the-public-reference-scores)
  - [5.3 Evidence that could distinguish explanations](#53-evidence-that-could-distinguish-explanations)
- [6. Limitations](#6-limitations) — What this experiment cannot show.
- [7. Summary](#7-summary) — My takeaways from the three rounds.
- [Appendix A. Prompts](#appendix-a-prompts) — Prompt asymmetry between the two routes.

### 0.1 The competition

In December 2026, I entered the [Novartis – Breast Cancer Progression Prediction](https://www.kaggle.com/competitions/novartis-breastcancer/) competition on [Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/) (17 December 2026 – 18 March 2027), which asks for one risk score per patient: higher should mean earlier disease progression. Scoring uses [Harrell's C-index](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html) (Harrell et al., 1982) to evaluate that risk ranking: it rewards correct ordering of comparable patient pairs, not prediction of a progression date or death.

**C-index.** Among comparable pairs, the model gets a point if the patient who progressed first had the higher risk score, and half a point for a tie. It ranges from 0 to 1: 0.5 is no better than chance, 1 means every comparable pair is ordered correctly, and 0.70 means about 70% of comparable pairs are ordered correctly.
{: .note}

### 0.2 Patients and treatment

The patients have advanced breast cancer. They receive a [ribociclib](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209092s024lbl.pdf)-containing regimen: [ribociclib](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209092s024lbl.pdf) (FDA, 2025), a [CDK4/6 inhibitor](https://www.nejm.org/doi/10.1056/NEJMoa1609709) (Hortobagyi et al., 2016), combined with [endocrine therapy](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209092s024lbl.pdf), the standard combination in hormone receptor-positive, HER2-negative advanced or metastatic breast cancer. [Endocrine therapy](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209092s024lbl.pdf) reduces estrogen production or interferes with estrogen-receptor signaling, while [ribociclib](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/209092s024lbl.pdf) blocks a downstream cell-division switch.

Day 0 is treatment start. The recorded outcome is progression, or [right-censoring](https://en.wikipedia.org/wiki/Censoring_(statistics)) (still progression-free at last follow-up).

### 0.3 The Day-99 landmark

Each patient contributes medical history, baseline data, and records through Day 99 after treatment start, inclusive. Everyone in the analysis remained progression-free beyond Day 99. The task is to rank progression risk after that [landmark](https://pmc.ncbi.nlm.nih.gov/articles/PMC5711994/) (Putter & van Houwelingen, 2017), roughly the point at which early response and tolerability information has accumulated.

In the training set, 606 of 1,146 patients (53%) have recorded progression after Day 99 and 540 are right-censored; the [Kaplan–Meier](https://en.wikipedia.org/wiki/Kaplan%E2%80%93Meier_estimator) (Kaplan & Meier, 1958) median progression time is Day 1,108 from treatment start, with about 82% progression-free at one year and 63% at two years ([Figure 1](#figure-1)).

![Figure 1. Kaplan–Meier progression-free curve from the Day-99 landmark](/assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/figure-1-km-progression.png){:#figure-1}

**Figure 1.** Kaplan–Meier progression-free curve for the training set from the Day-99 landmark. The horizontal axis shows days since treatment start (Day 0), not days since the landmark; the curve begins at the Day-99 landmark, where every patient was still progression-free. Dark blue line: progression-free proportion. Shaded band: 95% confidence interval. Numbers below the axis: patients at risk.
{: .note}

The fields cover history, metastatic sites, prior treatment, [ECOG](https://ecog-acrin.org/resources/ecog-performance-status/) (Oken et al., 1982) status, questionnaires, vital signs, and ECG — no images, genomics, or routine labs. Some are anonymized (`METALOC1`–`METALOC6` for metastatic sites, `RECSTATUS1`–`RECSTATUS3` for receptor status), so individual columns cannot always be read clinically. Completeness varies sharply: baseline and therapy fields cover essentially all patients (100%, with 98–100% of cells non-missing); questionnaires (77–78% of patients), ECG (81%), and prior-treatment records (52–63%) are sparser; serious adverse event (SAE) code slots are sparsest at the cell level (16% of cells filled) ([Figure 2](#figure-2)).

![Figure 2. Data integrity by field group](/assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/figure-2-data-integrity.png){:#figure-2}

**Figure 2.** Data integrity by field group in the training set. Blue: share of patients with any record in the group. Grey: share of non-missing cells. Right-hand labels: column counts for wide coded groups, record counts for longitudinal tables.
{: .note}

### 0.4 Two domains, one training domain

Patients come from two study domains: a real-world registry (STUDYTYPE 2 in the data) and a clinical trial (STUDYTYPE 1 in the data). Below I call them the registry domain and the trial domain. The training set contains 1,146 patients, all from the registry. The hidden test set contains about 920 patients: roughly 574 registry patients (62.4%) and 346 trial patients (37.6%). The two [C-indices](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html) are averaged with equal weight, so the smaller trial domain contributes half the score ([Figure 3](#figure-3)).

In my view, that is the central difficulty. Local [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) on the training data estimates performance in the registry domain only. It cannot directly measure transfer to trial patients, whose eligibility, treatment, follow-up, and recording patterns may differ. The hidden trial-domain distribution was not observed in this experiment. In practice that means leaning on clinical priors and monotonicity constraints that should transfer across domains, and stress-testing models under simulated shift.

This is a code competition: the downloadable test files contain only six sample patients (three per domain), enough to check file formats and run a notebook end to end. The roughly 920 hidden test patients' features are not released; Kaggle reruns the submitted notebook on them server-side. No test-versus-training feature comparison is possible.

![Figure 3. Day-99 landmark timeline and the two study domains](/assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/figure-3-landmark-domains.png){:#figure-3}

**Figure 3.** (A) Timeline from prior history through Day 0 and the Day-99 landmark to post-landmark progression. (B) Set composition by domain with score weights, and the public/private leaderboard split of the test patients. Dark blue: registry. Gold: trial. Teal: public subset. Grey: private subset.
{: .note}

### 0.5 A conventional approach

A standard pipeline has four steps. First, [exploratory data analysis (EDA)](https://en.wikipedia.org/wiki/Exploratory_data_analysis) (Tukey, 1977) checks the outcome distribution, completeness, and univariate associations. Next, [feature engineering](https://en.wikipedia.org/wiki/Feature_engineering) aggregates the longitudinal records available by Day 99 into one cross-sectional row per patient: first, last, extreme, mean, slope, and change summaries; intervals since prior treatments; encoded categories; and missingness indicators where useful. Then model selection compares penalized [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x) (Cox, 1972) models, a stable linear baseline, with tree-based survival models for nonlinearities, often combined by rank fusion. Finally, local [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) guides feature, model, and weight choices, with limited leaderboard submissions as feedback ([Figure 4A](#figure-4)).

On top of that standard loop, the two-domain scoring invites domain-specific handling. Because each test patient's domain is known and scoring is within domain, one option is routing — different feature sets or model weights for registry and trial patients, rather than a single model for both. With no labeled trial patients to learn from, the trial side could lean on clinical priors and monotonicity constraints that should transfer, keep features that stay populated and meaningful under trial recording, and treat simulated-shift validation — reweighting or subsampling the registry toward a trial-like population — as a stress test, not a measurement. External evidence can fill part of the gap: published eligibility criteria, baseline distributions, and prognostic factors from comparable ribociclib studies (Section 0.6) ([Figure 4B](#figure-4)).

![Figure 4. Conventional pipeline with a routing branch](/assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/figure-4-pipeline.png){:#figure-4}

**Figure 4.** (A) Conventional pipeline: EDA, feature engineering, model selection, and cross-validation on the registry training domain. (B) Routing branch at prediction time. Dark blue: registry route. Gold: trial route.
{: .note}

### 0.6 Clinical coordinates

For external context, I looked at three published ribociclib studies:

- [MONALEESA-2](https://www.nejm.org/doi/10.1056/NEJMoa1609709) (Hortobagyi et al., 2016) — a randomized first-line trial of ribociclib plus [letrozole](https://www.nejm.org/doi/10.1056/NEJMoa1609709) versus placebo plus letrozole.
- [RIBECCA](https://pubmed.ncbi.nlm.nih.gov/38154393/) (Fasching et al., 2024) — an open-label phase IIIb study.
- [RIBANNA](https://pubmed.ncbi.nlm.nih.gov/40381382/) (Decker et al., 2025) — a real-world study.

MONALEESA-2 sets the scale: [median progression-free survival of 25.3 versus 16.0 months](https://pubmed.ncbi.nlm.nih.gov/29718092/) (Hortobagyi et al., 2018) and [median overall survival of 63.9 versus 51.4 months](https://pubmed.ncbi.nlm.nih.gov/35263519/) (Hortobagyi et al., 2022), in the separate reported analyses. Those trial populations are not the Day-99 [landmark](https://pmc.ncbi.nlm.nih.gov/articles/PMC5711994/) population here — the trial clock starts at randomization, whereas everyone here was still progression-free at Day 99 — so the numbers only set scale, not an expected value for this cohort. RIBECCA and RIBANNA show what phase IIIb and real-world populations look like; any correspondence between those studies and the competition's two domains is unconfirmed.

Published prognostic factors in related settings include [liver or visceral metastases, worse ECOG status, later treatment line, and low progesterone-receptor expression](https://pubmed.ncbi.nlm.nih.gov/39464426/) (Liu et al., 2024); a [shorter treatment-free interval](https://pubmed.ncbi.nlm.nih.gov/40381382/) (Decker et al., 2025) also remained prognostic in RIBANNA. Definitions and adjustment sets vary across studies, so these are directional priors, not universal monotonic laws.

## 1. Protocol

### 1.1 Motivation

I wanted to judge how well frontier models handle a real Kaggle task end to end — reading the problem, building features, choosing validation, deciding what to change between versions — and to compare two of the newest frontier models head to head: [Claude Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) (Anthropic, 2026), released 21 December 2026, against Codex on [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) (OpenAI, 2026), released 11 December 2026. A live competition shows more than a toy problem, and this one is a good fit: a traditional machine-learning problem with modest compute, so the work is modeling judgment rather than GPU scale.

Neither launch post reported a Kaggle-style machine-learning score. The closest launch rows were agentic coding and science — Terminal-Bench 4.1, 73.0% versus 67.3%, and Terminal-Bench-Science 0.1, 79.3% versus 78.9% (Anthropic, 2026); the OpenAI table (OpenAI, 2026) added an internal Data Science score of 51.0% for Astra, against 38.9% for Opus 5.5, with no Opus 5.6 row. On [DeepRSI v1.1](https://trustthebench.com/news/deeprsi-v1-1-ml-research-agent-benchmark) (TrustTheBench, 2026), published 24 December 2026, Opus 5.6 led Astra on 48-hour machine-learning research tasks, 1,987 versus 1,794 Elo — though part of that gap reflects Astra runs zeroed for rule-breaking; counting those runs, the lead would be 41 Elo.

### 1.2 The actual protocol

Each round followed the same cycle ([Figure 5A](#figure-5)): I set the rules and goals, Grok Bot turned my instruction into prompts and dispatched them, the two routes ran blind, each version froze before [Muse](https://muse.ai/join) (invite code Q6074K) submitted it on my behalf, and Grok Bot, [Muse](https://muse.ai/join), and I reviewed the result. The feedback came back to me, and I set the next instruction ([Figure 5B](#figure-5)). What follows adds only what the figure cannot show.

![Figure 5. Dispatch-and-review cycle and instructions by round](/assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/figure-5-protocol.png){:#figure-5}

**Figure 5.** (A) The dispatch-and-review cycle. (B) My instruction at each step, from background research through the three rounds reported here, V1–V3.
{: .note}

**My instructions.** Before V1, the background research went to agy (the Antigravity CLI agent). V1: run the competition for the best score, in a private repo, reproducible, with a full tech report — and the same task to Codex, strictly blind. V2, after both routes landed outside the top 1000: an improvement plan and an EDA report with figures before rebuilding, with each route's own subagents and self-verification allowed. V3: each route told only its own scores, external research and external data opened, mutual blindness kept.

**Dispatch.** Grok Bot expanded those instructions into the ten prompts actually dispatched, five per route (V1, V2 plan, V2 EDA, V2 build, V3 build). The prompts were **not identical** (Appendix A; the full archive stays private): they differed in readable materials, diagnostic hints, and the leaderboard pattern each route was asked to explain. Prompt design is therefore itself a confounder, and outcomes cannot be attributed to the models alone as cleanly as the shared setup suggests. What was shared: the same data, Day-99 [landmark](https://pmc.ncbi.nlm.nih.gov/articles/PMC5711994/), scoring, and a Deep Research background report (disease and treatment background, the two-domain setup, literature priors, other competitors' experience), so V1 was not built from the competition page alone. The report missed some public competitor work that already existed, which surfaced during V3; the 0.73 rerun in Section 2.3 was recorded after V3 froze, so it was not something the report overlooked at its original value.

**Blind routes.** The intended isolation — same task to both routes, no looking at each other, external research opened only at V3 ([Figure 5B](#figure-5)) — was enforced unevenly:

- **Mutual blindness, V1 gap.** Codex's prompt stated the prohibition explicitly; Claude's did not, and allowed reading the whole project directory. Codex's V1 also froze while Claude was still running, leaving a leakage path. I found no evidence leakage occurred, but complete access logs are unavailable, so V1 blinding is intended rather than proven. From V2, both routes were explicitly barred from each other's work.
- **External research, one exception.** It was restricted in V1–V2 (explicit only from V2), but during V2 diagnosis Claude read the public repository [ajuarez93/kaggle](https://github.com/ajuarez93/kaggle/tree/b5b21cf089c43daeb7fdf0e5518c66ffc48175da) before external research opened. It then excluded some overlapping directions in implementation and did not revisit them, as far as the records show; Codex read no external competition repository in V2. That broke external isolation — separate from the V1 gap — and the round was retained with that qualification.

**Review and feedback.** Neither route submitted on its own; [Muse](https://muse.ai/join) submitted for me, under one shared allowance of at most three submissions per day. After each freeze, Grok Bot, [Muse](https://muse.ai/join), and I reviewed the recorded score and build, and the next instruction ([Figure 5B](#figure-5)) is what I decided from that review. After each round, I had Grok Bot tell each route its own score — and only its own. There was no repeated probing to tune weights, but public scores did shape the work: the V3 prompts set explicit targets (Claude: beat 0.70, break 0.71+; Codex: break out of 0.67 toward 0.71+), so scores were not sealed from later versions. The restraint had a reason: the public leaderboard covers about 35% of the hidden test set at two decimals, and adapting to it repeatedly risks fitting that subset rather than the remaining 65%. Public scores were coarse feedback between frozen versions, not a tuning signal. For each version, I recorded the local registry estimate, public score, development time (recorded build windows only, excluding some diagnosis and EDA — not total human or compute cost), feature and model choices, validation design, and external-information exposure.

## 2. Results

### 2.1 What each version was

Three rounds were submitted, V1–V3, one version per route per round. The two routes shared a broad skeleton — Day-99 aggregation with [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x)-based rank fusion, selected mainly by local validation — and differed in how they spent their effort ([Table 1](#table-1)).

In V1 both submitted Cox/tree fusions: Claude over a wide 89-feature panel, Codex with penalized Cox and domain-aware validation. In V2 Claude pruned to 58 features and added monotonic constraints inside one member, while Codex engineered continuous recency-decay timing features and weighted a six-model fusion toward its linear members. In V3, with external research opened, both moved to domain-specific recipes: Claude restored wider panels and added a fixed literature score as one trial-domain vote, adapting public components; Codex dropped tree members from the submitted design and rejected a fixed literature offset that hurt its local estimates.

The contrast in approach was consistent across rounds. Claude traded time for width and prior structure — broader panels, clinical direction constraints, a literature vote for the unseen domain. Codex traded width for timing features and validation pressure — recency summaries, simulated study-shift stress tests, and linear-heavy weighting. Their scores follow in Section 2.2; Section 3 gives the full design record.

| Round | Claude | Codex | External research |
| --- | --- | --- | --- |
| V1 | 89-feature [ridge](https://doi.org/10.1080/00401706.1970.10488634) (Hoerl & Kennard, 1970) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), depth-2 [CatBoost](https://arxiv.org/abs/1706.09516) (Prokhorenkova et al., 2018) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), and [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1) (Geurts et al., 2006) rank fusion | Penalized [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x) and [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1) rank fusion, domain-aware validation | Shared report only; no new search intended, restriction not yet explicit |
| V2 | Pruned 89 features to 58, removed [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1), added [XGBoost](https://arxiv.org/abs/1603.02754) (Chen & Guestrin, 2016) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x) with monotonic constraints in that member | Continuous recency-decay features; interval [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), pairwise logistic, and [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1) in a weighted six-model rank fusion | Still restricted, Claude repository exception above |
| V3 | Wider panels restored; domain-specific ensembles; the V1 blend, the 207-column wide panel, and the fixed literature score were used for the trial domain only | Domain-specific ensembles; tree members dropped in the submitted design, local estimates still improving | Opened; adapted public code on the Claude route (Section 3.1); still barred from each other's work |

**Table 1.** Version sequence.
{:#table-1}
{:.note}

### 2.2 Scores and build time

Both routes' local registry estimates rose across the three versions, while public scores were flat to slightly down ([Figure 6](#figure-6)). Local values in the figure are matched-fold replay estimates within each route: Claude 0.640 → 0.645 → 0.659 and Codex 0.645 → 0.650 → 0.661. (For reference, the originally reported estimates were Claude 0.635 → 0.642 → 0.659 and Codex 0.645 → 0.650 → 0.661, using differing seed and fold sets across rounds.) Claude's public score moved 0.70 → 0.69 → 0.70 and Codex's 0.67 → 0.67 → 0.66, a same-round gap of 0.02–0.04.

![Figure 6. Local estimates, public scores, and build time by round](/assets/posts/2027-01-01-two-coding-agents-three-blind-rounds-kaggle/figure-6-trajectories.png){:#figure-6}

**Figure 6.** (A) Local registry estimate by round, matched-fold replay within each route. (B) Public-leaderboard display score by round. (C) Recorded build time by round, in minutes. Dark blue: Claude. Gold: Codex.
{: .note}

Because the local protocols and public subset measure different things, the trajectories are a record, not a direct estimate of hidden-domain performance.

Codex's recorded build windows were shorter in every round ([Figure 6C](#figure-6)): about 46 minutes in total against Claude's 3 hours 5 minutes, excluding some diagnosis and EDA work. Part of Claude's V1 time was broader evaluation scope, including an estimated extra hour of [TabPFN v2](https://pubmed.ncbi.nlm.nih.gov/39780007/) (Hollmann et al., 2025) [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) on CPU; that estimate was not independently timed and should not simply be subtracted. Both routes finished three versions within one day; the sixth public score followed the next day after a submission-limit delay.

### 2.3 Public coordinates

At V1 submission (26 December 2026), the public leaderboard top was about 0.82 and the score around rank 1,000 was about 0.71.

In V3, Claude found [zikuanqi's public experiment log](https://github.com/zikuanqi/Novartis-Breast-Cancer-Progression-Prediction/blob/a6a8ac936eb404af2cfe9c8bc08eb9d7417e7458/reports/EXPERIMENTS.md). The [kalidenaiarys recipe](https://www.kaggle.com/code/kalidenaiarys/novartis-clinical-cox-the-0-80-lb-experiment?scriptVersionId=388319191) that zikuanqi later reran to a public 0.73 was already public, but the rerun result entered the log only after V3 had frozen; Claude adapted other public components and did not rerun that recipe itself.

Our six public scores, 0.66–0.70, sat below that 0.73 reference and below the roughly 0.71 recorded around rank 1,000. This was a three-round comparison record; although the V3 prompts set explicit public-score targets (Section 1.2), there was no repeated submission probing to tune weights. Public scores cover only about 35% of the hidden test at two decimals ([Figure 3B](#figure-3)).

## 3. What each route did

### 3.1 Claude

Claude began with 89 features, chosen by group from the Deep Research priors before modelling ([Table 2](#table-2)), and an equal-weight, within-domain rank fusion of [ridge](https://doi.org/10.1080/00401706.1970.10488634) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), depth-2 [CatBoost](https://arxiv.org/abs/1706.09516) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), and [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1) fitted to martingale residuals. It evaluated [TabPFN v2](https://pubmed.ncbi.nlm.nih.gov/39780007/) but did not adopt it: the estimated gain was about 0.001, below its preset 0.003 threshold for the added deployment cost.

In V2 it pruned the panel from 89 to 58 features, removed [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1), and combined early-weighted [ridge](https://doi.org/10.1080/00401706.1970.10488634) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), [CatBoost](https://arxiv.org/abs/1706.09516) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x), and [XGBoost](https://arxiv.org/abs/1603.02754) [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x). Monotonic constraints were applied only inside the [XGBoost](https://arxiv.org/abs/1603.02754) member. They covered variables such as [ECOG](https://ecog-acrin.org/resources/ecog-performance-status/), grade, metastatic-site count, and anonymized site and receptor indicators. One variable sometimes described as treatment-line count was only a proxy based on a prior-medication setting code; it did not actually count lines of therapy.

Some of these choices were suggested by the prompts rather than originating with the agent: the V2 prompt already told Claude to favor trial-domain robustness, and the V3 prompt raised pruning as a possible cause of the V2 dip before Claude restored the wider panels.

V3 moved back to wider, domain-specific ensembles. Several V3 components were adapted from public notebooks by [prvsiyan](https://www.kaggle.com/code/prvsiyan/breasts-and-hope?scriptVersionId=386321390) (2026) and [caoyupeng](https://www.kaggle.com/code/caoyupeng/novartis-bc-v1-probit-ensemble?scriptVersionId=384387257) (2026), with additional design references to other public work (upstream [MIT](https://opensource.org/license/mit) and [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) material, with modification notices). Specifically, the V3 `WidePanel` was rewritten from [kalidenaiarys's “Clinical Cox + Domain Ranks” notebook](https://www.kaggle.com/code/kalidenaiarys/novartis-clinical-cox-the-0-80-lb-experiment?scriptVersionId=384311639) (public leaderboard 0.71), reusing its published hyperparameters and fusion weights, and `Horizons` was rewritten from [goodpjw2008's two-study blend notebook](https://www.kaggle.com/code/goodpjw2008/novartis-bc-day-99-no-test-row-fits-lb-0-74?scriptVersionId=385005605) (0.71), as recorded in the Claude route repository's `THIRD_PARTY_NOTICES.md` (commit `8f14983`). The upstream MIT and Apache-2.0 license information is quoted via [zikuanqi's mirror repository](https://github.com/zikuanqi/Novartis-Breast-Cancer-Progression-Prediction/tree/a6a8ac936eb404af2cfe9c8bc08eb9d7417e7458). The V3 score therefore should not be read as a purely original design. For the trial domain it combined a pairwise kernel model, [CatBoost](https://arxiv.org/abs/1706.09516) AFT, the V1 fusion, a 207-column wide panel, and a fixed literature-based score. For the registry domain it used the pairwise kernel, [CatBoost](https://arxiv.org/abs/1706.09516) AFT, and horizon classifiers. Earlier clinical features and the V2 constraints applied to both domains; the V1 blend, the 207-column wide panel, and the fixed literature score were used for the trial domain only.

The costs were time and a V2 public-score dip from 0.70 to 0.69. The record does not show that pruning caused that dip: panel, model family, constraints, and weights changed together.

### 3.2 Codex

Codex emphasized continuous time features and engineering checks. Unlike Claude's prior-fixed 89-feature panel, Codex selected its features by nested-group ablation under repeated cross-validation ([Table 2](#table-2)). Here too the prompt suggested part of the direction: the V2 brief named the masking fix (masking questionnaire/safety fields to simulate trial-like recording) and the recency features, while Codex itself found that the earlier masking step had not changed any selected model input. V2 added exponential recency-decay summaries for prior medication, radiotherapy, and surgery timing, and folded same-day records within the Day-99 window. Its six-model rank fusion was weighted **2:2:1:1:1:1**, not a simple average: two interval [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x) models carried the largest weights, followed by pairwise logistic regression, a third interval [Cox](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x) model, and two [ExtraTrees](https://doi.org/10.1007/s10994-006-6226-1) members. Linear members therefore carried most of the weight.

It also built simulated study-shift stress tests, then added stronger pressure scenarios. Those proxies were derived from registry patients; they were not measurements on hidden trial patients.

In V3 Codex used separate domain recipes and removed tree members from the submitted design. It discarded a fixed literature hazard-ratio offset after that offset hurt local development estimates, while retaining literature-inspired grouping, history, and timing features. Its reported local estimate rose to 0.661, while its public score fell to 0.66. The record cannot assign that public movement to a particular domain or design choice.

### 3.3 Side-by-side comparison

Design choices and costs differ by route ([Table 2](#table-2)).

| Dimension | Claude | Codex |
|---|---|---|
| Feature selection and width | Prior-fixed 89 → 58 → wider domain-specific panels | Nested-group ablation; continuous recency-decay and timing features |
| Models | Cox/tree fusion; monotonic constraints in one V2 member | Weighted six-model rank fusion in V2, 2:2:1:1:1:1; tree members removed in V3 |
| Validation | Repeated [five-fold](https://scikit-learn.org/stable/modules/cross_validation.html) local estimates and simulated trial-like subsets | Repeated [five-fold](https://scikit-learn.org/stable/modules/cross_validation.html) local estimates and simulated shift stress tests |
| Priors | Clinical directions encoded in selected members; in V3, the V1 blend, the 207-column wide panel, and the fixed literature score were used for the trial domain only | Literature-inspired features retained; fixed hazard-ratio offset rejected on local evidence |
| Main cost in this record | Slower; V2 public score dipped after several simultaneous changes | Local estimate rose while public score ended lower |

**Table 2.** Design choices and costs by route.
{:#table-2}
{:.note}

### 3.4 Common ground

The first two rounds shared a broad skeleton: Day-99 aggregation plus Cox/tree rank fusion. By V3, both routes used domain-specific recipes. Both selected versions primarily with local validation, received their own historical public feedback between rounds, and made explicit trade-offs for the unseen trial domain. The most interesting difference was not the basic skeleton; it was how each route handled the unseen domain — how much feature width, prior structure, and local-score performance it was willing to trade for transfer that local validation could not measure. That describes the choices, not a proven cause of the public-score gap.

## 4. Observations

**Local and public trajectories diverged.** Both routes improved their reported local registry estimates across V1–V3, while public scores were flat to slightly down ([Figure 6](#figure-6)). Net across the three rounds, public display scores ended flat for Claude (0.70 → 0.70) and lower for Codex (0.67 → 0.66); the path was not monotone for Claude, whose local and public scores both rose from V2 to V3. With three sequential versions per route, that is an observation about this record, not a general law about [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html), and it establishes no universal saturation level for the registry domain.

**Transfer choices deserve explicit budget.** When half the score comes from a domain absent from training, feature width and prior direction are decisions, not leftovers after local tuning. Both routes eventually made those decisions explicitly. Whether either set of choices helped on hidden trial patients remains unknown from the public totals.

**Slower did not mean lower public score here.** Claude's recorded build windows were 2.8–6.4 times Codex's, and its public display score was higher in each of the three rounds. The time figures exclude some work and reflect different evaluation scope, so this is not a clean speed-versus-quality estimate.

**The interesting difference was margin outside the metric.** The routes shared a recognizable survival-modeling skeleton. They differed in how they traded local performance, feature width, prior structure, and engineering iteration for a domain local validation could not measure. That trade-off, rather than model family alone, is the useful comparison — as a description of choices, not evidence that it caused the public-score difference, whose source Section 5 could not identify.

## 5. Possible explanations for the public-score gap

Two gaps need explaining. The first is between the routes: Claude's public score was 0.02–0.04 above Codex's in every round, while their local estimates were close. The second is between both routes and the public reference scores: our best, 0.70, sat below the 0.73 community recipe and far below the roughly 0.82 leaderboard top (Section 2.3). This section explores what could account for each gap, and what the available evidence cannot distinguish.

### 5.1 The gap between the routes

**A hypothetical domain split.**

One possible explanation is that the public-score gap arose mainly in the unseen trial domain. The available totals cannot establish that. If the public registry score were equal to each route's local estimate, the implied trial score would be approximately

`C(trial) ≈ 2 × public LB − C(registry, local)`.

Under that assumption, the implied values are about 0.74–0.76 for Claude and 0.66–0.70 for Codex ([Table 3](#table-3)).

| Round | Claude implied trial | Codex implied trial |
|---|---:|---:|
| V1 | 0.76 | 0.70 |
| V2 | 0.74 | 0.69 |
| V3 | 0.74 | 0.66 |

**Table 3.** Implied trial scores if the public registry score equalled the local estimate. Local values are the same-fold replay estimates in Figure 6 (Claude 0.640, 0.645, 0.659; Codex 0.645, 0.650, 0.661).
{:#table-3}
{:.note}

*Note.* Display rounding and any local-to-public registry difference move these values directly.
{:.note}

The same public total can be produced by many domain splits. For V3, ignoring display rounding, the two domain differences must sum to about 0.08. That could be 0.08 in the trial domain and 0 in the registry domain, 0.04 in each, or another combination. Substituting local [cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) for the unknown public registry score and then using the derived trial value to explain the total would be circular.

External public work is directionally interesting but not independent proof for these six submissions. In [zikuanqi's experiment log](https://github.com/zikuanqi/Novartis-Breast-Cancer-Progression-Prediction/blob/a6a8ac936eb404af2cfe9c8bc08eb9d7417e7458/reports/EXPERIMENTS.md), a wide panel performed poorly in a local registry experiment while a probe-based calculation suggested much stronger trial-domain performance. That example shows why transfer deserves attention; it does not identify the source of our gap.

**Why local validation cannot settle it.** Local folds contain only registry patients, so they cannot directly estimate trial-domain ranking. Both routes nevertheless made transfer choices. Claude restored wider panels and added a fixed literature vote for the trial domain. Codex accepted a trial-domain recipe that was slightly worse on one local eligible-patient proxy in order to reduce dependence on questionnaire and safety fields. Neither choice can be scored on the hidden domain from the totals alone.

**Other explanations.**

Public-leaderboard sampling and display rounding may contribute. Each route has only three public observations, and the versions are sequential rather than independent repetitions. In a local simulation, Claude resampled its fixed V1 out-of-fold predictions 4,000 times, using registry patients to construct both proxy domain groups; the resulting standard deviation for that one Claude V1 score was about 0.025. That is not a standard error for the Claude–Codex difference, and it does not justify saying the observed gaps are either inside or outside noise.

Prompt asymmetry may also matter. The routes received different readable materials and diagnostic prompts, including different hints in V2 and different questions in V3. External-information exposure differed as well: the shared background report contained competitor experience, Claude had the V2 repository exception, and V3 opened public research. Local validation protocols differed in repetition, stratification, aggregation, and simulated-domain definitions.

Finally, several design elements changed at once in each round. Feature width, model family, constraints, fusion weights, and domain routing cannot be separated with three sequential versions per route.

### 5.2 The gap to the public reference scores

Our best public score, 0.70, sat below the 0.73 rerun of the kalidenaiarys recipe (Section 2.3). That gap has a mundane explanation: the recipe is the product of many public notebooks and repeated leaderboard feedback — study-type routing, a wide clinical panel, pretrained-model fusion, and repeated leaderboard-informed iteration — while our routes had three rounds, no probing, and no access to that recipe until V3. It is a gap in accumulated competition engineering, not evidence about the two models' ceiling on this task.

The leaderboard top, about 0.82 at V1 submission, deserves more caution. A public score that far above every reproducible public recipe should not be read at face value: the public subset is only about 35% of the test patients, and repeated submissions can overfit it — probing submissions can even reverse-engineer public-split structure, as [one public 0.80 experiment](https://www.kaggle.com/code/ukiyois/lb-0-80-by-reading-the-leaderboard-overfit/notebook?scriptVersionId=389553082) on this competition demonstrated — its author's own simulated private expectation was only about 0.67. Whether the top score reflects a genuinely stronger model or public-split overfitting cannot be known until the private leaderboard is revealed; the two need not agree.

### 5.3 Evidence that could distinguish explanations

Independent domain-level scores would distinguish the domain-split explanations. Additional specially designed submissions could constrain particular public-domain values, but they would consume submission allowance and still would not recover exact hidden-domain truth for the earlier six versions. The final private leaderboard can compare only the selected final submissions — at most two — so it cannot automatically replay all three same-round comparisons; for whichever submissions are selected, it can show whether the overall ordering persists on the remaining test subset, but by itself it still will not split the difference by domain.

## 6. Limitations

**Few, rounded public observations.** Each route has three public display scores, shown to two decimals, from about 35% of the hidden test set. The versions share patients, prompts, and historical decisions; they are not independent repetitions, and I have no paired uncertainty estimate for the Claude–Codex difference (Section 5.1).

**Domain scores were not measured.** The trial values in [Table 3](#table-3) are arithmetic scenarios based on replacing unknown public registry performance with local estimates. They are not domain measurements and cannot locate the source of the public gap.

**Local protocols differed.** Claude averaged scores across five repetitions of [five-fold cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html); Codex used three repetitions and scored pooled out-of-fold rankings within each repetition. Stratification, seeds, and simulated-domain definitions also differed, and the originally reported local estimates used different seed or fold sets across rounds, which is why [Figure 6](#figure-6) uses matched-fold replay values. Local scores support within-route trajectory descriptions, not a precise cross-route ranking of registry-domain ability.

**Prompts and external exposure differed.** The ten prompts were written and dispatched by Grok Bot and were not identical. V1 mutual blinding was intended but unevenly enforced — explicit for Codex, not written into Claude's prompt, which could read the whole project directory — with no evidence of leakage and no complete access logs; both routes were explicitly barred from each other's work from V2 onward. Readable materials, hints, and diagnostic questions differed by route and round. The shared background report already contained competitor experience; Claude read a public competition repository during V2 diagnosis; V3 opened external research. V1–V2 therefore should not be called purely isolated modeling, and V3 was not blind to public information — including adapted public code on the Claude route — although the routes were barred from each other's work.

**The background report had blind spots.** The shared Deep Research report missed some public competitor work available at the time. Related material surfaced during V3. A shared starting document improves common ground; it does not guarantee complete or symmetric information once prompts and follow-up research differ.

**Time and cost were incompletely measured.** Recorded build windows exclude some diagnosis and EDA work. Human time, model calls, token use, compute, and tool permissions were not matched or fully logged. Speed comparisons therefore describe recorded development windows only.

## 7. Summary

**What was recorded.** Two coding-agent routes each developed three versions for the same two-domain [Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/) competition under intended mutual blinding, unevenly enforced in V1 and explicit for both routes from V2 onward, with no evidence of leakage. Their prompts, external-information exposure, validation protocols, and development times were recorded rather than assumed identical.

**Close scores, no general verdict.** Claude took longer in the recorded build windows — 2.8–6.4 times Codex, depending on round — and its public display score was higher by 0.03, 0.02, and 0.04. Codex was faster and close. With three sequential public observations per route, different prompts, and no measured domain split, this record does not prove which model is generally stronger or where the difference arose.

**Both built a complete pipeline within a day.** Both routes completed three version developments within one day and reached public scores of 0.66–0.70, below the roughly 0.71 recorded around rank 1,000 and the external 0.73 reference discussed above. The practical observation is narrower than a capability ranking and covers only these two routes under these prompts: both assembled, validated, and iterated a complete competition pipeline quickly, and the most interesting remaining difference was how each handled judgment under incomplete validation — not a proven cause of the score gap.

**What I take from this.** I ran this to learn how a Kaggle competition works, and the agents were already good enough to build, validate, and iterate complete pipelines within a day. The harder limit was the competition itself: scores cap around 0.7x, which suggests some factors behind progression are not captured in the data and cannot be predicted from it. Better modelling judgment still matters, but it operates under that ceiling.

**Next.** Later rounds followed after V3; I will write those up separately.

## Appendix A. Prompts

Appendix A summarizes how the ten prompts differed — five dispatches for Claude and five for Codex, all written and dispatched by Grok Bot. The full prompt archive is not published: it contains operational instructions, private paths, and repository details, so only this asymmetry table is released ([Table A1](#table-a1)).

| Stage | Main asymmetry to disclose |
|---|---|
| V1 | Claude could read the whole project directory and received concrete model examples; Codex was limited to four background files and received more explicit isolation, testing, and rerun requirements. |
| V2 plan | Each route received its own local score context; both were told to avoid long or heavy retraining, but only Claude's prompt named [TabPFN](https://pubmed.ncbi.nlm.nih.gov/39780007/); Codex's added an explicit stop if the repository was not private. |
| V2 EDA | Similar requested analyses, but different figure-reuse, link-checking, readability, and summary requirements. |
| V2 build | Claude was asked to prioritize hidden trial-domain robustness and exclude the external-repository influence; Codex was pointed to masking, treatment timing, and the 366–730-day interval. |
| V3 build | Claude was asked to explain 0.70 → 0.69 with an explicit target to beat 0.70 and break 0.71+; Codex was asked to explain 0.67 → 0.67, why five stress tests had not translated, and to break out of 0.67 toward 0.71+. External research was open to both. |

**Table A1.** Prompt asymmetries by stage.
{:#table-a1}
{:.note}

No pair was word-for-word identical. Supplementary messages, session configuration, tool permissions, call counts, and compute budgets were not fully preserved, so the prompts alone do not guarantee exact reproduction.

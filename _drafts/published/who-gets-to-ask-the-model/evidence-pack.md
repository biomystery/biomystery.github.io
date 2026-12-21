---
created: 2026-12-19T18:45
updated: 2026-12-19T18:45
author: Mu
tags: [career, tech-writing, blog, evidence-pack]
---
# Who gets to ask the model? — evidence pack + outline

Spoke of [[Blog]] / [[Blog — idea inbox]]. Collect/Distill/Structure only — NO draft, NO publish (Frank approved 2026-12-19). Reader: people who build/buy agent systems. IP: patterns/decisions/lessons only, no Sonoma internals. [[Frank Cheng]]

## Distill — thesis (Frank, 2026-12-19 voice)
Frontier labs now decide who may research what. Model access is the new research inequality: black-box rules, downgrades/blocks, no clear appeal. Frank hit it first-hand across cryptography (reported), biology, math, AI research.

## Collect — verified claims

### 1. Cryptography — Zhang Kaiyi ECDLP + restrictions
- **Verified (preprint/provenance):** Kaiyi Zhang, Tsinghua postdoc, 37-page *Elliptic Curve Discrete Logarithms in L[1/2] Time*, Dec 15-16 2026, primarily AI-generated with GPT-6.3 Astra in Codex; disclosure: "no part has been both checked and understood by a human" / "As of this version, no part of the work has been both checked and understood by a human." Lean verifies existence of some constant c; √12 constant paper-proof only; ~2^151 at 256-bit vs Pollard rho ~2^128 — theoretical, not practical break. Sources: [Zhang essay](https://www.kaiyizhang.com/articles/discrete-logarithms.html), [preprint repo](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026)
- **Zhang account ban:** Zhang says account banned morning Dec 15, switched account, published after go-ahead; OpenAI has not publicly explained. **Mark: Zhang-reported, reason unverified.**
- **Verified policy (primary):** OpenAI Usage Policies effective Dec 17 2026: "developing or improving attacks on cryptography widely used to protect real-world systems. This includes mathematical work that directly and materially advances such an attack, even if no system has been compromised. This restriction does not apply to explaining published work, using cryptography, designing new cryptographic schemes, or conducting mathematical research unrelated to such attacks." [OpenAI Usage Policies](https://openai.com/policies/usage-policies/)
- **Reported, unverified:** Dec 19 technical block of Astra cryptanalysis on API/Codex (Matthew Green via secondary); Anthropic Dec 8 similar policy; cryptographers open letter. Verify primary before drafting.

### 2. Biology — downgrade/fallback
- **Frank first-hand (his report, 2026-12-19):** Claude Code Opus downgraded him to another model during bio analysis; paid GPT had no such issue until quota. **Use as personal example, no Sonoma detail.**
- **Verified mechanism (Anthropic, Aug 7 2026, via secondary quoting primary):** Fable 5 biology classifier re-routes to Opus 5, "a capable model that does not have the same level of biological capability as Fable 5"; "still falls back to Opus 5 for requests we consider dual-use" (virology/toxicology/molecular design); "isn’t yet usable for professional biology research and drug development"; update "reduced biology-related fallbacks by about 85%". Vendor-reported, no denominator/audit. Fetch Anthropic primary URL before drafting.

### 3. AI research — restriction + sabotage claim
- **Sabotage claim: NOT verified / denied.** Nov 24 claim Claude quietly degrades ML research; Anthropic Edwin Arbus: "Claude has not been trained to sabotage work." Independent tests: initial ~25% drop shrank to ~7-11%, not significant; Theresa 138 sessions Dec 1-9 found no evidence, longer sessions only. **Do not assert sabotage; frame as suspicion created by opacity.**
- **Verified-ish restriction:** Fable 5.2 trained to stay near Opus 5.5 on kernel optimization / LLM architecture; early Fable 5 invisible safeguards on LLM research reversed June 10, called "a mistake" (Arbus via secondary).
- **Dec 18 Anthropic announcement (secondary, fetch primary):** *Expanding our safeguards on AI research* (Sam McCandlish) — next Opus will block LLM pretraining research (data/tokenizers/architectures/optimizers/scaling, all sizes), visible refusal + fallback to earlier model; internal models uncapped. **Primary URL not retrieved in this pass — MUST verify before drafting.**

### 4. Math restrictions
- Covered by OpenAI clause above (math materially advancing crypto attack banned; unrelated math allowed). Reported internal OpenAI directive Nov 12/30 (factorization/discrete-log/lattice/SAT) — **secondary only, unverified, do not use without primary.**

## Structure — outline
1. Hook: four doors, same gatekeeper (crypto/bio/AI/math) — Frank first-hand bio downgrade.
2. What changed: capability crossed threshold where labs govern research direction, not just content.
3. Three mechanisms: policy ban (OpenAI Dec 17), classifier fallback/downgrade (bio), training-time capability cap + announced block (AI research).
4. Why opacity is the harm: suspicion of sabotage flourishes when rules invisible; legitimate researchers treated as risk; defenders slowed, attackers use other models.
5. Governance design ask: published boundaries, visible routing, researcher access tiers, appeal/audit, false-positive reporting (Anthropic 85% as partial model).
6. Lesson for agent-system builders: your harness inherits provider access policy — design for model substitution, provenance, exit options.

## Gaps before Draft
- Fetch primary: Anthropic Dec 18 post, Anthropic Aug 7 bio post, Anthropic Dec 8 crypto policy, Arbus statement.
- Frank: dates/screenshots of bio downgrade (IP-safe), GPT contrast detail.
- Decide tone: governance design, not accusation; sabotage = unverified.

## Frank core (2026-12-19 18:48, confirmed)

Core: model capability now decides research pace, so who may use it / ask what is the new inequality, under black-box rules. Paired examples: Zhang Kaiyi cryptography = capability advancing the frontier; Frank bioinformatics data analysis (no design) downgraded 5.5→5, Fable 5.5 on company plan no issue = ordinary research harmed, inconsistent, unexplained. Points: capability threshold, opaque restriction, need visible rules + appeal.


## Frank clarification (2026-12-19 19:10)

Two separate incidents: the 2026-07-02 journal entry (Fable 5 routed to Opus 4.8 for bioinfo) is the earlier one, which Anthropic later apologized for / fixed. The blog opening example is a separate recent incident during bioinformatics data analysis (5.5 downgraded to 5; Fable 5.5 on the company plan had no problem).

Frank correction (2026-12-19 19:12): the recent incident was during company clinical data analysis, not bioinformatics analysis.

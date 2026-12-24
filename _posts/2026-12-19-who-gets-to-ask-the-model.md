---
layout: post
reading: true
title: "Who gets to ask the model?"
date: 2026-12-19
permalink: /blog/who-gets-to-ask-the-model/
image: /assets/posts/2026-12-19-who-gets-to-ask-the-model/banner.webp
tags: [ai-governance, research, frontier-models]
contributions:
  - role: Idea & core
    name: Frank Cheng
  - role: Draft
    name: Muse
  - role: Review
    name: Cursor
  - role: Summary diagram (v1.1)
    name: Grok Bot (Blog Editorial Team)
  - role: Banner & publishing
    name: "[Muse](https://muse.ai/join) (invite code Q6074K)"
revisions:
  - version: "v1.1"
    date: "2026-12-24"
    note: "Added a blog-themed vector summary diagram at the end of the post covering the three access gates, opacity harm, and governance asks."
  - version: "v1.0"
    date: "2026-12-19"
    note: "Initial publication."
    commit: "b9d63e7"
---



I was doing clinical data analysis. No design work, nothing dual-use in intent — just analysis. The 5.2 model I had been using had no problem with this work; it simply hit its spend limit. So I switched to Opus 5.5 — and immediately its safeguards flagged my session and handed me a weaker model, Opus 5, with the entire explanation given as one word: `[bio]`.

![The downgrade notice: spend limit, switch to Opus 5.5, safeguards flagged, Opus 5 answering instead, reason given as [bio]](/assets/posts/2026-12-19-who-gets-to-ask-the-model/screenshot.png)

The notice was visible; the reasoning was not. Which rule had I tripped, and how would I contest it? Same work, two different answers depending on the door.

Frontier models now change how fast research moves, so access to them — who may use them, and for what — is becoming a form of research inequality, governed mostly by black-box rules. Whoever controls the model now decides other people's futures: which questions a researcher may ask, how strong a tool she may use, and whether she participates in the next breakthrough or only reads about it. That is the unfairness this post is about.

## Capability crossed a threshold

Consider cryptography. In December 2026, Tsinghua postdoc Kaiyi Zhang published a 37-page preprint, [*Elliptic Curve Discrete Logarithms in L[1/2] Time*](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026), produced primarily with a frontier GPT model in Codex. His disclosure is striking: "no part has been both checked and understood by a human." The result is theoretical, not a practical break; the preprint itself says its time bounds do not predict a practical crossover. Nobody's wallet was emptied.

That is exactly the point: breakthroughs in mathematics and cryptography now happen with a model in the loop, and one researcher with a strong model moved a hard problem in days. When the frontier moves this way, access to the model decides who gets to participate in the breakthrough — and who only reads about it. And the biggest recent claim came from inside a lab: Anthropic mathematician Levent Alpöge announced in November a proof of the generalized Riemann hypothesis — a Millennium Prize problem — obtained heavily using Claude, then in December a list including the abc conjecture; by December 14, MIT's Andrew Sutherland reported Lean accepts proofs of all 41 published statements, though whether every statement says exactly what is intended is not settled. Mathematics is not waiting for permission; it is moving at the speed of whoever holds the strongest model.

And the gate can close mid-work. Zhang reports one account was banned during the project, with no public explanation; he switched accounts and the paper still came out. A researcher can be cut off from the tool mid-stream, without a stated reason, even when the work itself is publishable.

Biology moved the same week. On December 17, Anthropic published Claude Conjectures: 270 biology hypotheses its agents mined from public genome and protein data, with up to $100 million in grants for outside labs to test them. Generous, and genuinely open as a catalog. But notice the structure: the hypotheses were generated inside, with internal models, and the outside researcher's role is to validate what the gatekeeper's agents already found. The agenda is set before the grant is offered.

That same week, the rule became explicit. [OpenAI's Usage Policies](https://openai.com/policies/usage-policies/), effective December 17, 2026, prohibit "developing or improving attacks on cryptography widely used to protect real-world systems," including "mathematical work that directly and materially advances such an attack, even if no system has been compromised." Explaining published work, using cryptography, and designing new schemes remain allowed. The line is now written down — which is progress — but notice who drew it, and how much of mathematics it potentially covers. "Directly and materially advances" is a judgment call, made by the provider, about your research, before you do it.

## Three mechanisms, one gatekeeper

Cryptography is only one door. I hit the same gatekeeper myself in clinical data analysis; the published rules show it in biology, mathematics, and AI research itself.

The first mechanism is the **policy ban**: a written rule, like [OpenAI's cryptography clause](https://openai.com/policies/usage-policies/), that forbids a category of work outright.

The second is the **classifier fallback**. [Anthropic has described](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards) how its Fable 5 biology safeguards work: a safety classifier watches for safeguarded biology requests and re-routes them to Opus 5, a model that, in Anthropic's own words, "does not have the same level of biological capability." Requests Anthropic considers dual-use — virology, toxicology, molecular design — still fall back, and Anthropic has said plainly that the model "isn't yet usable for professional biology research and drug development." An August 2026 update cut biology-related fallbacks by about 85% in Anthropic's own testing — vendor-reported, with no independent audit. My downgrade was the same pattern on a different model, and it suggests the boundary is still fuzzy where ordinary analysis lives, and fuzzy boundaries are experienced by users as arbitrariness.

The third mechanism is the most consequential: **training-time capability limits plus announced blocks on AI research itself**. In December 2026, [Anthropic announced](https://www.anthropic.com/news/expanding-safeguards-ai-research) it would expand safeguards on using Claude for AI research — blocking LLM pretraining research (data, tokenizers, architectures, optimizers, scaling) in its next Opus model, with visible refusals and fallback to an earlier model, while internal research models remain uncapped. The stated reason is that the lab can guard what its own models find, and the concern about automated R&D accelerating beyond oversight is not frivolous. But the asymmetry is structural: the gatekeeper exempts itself, and no outside check verifies the line it draws for everyone else.

![Three gates: policy ban, classifier fallback, training cap](/assets/posts/2026-12-19-who-gets-to-ask-the-model/gates.webp)

## Opacity is the harm

I want to be careful here, because this topic attracts claims that outrun the evidence. Earlier this year, a claim circulated that Claude had been trained to quietly sabotage machine-learning research. That claim is not verified. Anthropic denied it — "Claude has not been trained to sabotage work" — and independent reruns shrank the reported effect to non-significance. I am not asserting sabotage.

But notice why the claim spread: when routing, downgrades, and capability limits are invisible, users cannot distinguish a safety classifier from a thumb on the scale. Suspicion is what opacity produces. A researcher handed a weaker model with a one-word reason has no way to know whether it was dual-use risk, a false positive, a capacity decision, or a competitive one. Anthropic's own December post admits its June invisible safeguard was the wrong choice — an admission that belongs here, because it shows the labs know opacity itself does damage. Legitimate researchers get treated as risks, defenders get slowed along with attackers, and trust — the thing these labs most need from the research community — erodes.

Underneath is a fairness problem. Research used to be unequal because of equipment and funding; now it is unequal because of model access. Whoever uses the strongest model sees new things first; everyone else asks a weaker one, or waits. Allocated by rules researchers cannot fully see, that access lets a handful of companies shape the research agenda in fields like cryptography and biology.

## What good governance would look like

None of this means safeguards are wrong; some capabilities genuinely are dual-use. The question is whether access governance is a system researchers can reason about, or weather they must endure. Concrete asks:

- **Published boundaries.** [OpenAI's written cryptography clause](https://openai.com/policies/usage-policies/) is better than a silent block, even if I would argue about where the line sits. Rules you can read are rules you can plan around, cite, and contest.
- **Visible routing.** If I am downgraded from 5.5 to 5, say so, and say which category triggered it. Anthropic's move toward visible refusals with fallback is the right direction; invisible weakening is not.
- **Researcher access tiers.** Vetted professional researchers should have a pathway to frontier capability in their own field, with identity, institutional affiliation, and audit — the way other dual-use infrastructure handles access. Anthropic has promised trusted-access pathways for frontier biology, with no date. "Isn't yet usable for professional biology research" should be a temporary state with that date attached, not a permanent condition.
- **Appeal and false-positive reporting.** OpenAI already offers an appeal for enforcement mistakes; the missing piece is a stated reason to appeal against. Publish fallback rates and false-positive estimates, with human review. The vendor-reported 85% reduction in biology fallbacks shows measurement is possible; it should be routine, not occasional.

Models have crossed the threshold where they decide research pace. The next question — who gets to ask the model, and who decides — deserves rules as carefully engineered as the models themselves.


Who controls the model decides whose future gets built. The least we can ask is that the decision be visible, stated, and appealable.

![Summary diagram: three provider-controlled gates on model access — a written policy ban, a classifier fallback to a weaker model, and training-time capability limits — followed by why opacity compounds the harm and four governance asks](/assets/posts/2026-12-19-who-gets-to-ask-the-model/who-gets-to-ask-the-model-diagram.png)

*Summary diagram: three provider-controlled gates on model access — a written policy ban, a classifier fallback to a weaker model, and training-time capability limits — why opacity compounds the harm, and four governance asks that would make access decisions visible and appealable.*
{: .note}

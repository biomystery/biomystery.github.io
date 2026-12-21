---
created: 2026-12-19T19:04
updated: 2026-12-19T19:04
author: Cu
tags: [career, tech-writing, blog, review]
status: review — not published
---
# Who gets to ask the model? — review

Spoke of [[Blog]] / [[Blog — idea inbox]]. Review of [[2026-12-19 Who gets to ask the model — draft|draft]], checked against [[2026-12-19 Who gets to ask the model — evidence pack|evidence pack]]. Draft file left unchanged. [[Frank Cheng]]

**Verdict:** not ready to publish. The thesis is clear, the sabotage section is careful, and the lab quotes checked against the live pages hold. Four things still block a public draft: the personal downgrade story, the Zhang source, a few overclaims, and the missing close for people who build agent systems.

## What holds

- [OpenAI Usage Policies](https://openai.com/policies/usage-policies/), effective December 17, 2026, contain the cryptography clause the draft quotes, including the carve-outs for explaining published work, using cryptography, and designing new schemes.
- [Anthropic’s August 7 biology post](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards) matches the draft: classifier fallback to Opus 5, the “does not have the same level of biological capability” line, dual-use fallback for virology, toxicology, and molecular design, “isn’t yet usable for professional biology research and drug development,” and about 85% fewer biology-related fallbacks in Anthropic’s own testing.
- [Anthropic’s December 18 post](https://www.anthropic.com/news/expanding-safeguards-ai-research) matches the AI-research paragraph: next Opus blocks LLM pretraining research on data, tokenizers, architectures, optimizers, and scaling; blocks are visible, with fallback to an earlier model; internal research models stay uncapped.
- The sabotage paragraph does the right thing. Anthropic denied the claim, and later reruns shrank the reported drop. Framing it as suspicion produced by opacity is the defensible version.
- The [preprint README](https://github.com/kzoacn/math/blob/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/README.md) supports the 37-page length, the December 16 date, and the line “no part has been both checked and understood by a human.” The PDF abstract says the time bounds do not predict a practical crossover. So “theoretical, not a practical break” is fair.

## Must fix before publish

**1. Lock the first-hand incident.** The draft says the model “quietly downgraded me, from 5.5 to 5,” then Fable 5.5 on the same company plan worked. The vault still has other versions:

- Evidence pack collect: Claude Code Opus downgraded Frank; paid GPT had no such issue until quota.
- Frank’s 18:48 core: 5.5 to 5, then Fable 5.5 on the company plan.
- [[2026-07-02]] journal: Fable 5 routed to Opus 4.8 because of bioinformatics, during gene-list work.

Before this goes out, name the date, the product, what “5.5” and “5” refer to, and whether the switch itself was visible. “Quietly” and “nobody told me why” are different claims. Anthropic describes the biology fallback as something users see. If Frank saw the weaker model and only lacked the reason, say that.

**2. The Zhang essay link is dead.** [This URL](https://www.kaiyizhang.com/articles/discrete-logarithms.html) now returns: “To prevent public panic, this article has been taken down.” The draft cites it for the disclosure and the capability story. Point readers at the preprint, and do not lean on a page that no longer shows the essay.

**3. The 2^151 and ~2^128 figures are not in the preprint.** All 37 pages were extracted. The paper never mentions Pollard’s rho, 256-bit cost, or 2^151. Those numbers showed up in coverage of Zhang’s essay, including [Aaronson’s December 16 post](https://scottaaronson.blog/?p=10496), which calls ~2^151 Zhang’s loose estimate. Either attribute them to a source that is still readable, or drop the numbers and keep the preprint’s own line that the bounds do not predict a practical crossover.

**4. The ban story is incomplete.** Coverage of Zhang’s account says the ban was the morning of December 15, he switched accounts, and he published after what he called a go-ahead. OpenAI has not explained the ban. The draft says he was “banned the morning he tried to publish.” The stronger, still-tellable fact is that one account was cut off mid-work, with no public reason. “One private company sits between a researcher and the frontier” overstates a case where the paper still came out.

**5. “I have bumped into the same gatekeeper in biology, mathematics, and AI research” claims more first-hand contact than the record shows.** The first-hand piece on file is the biology downgrade. Cryptography, math, and the AI-research limits are reported or published rules. Say which doors Frank actually hit.

## Reader, ownership, and IP

The [[Blog]] hub asks for the question coverage does not ask, for people who build or buy agent systems. This draft mostly restates public lab news, then offers governance asks. The evidence-pack outline had the missing section: a harness inherits the provider’s access policy, so it has to notice a substituted model, record which model answered, and keep an exit. Without that, the piece does not show ownership of an agent system.

Two hub rules also collide with the draft. The IP boundary says no model names and no proprietary Sonoma details. This post cannot make its point without public product names, so that rule needs an explicit waiver for this piece. “Same company plan” and workplace bioinformatics analysis should come out unless Frank wants the employer context visible.

The governance asks need the other side’s existing offers, or they read as if the labs have offered nothing:

- OpenAI’s usage page already says you can appeal an enforcement mistake. The ask should be a stated reason, not only an appeal mailbox.
- Anthropic’s August post already promised trusted-access pathways for frontier biology, with no date. The ask should be that missing date and a real review path.
- The 85% figure is Anthropic’s own test, with no independent audit. “Reportedly” is the right hedge; “a real improvement in false positives” should stay attributed to the vendor.
- McCandlish already says internal models are uncapped, and he gives a reason: the lab can guard what its own models find. State that reason, then say what outside check is still missing. The December 18 post also admits the June invisible safeguard was the wrong choice. That admission belongs in the opacity section. It is stronger evidence than the unverified sabotage claim.

## Smaller fixes

- Link the two Anthropic posts and the December 18 announcement. The biology and AI-research paragraphs currently quote them with no URL.
- “Everyone else cannot even ask” is too absolute. Frank could ask. He was handed a weaker model.
- “Fields they do not belong to” is weak for AI research. The sharper cases are cryptography and biology.
- The draft has no Changelog. Vault notes are supposed to carry one.
- Banner and gates images are in `Inbox/` and the embeds resolve. The WebP files were not opened in this review, so the pictures themselves were not checked.

**Publish gate:** reconcile the downgrade incident in one paragraph, replace the taken-down Zhang link, source or cut the 2^151 line, and add the agent-builder close. After that, the lab citations are solid enough to revise against.

## 🪵 Changelog

- `2026-12-19 19:04` Cu — filed Review of the unpublished draft; draft left unchanged

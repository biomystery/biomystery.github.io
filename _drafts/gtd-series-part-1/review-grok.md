---
author: Grok
date: 2026-12-21
target: _drafts/gtd-series-part-1/draft.md
---

# Review — GTD series Part 1 draft

*Reviewer: Grok · 2026-12-21 · Reviewed: `_drafts/gtd-series-part-1/draft.md` and `_drafts/gtd-series-part-1/evidence-pack.md`*

## Overall assessment

This draft has a strong thesis and title: *"Your agents keep the book. You should be able to read it."* The central metaphor — every agent keeps an implicit book of what you owe, and you should be able to open and read it — carries the whole piece. The **"human judgment + AI bookkeeping"** split is clear and is the right thing to sell. Reframing classic GTD's Waiting For as **Sent** (handed off: calendared, assigned, or waiting on a reply, and out of your attention until due) is a sharp, original touch. The post is also refreshingly honest that cross-platform (Part 2) is planned, not built — *"I will write it when it is real, not before."*

The fixes below are mostly mechanical before-publish cleanup, plus one content upgrade that would make the piece much more convincing.

## 1. Must-fix blockers before publishing

1. **Wrong link for Muse.** `[Muse](https://muse.ai)` appears **6 times**. `muse.ai` is a video hosting/search platform, not the Muse personal agent this post describes. Readers who click it land on the wrong product. Replace with the correct public URL for Muse, or — if there is no public page — drop the hyperlink and keep the plain name.
2. **Leftover Chinese drafting glosses in English prose.**
   - `1. **How does it persist?** （持续化）`
   - `2. **How is it made visible?** （显示出来）`
   
   Item 3 has no gloss, which makes the leftovers even more conspicuous. Remove both.
3. **Obsidian image embeds won't render on Jekyll.** `![[gtd-part1-banner.png]]` (front matter), `![[gtd-part1-fig1-fragmented-books.png]]`, `![[gtd-part1-fig3-board-mock.png]]`, and `![[gtd-part1-fig2-architecture.png]]` are Obsidian wikilink syntax. Convert them to standard Markdown/Jekyll image paths (e.g. `![...](/assets/...)` or whatever path convention the published posts use), and move the images out of `_drafts/` as needed. The front-matter `banner:` line also carries a parenthetical note `"(front-matter only when published)"` that should be resolved at publish time.

## 2. Repo and factual alignment

1. **Public repo README is out of sync with the draft.** `evidence-pack.md` notes that the Features section of the public `yet-another-gtd-in-muse` README still lists the old names (`Next Actions / Waiting For / Someday-Maybe`), while the draft presents the new six lists (`Inbox / Doing / Sent / Delayed / Done / Archive`). The evidence pack says *"draft discloses this lag"*, but the draft text does **not** actually mention it — so a reader who follows the repo link will see a different set of lists than the article describes. Sync the README to the six-list names before publishing, and re-check that the [live demo](https://lolipopai.github.io/yet-another-gtd-in-muse/) shows the same six-list UI (the evidence pack also says the demo was not re-fetched on 2026-12-20).
2. **OpenAI "dots" claim needs a time qualifier and a better source.** The draft says dots have *"no public API and no place to install a custom dashboard."* The evidence pack flags that OpenAI's primary pages were not fetched and that "no public API" rests on secondary coverage. Add a time qualifier (e.g. *"as of late 2026"*), link a more specific source (the OpenAI dots page rather than the `openai.com` homepage, if it exists), or soften the claim.

## 3. Highest-leverage content upgrade: one anonymized, concrete walkthrough

The draft is conceptually crisp but slightly abstract. The only concrete interaction is one line: *"the class moved to next Saturday."* `evidence-pack.md` also notes that the old draft's personal-example placeholder was replaced by the mock-data figure and *"no personal example invented"* — so this gap is known.

Suggestion: add a **4–5 line anonymized end-to-end example**, for instance:

1. An email or calendar item arrives (e.g. a school event is rescheduled).
2. The daily refresh picks it up, files it (e.g. into **Sent**), and writes a 2–3 line append-only timeline entry with the reason.
3. The user later moves the item manually (e.g. back into **Doing**).
4. The next day's refresh respects the human placement and does not move it back — and writes nothing if nothing changed.

Quoting a short, redacted timeline snippet would make the three design choices (per-item timeline, daily refresh, human placements win) tangible, and turn the post from a methodology piece into an account of a system that is actually running.

## 4. Structure and tightening

1. **Repetition between Section 1 and the "Why GTD" section.** Section 1 ends with *"a system you cannot trust sends everything back into your head — the exact failure GTD was designed to prevent."* The "Why GTD, and why an agent changes it" section says *"once you stop trusting them you are holding everything in your head again."* Same point twice; keep the fuller version (the upkeep-rot chain in "Why GTD" is stronger) and trim the earlier one to a pointer, or vice versa.
2. **Set Part 1 vs. Part 2 expectations in the intro.** The intro poses three questions; question 3 (cross-platform) is the most intriguing, but Part 1 only answers the first two. Say so up front — e.g. *"Part 1 answers persistence and visibility inside one agent; Part 2 takes on cross-platform."* The current sentence *"Cross-platform is next, honestly not done yet — that is Part 2"* already hints at this; making the mapping to questions 1–3 explicit would manage expectations better.

## 5. Minor polish

- **Over-linking.** `Muse` and `GTD` are each linked 6 times. Link each on first mention only.
- **Wikipedia link on "personal agent".** `[personal agent](https://en.wikipedia.org/wiki/Intelligent_agent)` reads textbook-like; drop the link (and the repeat in Section 1).

## Suggested order of work

1. Fix the three blockers (Muse link, Chinese glosses, image embeds).
2. Sync the `yet-another-gtd-in-muse` README and re-verify the live demo; qualify the OpenAI dots claim.
3. Add the anonymized walkthrough.
4. Tighten the repetition and intro framing.
5. Clean up links.

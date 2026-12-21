---
author: Claude
date: 2026-12-21
target: _drafts/gtd-series-part-1/draft.md
---

# Review — GTD series Part 1: "Your agents keep the book. You should be able to read it."

*Reviewer: Claude · 2026-12-21 · Read: `draft.md`, `evidence-pack.md`, the three figures, the repo `README.md` publishing conventions, and the last published post (`_posts/2026-12-19-who-gets-to-ask-the-model.md`) for format. I formed this view before reading `review-grok.md`; where I agree or disagree with it, I say so at the end.*

## Overall assessment

**Verdict: close, but not ready to publish.** The core idea works. "Every agent keeps its own book" is a strong, original metaphor, and the three questions (persist / visible / cross-platform) give the post a clear backbone. The **Sent** list ("if it is scheduled or someone else's move, it should not occupy your mind") is the most quotable idea in the piece. The "human judgment plus AI maintenance" mapping onto the five GTD steps is the right argument for this audience, and the honesty about Part 2 ("I will write it when it is real, not before") earns trust.

There are three kinds of problems:

1. **Publishing mechanics.** The draft is still in Obsidian format, so Jekyll won't render the images, and the front matter is missing required fields.
2. **One likely wrong link and some unverified claims.** The Muse URL, OpenAI dots, and a figure label that contradicts the text.
3. **An argument gap.** The post says the board answers the three questions, but by its own "Honest limits" section it fully answers only one of them (visibility). The post would be stronger if it said that outright.

## 1. Must-fix before publishing

**1.1 Check the Muse link: `muse.ai` very likely points to the wrong product.** `[Muse](https://muse.ai)` appears on lines 12, 20, 33, 71, and 77 (several times on line 77). As far as I know, `muse.ai` is a video-hosting service, not the personal agent described here. The evidence pack never verifies this URL: every Muse row cites internal docs or first-hand use. Confirm the correct public URL, or remove the link and keep the plain name. A wrong link on the product the whole post is about is the most damaging error a reader could hit.

**1.2 Remove the Chinese drafting glosses.** Lines 16–17: `**How does it persist?** （持续化）` and `**How is it made visible?** （显示出来）`. They read as leftover notes. Item 3 has no gloss, which makes them stand out more. Also, the standard term for persistence is 持久化, not 持续化, so if any gloss is kept on purpose, fix it.

**1.3 Convert from Obsidian to this repo's Jekyll conventions** (per `README.md` and the 2026-12-19 post):
- Front matter needs `layout: post`, `title`, `date`, `permalink: /blog/<slug>/`, `image:`, and `tags:`. Remove `created`, `status`, and `series` (or keep `series` only if the layout uses it). Line 5, `banner: ![[gtd-part1-banner.png]] (front-matter only when published)`, becomes `image: /assets/posts/<YYYY-MM-DD-slug>/banner.webp`.
- The `![[...]]` embeds on lines 26, 47, and 52 must become `![alt text](/assets/posts/<YYYY-MM-DD-slug>/fig.webp)`, with real alt text. The current captions would work well as alt text.
- Assets go in `assets/posts/<same-name-as-post>/`. The last post used `.webp` for its banner and figures; these are `.png`. Convert them, or at least be consistent.
- The draft repeats the H1 title (line 8). The published post has no H1 in the body because the layout renders `title:`, so drop the H1 to avoid a duplicate title. Commit `538d3aa`, "Fix duplicate banner", suggests this kind of duplication has bitten before.

**1.4 Fix the README / evidence-pack mismatch on list names.** Evidence-pack row 19 says the repo README "Features section still lists old names (Next Actions / Waiting For / Someday-Maybe) — **draft discloses this lag**." The draft does not disclose it anywhere. Either update the repo README to the six-list names before publishing (preferred, because readers will click through from "Try it"), or add one sentence to the draft. Also re-check that the live demo (flag 2 in the evidence pack, not re-fetched) shows Inbox / Doing / Sent / Delayed / Done / Archive.

**1.5 Fig. 2 contradicts the text about OpenAI dots.** The architecture figure labels the dot box **"OpenAI dot — via MCP only"** and draws an arrow into the ledger. The text (line 35) says dots have "no public API and no place to install a custom dashboard," and the evidence pack has no row supporting MCP connectivity for dots. Either source the MCP claim or relabel the box (e.g. "OpenAI dot — no integration path yet", drawn dashed). Line 35 also links `[dots](https://openai.com/)` to the homepage. Link the actual dots page, or drop the link and add "as of December 2026". The evidence pack admits the primary source was never opened.

## 2. Factual and repo consistency

| Draft text | Issue | Suggested fix |
|---|---|---|
| "Engage from a short list. **Doing stays short and honest** because someone — the agent — keeps it that way" (l.65) | Evidence-pack row 22 records the author's real board on 2026-12-20 as **Doing 32**. The counts are rightly withheld, but the claim is contradicted by the author's own data. A careful reader who later sees a screenshot would notice. | Soften to "Doing stays honest — current, with a next action on each item" or acknowledge it: "short is the goal; honest is what the agent guarantees." |
| "in daily use since December 2026" (l.39) | The post is dated December 2026, so this sounds like "since this month" and undersells the work. The demo was verified Dec 10, and the earlier draft is dated Dec 12. | "in daily use since early December" or "for about three weeks of daily use". A duration is more persuasive than a month. |
| "Silence means nothing changed, so the board never quietly goes stale" (l.50) | The logic doesn't follow. Writing nothing when nothing changed prevents *noise*, not staleness. What prevents staleness is the daily reconciliation itself. | "…and a timeline entry is written only when something actually changed, so silence is meaningful: it means the refresh looked and found nothing new." |
| "no join between long-term goals and daily tasks" (l.33) | This is listed as a Muse gap, but the solution section never says how the board closes it, apart from the refresh re-reading "goals". | Add one clause in the design-choices paragraph, e.g. "items carry their project/goal, so the board is where goals meet next actions." Or drop the gap from line 33. |
| Fig. 3 title "**Muse Dash** — GTD lists" | "Dash" is never introduced in the text (it only appears in the evidence pack). | Name it once in the prose ("I call it Dash"), or retitle the figure "GTD board (mock data)". |
| "Build me a Muse-Boosted GTD **Space**" (l.79) | "Space" (a Muse concept) is used without explanation. Non-Muse readers won't know what they'd be building. | Gloss it the first time it appears on line 77: "…reproduce the schema, actions, and UI as a Space (Muse's term for a custom app)". Adjust wording to Muse's real definition. |
| Fig. 1: Claude box → "implicit book (not editable)" | Line 35 says a board "could be recreated" in Claude artifacts. That's a fair nuance, but the figure treats all four vendors the same. | Fine to leave. Optionally say in the caption that the figure shows the default state. |
| "Part 2 **extracts** a vendor-neutral spec…" (l.10) vs "I will write it when it is real, not before" (l.73) | The present tense in the intro promises a post that doesn't exist and may not ship. | "Part 2 *will* extract…"; "Part 3 *will* connect…". Also note that no issue or plan backs Part 3 yet; consider making Part 3 vaguer. |

Claims I checked against the evidence pack that hold up: the Claude artifacts/MCP/paid-plans claim (linked to the support article), the verbatim install prompt, the BUILD.md description, issue #1, and the six-list semantics against the README refresh rules.

## 3. Content and structure suggestions

**3.1 Score the three questions honestly; that's the post's real payoff.** The intro says the board is "the layer I built to answer those questions," but by the end:
- *Visible*: yes, answered.
- *Persist*: only partly. The data still "live[s] in that platform" (l.71), so it's exactly as durable as the Muse account. That is the failure line 16 describes.
- *Cross-platform*: not yet (Part 2).

Right now the reader has to work this out alone, and it can feel like a bait-and-switch. Add a short scorecard either just after the solution or at the start of "Honest limits": "Visible: done. Durable: better (an explicit schema + timeline you can export), not yet independent of Muse. Cross-platform: Part 2." This turns a weakness into the series hook. If the board can be exported (JSON, the timeline), say so; that is the honest partial answer to "persist".

**3.2 Show one real-shaped item moving through the system.** The design choices (append-only timeline, refresh, "my own placements always win") are described but never shown. A 4–6 line mock timeline for a single item would make the abstract part concrete in seconds:

```
Dec 14  created   Inbox   — from email "venue quote request"
Dec 14  moved     Sent    — you replied; waiting on venue
Dec 17  dated     Dec 19  — venue promised answer Friday
Dec 18  moved     Doing   — you pulled it back manually
Dec 19  (refresh) no change — your placement kept
```

It fits the "mock data" approach already used in Fig. 3, so no personal data is exposed.

**3.3 Consider moving "Why GTD" before the solution.** The current order is problem → status quo → solution → *why GTD* → limits. The six lists and the Sent reframing make more sense once the reader knows the GTD loop and why it fails (upkeep). Problem → why GTD fails by hand → the board as GTD with agent bookkeeping → limits flows better. There is also an overlap to trim: line 29 ("sends everything back into your head… exactly the failure GTD was designed to prevent") and line 57 ("holding everything in your head again") make the same point. Keep the fuller chain in line 57.

**3.4 Defend the one real GTD departure.** Folding "already calendared" items into Sent (l.43) departs from classic GTD, where the calendar is its own category, separate from Waiting For. That is a good design choice, but GTD-literate readers will notice. One sentence of justification ("the calendar already remembers it, so the board doesn't need to") pre-empts the objection.

**3.5 Add a trust note to "Try it".** The install flow tells an agent with access to your mail and calendar to fetch a remote repo and follow its `BUILD.md`. Readers of this blog (agent governance is one of its stated topics) will spot the irony. Add one line: "Read BUILD.md before you paste the prompt; it's short," and consider pinning the prompt to a tag or commit so the instructions can't change under someone later.

**3.6 The "Done and Archive" bullet.** Six lists are listed as five bullets (l.45). Fine for brevity, but give each its own short gloss so the "six" is visible: Done = closed recently, Archive = folded away. Fig. 3 already makes this distinction ("Archive (12) — folded").

## 4. Minor polish

- Hyphenation inconsistency: "Personal-efficiency tools" (l.12) vs "Personal efficiency tools" (l.67).
- The Wikipedia "Intelligent agent" link for "personal agent" (l.12, l.24) points at an academic concept, not the product category. Drop it, or replace it with a link to something representative.
- "Cross-platform is next, honestly not done yet" (l.20) is a comma splice that reads as a note to self. Try: "Cross-platform is next, and honestly not done yet."
- "and it starts right away" (l.73) is vague. Either "issue #1 is open and the spec work has started" or cut it.
- "That is real capability." (l.33) is slightly defensive. Consider "That is real, and useful." Or cut it.
- Closing (l.81): "agents are interchangeable readers and writers, and views are replaceable" is the best line of the conclusion. Consider ending on it, or on the question, but not both back to back. The question is good; it could follow immediately as its own paragraph.
- Fig. 2: the "dashed = planned, not built yet" legend floats at the far right edge and looks clipped. Move it under the ledger box. Only the middle arrow carries the "MCP" label; label all three or none.
- Add `tags:` (e.g. `[personal-ai-systems, gtd, agents, mcp]`) to match the tag chips added in `c0926b2`.

## Relation to Grok's review (read after the above)

We agree independently on the Muse link, the Chinese glosses, the Obsidian embeds, the README-lag mismatch, the OpenAI dots sourcing, the repeated "back into your head" point, and the value of a concrete walkthrough. Points I raise that Grok does not: the Fig. 2 "via MCP only" contradiction, "Doing stays short" against Doing = 32, the "silence → never stale" logic gap, the "persist" question not actually being answered, the missing Jekyll front-matter fields and webp/asset-path convention, the duplicate H1, the BUILD.md trust note, and the calendared-in-Sent GTD departure. One disagreement: Grok recommends linking Muse and GTD only on first mention. This repo's `README.md` says to "link the most important terms … on each mention", so repeated links follow house style. The fix there is better link *targets* (source pages over homepages), not fewer links.

## Suggested order of work

1. Muse URL, glosses, Jekyll conversion (front matter, asset paths, H1). These are mechanical and blocking.
2. Fig. 2 dot label and the OpenAI dots source; sync the repo README and re-check the demo.
3. Fix the factual softenings (Doing, "since December", silence/stale, Part 2/3 tense).
4. Add the three-question scorecard and the mock timeline.
5. Optional restructure (Why GTD earlier), then polish.

— Claude

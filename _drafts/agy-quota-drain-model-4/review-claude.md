---
author: Claude
date: 2026-12-21
target: _drafts/agy-quota-drain-model-4/draft.md
---

# Review: "Why Antigravity drains your quota in a dozen turns after 3.8 Flash left"

*Reviewer: Claude · 2026-12-21 · Read: `draft.md`, `evidence-pack.md`, all three PNGs in `assets/` (opened and inspected), `assets/plot_agy_quota.py`, the repo `README.md` publishing conventions, `css/main.css`, and the last published post (`_posts/2026-12-19-who-gets-to-ask-the-model.md`) for format. Line numbers below refer to `draft.md` unless noted.*

## Overall assessment

**Verdict: strong material, not ready to publish.** This is the most evidence-driven post in the pipeline. The forensic section is excellent. Adding `64h44m45s` to Friday 19:13:19 and `1h59m27s` to Monday 09:58:37, and landing on the same second (`11:58:04 PT`, l.59), is the kind of detail that makes readers trust everything after it. The Helium retry (l.70) is a neat controlled test. The "What local logs cannot prove" section (l.104–110) is the right instinct.

The problem is that the post's headline claim goes further than that honesty section allows. Three things need work:

1. **The causal story is told as settled, but the post's own data contains a counterexample that the prose never mentions.** The Dec 3 Hydrogen session (32 prompts, 159–160 calls, 32.85M prompt tokens, 3.76M uncached) is about as large as the entire "locked-out week" (32.06M prompt tokens, 1.42M uncached), yet it logged no 429. It shows up only in a footnote of the timeline figure. Until the text deals with it, "12 user prompts hit the weekly ceiling" reads as a dose–response claim the data does not support.
2. **Several mechanisms in the "Five reasons" section go beyond the evidence.** "Quadratic burn," "every modern LLM quota formula," "higher per-token quota weight," and the `High`-effort explanation either have no source or are contradicted by the post's own thinking-token numbers.
3. **Publishing mechanics.** Relative image paths won't resolve under the permalink, there's no `image:` banner, and the figure numbers don't match the file names.

None of this calls for new data collection. It is mostly reframing plus a few sentences. The post will be *more* persuasive once it says "here is what I can prove, here is the most likely explanation, here is what's still open."

## 1. Do the plots support the claims next to them?

### Figure 1 — `01-flash-vs-model4-per-call.png` (placed after the metrics table, l.38–40)

**What it shows:** four small-multiple bar panels (uncached, cached, output, latency/TTFT). The values match the evidence pack exactly (3,538 → 14,655; 71,476 → 166,707; 443 → 1,129; 4.03 → 6.79 s; 1.72 → 3.13 s). The panels are clean, the annotations are legible, and the colors are consistent.

**Does it support the claim?** It supports "per-call token counts were higher on Hydrogen." It does **not** support its own title, **"Each Gemini 4 Hydrogen call cost far more than a 3.8 Flash call."** It falls short in three ways:

- **"Cost" is the one thing the logs can't measure.** Line 108 says so: *"`agy` logs token counts locally, not the server-side quota-unit formula."* The title should say tokens, not cost. Suggested: *"Each Hydrogen call carried far more tokens than a 3.8 Flash call."*
- **The averages are pooled across very different workloads.** Of the 374 Hydrogen calls, about 273 (≈73%) come from just two sessions, Dec 3 (159/160) and Dec 16–18 (114). Of the 579 Flash calls, 318 (55%) are the Nov 13 marathon. Per-call cached input mostly measures *how far into a long session a call happens*, which is a property of the task, not the model. The Hydrogen sample is also dominated by literature research / HTML synthesis, which fetches large documents, so a 4.1× uncached jump is at least partly a workload effect. Add one hedge sentence under the table: "These are averages over different tasks, not a controlled A/B; the direction is clear, the exact multipliers are not model constants." A per-session median, or a per-session dot strip next to the bars, would show the spread honestly.
- **The output panel hides a finding that cuts against Reason #4.** Thinking tokens rose only 1.44× (245 → 352) and fell from 55.3% to 31.2% of output (l.32). Visible output did the growing: (422,145 − 131,787)/374 ≈ **776** vs (256,522 − 141,878)/579 ≈ **198**, about **3.9×**. So the output increase is mostly *visible* text, not reasoning. That makes "`High` thinking effort multiplies output" (l.96) hard to argue from this data. Either split the output bar into thinking vs visible (the script already has `f9`/`f10` available) and rewrite Reason #4 around what it shows, or drop the claim that High effort explains the output growth.

### Figure 2 in the draft — `03-session-timeline-and-lockout.png` (l.72–74)

**What it shows:** prompt tokens for all 19 saved sessions on a categorical x-axis, with era shading, the Nov 30 removal line, the Dec 1 mixed session, three red ✕ markers for 429s, and a note about Dec 3.

**Does it support the claim?** It supports the *timeline*: a Flash marathon with no 429, then 429s from Dec 18 19:13 to Dec 21 09:58, all pointing to the same 11:58 reset. It does **not** support the title **"318 Flash calls in one session, no lockout — then 12 prompts on Hydrogen hit the weekly ceiling."** Your own chart shows why: the tallest Hydrogen bar is **Dec 3 (32.85M), with no 429.** A reader who looks at the bars will see two Hydrogen sessions about the same height, one followed by a lockout and one not. The chart's footnote handles this honestly (*"why the similarly large Dec 3 session logged no 429 … cannot be determined locally"*), but the title and caption ignore it, and the draft text never mentions Dec 3 at all.

Specific overreaches to fix:

- **"12 user prompts" is the wrong unit to headline.** User prompts are the least informative number here: Dec 3 had 32 prompts and no lockout. The defensible unit is "156 calls / 32M prompt tokens in a ~4-day window." If you keep "a dozen turns" in the title (and it is a good hook), the body needs to say plainly that a turn here fanned out into ~13 model calls and ~2.7M prompt tokens. That fan-out is the actual story.
- **"Exactly two sessions" (l.63) is only true of what this machine logged.** The weekly bucket is account-level. Local CLI logs cannot see Antigravity IDE usage, other machines, or anything else on the same Google account. Also, the Dec 16–18 session's last activity is Dec 18 **08:12** PT, and it ended without a 429. The first 429 came 11 hours later on a fresh one-line prompt. That fits "the last call happened to land just under 100%," but it also fits "something else used quota in between." Say: "the only `agy` CLI work logged on this machine in that window was two sessions."
- **Caption (l.74), "every later attempt … hit the same lockout":** fine, but add Dec 3 to the caption in one clause so the figure and text agree.
- **Visual issues:** The Dec 15–18 callout arrows cross the Dec 3 annotation text. The Dec 3 arrow lands on the "159 calls" label. The blue Dec 1 arrow cuts through the "2.47M" label and the word "Hydrogen." The red Dec 18 arrow runs the height of the plot. Move the Dec 15–18 label to the right of the Dec 18 bar (inside the red band, above the Monday text) and point the Dec 3 arrow at the bar top. The categorical x-axis also visually compresses the Nov 15 → Dec 1 gap (two weeks) to one tick. That's acceptable given the axis label, but a thin "≈2 weeks" break mark would help.

### Figure 3 in the draft — `02-context-growth-quadratic-burn.png` (l.92–94, under "A 2× larger context cap invites quadratic token burn")

**What it shows:** context per call vs call index for the Nov 13 Flash session and the Dec 16–18 Hydrogen session, with 256k/512k cap lines and the region above 256k shaded. Clear, accurate, and the most visually persuasive of the three.

**Does it support the claim?** Partly, and it is better evidence for something the heading doesn't say.

- **"Quadratic" isn't shown.** The chart plots *per-call* context, which grows roughly *linearly*. Quadratic growth applies to the *cumulative* tokens of a session (the sum of a linear ramp), and only between compactions. The file name says `quadratic-burn`, but nothing in the figure is quadratic. Either add a second panel with cumulative prompt tokens vs call index (where the curvature would actually appear), or drop "quadratic" from the heading and file name.
- **The prose mechanism is vague.** *"doubling the context ceiling does not double token consumption — it multiplies it"* (l.90) is not a claim a reader can check. The precise version: under linear growth at g tokens/call, one compaction cycle up to cap C costs ≈ C²/2g tokens over C/g calls. Doubling C gives **4× tokens per cycle and 2× average tokens per call**. Use that, or something equally concrete.
- **The figure's stronger message is the slope, not the cap.** Hydrogen climbs about 4× faster per call than Flash: it crosses 256k around call ~57, while Flash takes ~229 calls to get there. That points to bigger tool payloads per step (fetched literature, generated HTML), not just a higher ceiling. A Flash session doing the same research task would also have hit 256k much sooner than call 229. The subtitle *"calls above 256k re-send tokens Flash would already have compacted away"* is a counterfactual that's fair only if the trajectory were the same, so hedge it ("would likely have compacted").
- **Context ≠ quota.** About 92% of those re-sent tokens are cache hits (l.30). If cached reads are discounted (likely, but unpublished), the shaded area overstates the quota impact. One clause acknowledging this keeps the section consistent with l.108.
- **Footer:** *"The later 429 (Fri Dec 18 19:13 PT) was the Google AI Pro weekly ceiling"* doesn't belong on a context-growth chart and adds an unhedged causal claim. Drop it.

## 2. Must-fix before publishing

**2.1 Address the Dec 3 session in the prose.** Add a short paragraph after l.68 or in "What local logs cannot prove." Something like: *"One complication: on Dec 3 a single Hydrogen session used 32.85M prompt tokens (more uncached input than the whole Dec 15–18 window) and never hit a 429. Possible explanations: the Dec 5 quota reset LimitDex reports, Medium vs High effort (my CLI logs only start Dec 15, so I can't tell which effort Dec 3 used), or a weekly ceiling that tightened mid-December, as forum reports allege. My logs can't distinguish these."* This turns the biggest weakness into the post's most honest moment, and it makes the "Whether Google quietly tightened the weekly cap" bullet (l.110) concrete instead of hypothetical.

**2.2 Fix "7-day weekly lockout" (l.61).** The lockout lasted 64h45m. The *window* is 7 days. Suggested: *"It was the tail end of a weekly-ceiling lockout triggered on Friday night."* Line 86 ("until the 7-day timer expired") is closer but still imprecise. The reset time implies a window that opened around Mon Dec 14 11:58 PT. Say that, because it also explains why the Dec 15 and Dec 16–18 sessions both counted.

**2.3 Remove or source the unsupported mechanism claims.**

| Draft text | Problem | Fix |
|---|---|---|
| "both heavier Gemini 4-generation reasoning models with higher per-token quota weight than Flash" (l.82) | No source. L.108 says quota weights are unknowable from local logs. | "…which, by Google's own framing, consume more quota per task than Flash" plus a source, or cut the clause. |
| "Because uncached input and output tokens are priced far more heavily than cached reads in every modern LLM quota formula" (l.102) | "Every" overreaches, and Antigravity's formula is unpublished (l.108). | "In public API pricing, cached reads are typically billed at a steep discount, so if Antigravity's quota follows the same logic, uncached input and output dominate." |
| "`High` thinking effort multiplies output and tool-loop burn" (l.96) | Local data: thinking share *fell* to 31%, and visible output drove the 2.55×. The forum thread is anecdote. | Reframe around what the data shows (visible output 3.9×, thinking 1.44×) and keep High effort as a *plausible* contributor, not a demonstrated one. |
| "my Dec 16–18 session had 6 failed file-edit retries" (l.98) | Not in the evidence pack. | Add the source row (`steps.error_details` count) to the pack, or cut. |
| "Hydrogen and Helium draw from the same weekly quota bucket" (l.70) | The evidence shows an identical *account-level* lockout. It doesn't show shared metering while under the cap. | "Switching to Helium didn't help: the lockout is account-wide, not per model." |

**2.4 Fix source attribution for plans and pricing.** L.86 attributes "Google AI Pro ($20/mo) and Ultra ($100–$200/mo)" to "Google's Antigravity plans page," but evidence-pack row 4 gets pricing from **LimitDex**. Also, the pack's model-matrix row says *"Free/Plus get `Helium` & `Hydrogen`,"* while l.82 says *"Personal plans — including my Google AI Pro account."* Confirm the matrix's Pro row and update the pack, or reword. Per README house style ("link to the source/release post rather than a product homepage"), the "Helium uses up to 30% less quota" claim (l.117) should link Google's or Varun Mohan's primary statement, not LimitDex.

**2.5 Verify the CLI flags in the advice section.** `--effort high` / `xhigh` (l.116) and `--effort medium` / `--effort low` (l.117) appear nowhere in the evidence pack. `history.jsonl` shows `/model`, `/usage`, and `/clear`, which supports items 3–4, but not an `--effort` flag. Readers will copy-paste these. Confirm with `agy --help` and record the result in the pack, or phrase it as "set effort to Medium via `/model`."

**2.6 Jekyll publishing mechanics** (per `README.md`):
- **Image paths.** `![…](assets/01-flash-vs-model4-per-call.png)` (l.38, 72, 92) is relative. Under `permalink: /blog/why-antigravity-drains-your-quota-in-a-dozen-turns/` it resolves to `/blog/…/assets/…` and 404s. Move the figures to `assets/posts/2026-12-21-why-antigravity-drains-your-quota-in-a-dozen-turns/` (the folder must match the `_posts/` file name exactly) and use absolute `/assets/posts/…` paths, as the 2026-12-19 post does. The evidence pack (Notes, last bullet) already knows this. Just don't forget it.
- **Banner.** No `image:` in the front matter, so the post gets a text-only card. Either add a banner, or (cheaper and on-topic) use a cropped Figure 3 / timeline as `image:`. Keep in mind the card thumbnail is cropped to 16:9 with `object-fit: cover`, so check what survives the crop.
- **Format.** The last post used `.webp` for its figures (with one `.png` screenshot). The current PNGs are 250–470 KB at 190 dpi. Converting to webp (or saving at ~150 dpi) would roughly halve the page weight. Not blocking, but it is the house convention.
- **The script and `agy_plot_data.json`.** Don't ship `plot_agy_quota.py` into `assets/posts/` unless you mean to publish it. It references a data file that isn't in the repo, plus a sandbox font path. If you want reproducibility, link a gist or mention it in a footnote.

**2.7 Make figure numbers match file names.** The draft calls `03-session-timeline…` "Figure 2" and `02-context-growth…` "Figure 3." The evidence pack's restyle notes and the script's comments (`# Figure 2 (timeline)` writes `03-…`) use both conventions. Rename the files on the move to `assets/posts/` (e.g. `fig1-per-call.webp`, `fig2-timeline.webp`, `fig3-context.webp`) so the number, the file, and the prose all agree.

## 3. Visual style vs the site (`css/main.css`)

**Good match overall.** The script uses the light-theme tokens exactly: `--background #f8f9fa`, `--surface #ffffff`, `--foreground #212529`, `--primary #003366` (Flash), `--secondary #005CAB` (mixed), `--accent #b8860b` (Hydrogen), `--text-muted #52585e`, `--border #dfe5ea`. Inter matches the body font. Titles in navy echo the site's link/heading color. Navy vs gold is a good pairing: distinguishable, on-brand, and colorblind-safe. The ad-hoc lockout red `#9B2335` is a reasonable choice given the palette has no error token.

Issues:
- **Double rounded border.** `article img` already gets `border-radius:12px`, and the figure draws its own rounded `#dfe5ea` card frame inset a few pixels. At article width you'll see two concentric rounded edges. Drop `frame()` and let the CSS radius do it, or keep the frame and accept a faint double edge. Check it in a local preview.
- **Dark mode.** The dark theme is `#00004b` navy with a pink `#ff009d` accent. A light `#f8f9fa` card will be a bright rectangle in dark mode. That's acceptable (the README screenshot in the last post behaves the same way), but it isn't "matching the site" in dark mode. The cheap fix is fine as is. The thorough fix is to render dark variants and use `<picture>` with `prefers-color-scheme`, which probably isn't worth it for this post.
- **Title weight.** The script asks for `fontweight="bold"`, but the rendered titles look regular weight. The variable Inter font loaded from `/usr/share/fonts/truetype/sand-box/...` probably isn't resolving its weight axis. That path also won't exist on your Mac, so a re-render there falls back to DejaVu Sans. Point `addfont` at a local static Inter-SemiBold, or accept regular weight (it looks fine) and remove the `bold` arguments so the code matches the output.
- **Hard-coded labels in the script.** The `+68%` / `+82%` labels and `.replace("4.14","4.1").replace("2.33","2.3")` are fixed strings. If the data export ever changes, the figure will show stale numbers next to fresh bars. Compute them, and round with a format spec.
- **Figure 2 (timeline) density.** Thirteen annotation lines, four arrows, and three shading layers is a lot for a 700 px-wide article column. The tick labels (8.6 pt at 13.5 in wide) will render at about 6 px on a phone. Consider dropping the bar-top "N calls" labels for sessions under 1M tokens.

## 4. Factual and repo consistency

| Item | Issue | Suggested fix |
|---|---|---|
| Dec 3 call count | Evidence-pack session table: **160** LLM calls. Chart and pack chart table: **159** calls. | Reconcile (probably one failed or non-Hydrogen call) and say which. |
| "9 / 579 \| 5 / 374 *(+11 tiered-high)*" (l.26) | 9 + 5 + 1 + 1 + 6 = 22 > 19 conversations. The Dec 1 mixed session counts in both columns. | Add "(the Dec 1 session appears in both)" so the arithmetic isn't a puzzle. |
| "Gemini 4 Neon" (l.82) | Introduced as the consolidation target, then never mentioned again. Personal plans get Helium/Hydrogen. Readers will wonder where Neon went. | One clause: "Neon, which personal plans don't get," or cut it. |
| "Model 4" (heading l.76, draft folder name) | Never defined. The rest of the post says "Gemini 4." | Use "Gemini 4" throughout. |
| "never saw a rate limit once" (l.10) | CLI logs only exist from Dec 15 (pack, Notes). The Flash-era "0" comes from conversation records. | Fine to keep, but say once: "no 429 in any Flash-era conversation record." |
| "Rewind 62 hours" (l.53) | 19:13 Fri → 09:58 Mon is 62h45m. | "Rewind almost 63 hours," or keep "62" since it's a rough figure. |
| "Total work for the entire week: 12 user prompts" (l.68) | Same scope issue as 2.1/§1. | "Total `agy` CLI work logged on this machine in that window…" |
| `reading: true`, `tags:` | Match the last post. Tags look right. | Consider adding `quota` or `gemini`. Optional. |
| Privacy | Draft is clean. Local paths are generic (`~/.gemini/…`), with no host name, people, or employer. The evidence pack mentions the host name `mbp-home`. That's fine since the pack isn't published, but don't copy it into the post. | — |

Things I checked that hold up: the reset-time arithmetic (both land on 11:58:04 PT); Dec 18 2026 is a Friday and Dec 21 a Monday; all Figure 1 values against the pack; the Figure 3 peak values (255,541 at call 229; 481,935 at call 110), the 64/22 call counts, and the 27.67M total; the 156-call / 32.06M / 241k totals (42 + 114; 4.40 + 27.67; 59.8k + 181.3k); and the 16 → 40 Dec 1 straddle.

## 5. Content and structure suggestions

**5.1 Make the post's real thesis explicit: fan-out, not turns.** The most striking number in the draft is *"8 user prompts → 114 LLM calls (14.25 calls per user prompt)"* (l.66). That's the mechanism that makes "a dozen turns" feel cheap to the user and expensive to the meter. Put that ratio near the top, maybe in the intro. "A turn is not a unit of work" is the line in the closing paragraph (l.122) that readers will remember. Set it up earlier.

**5.2 Re-rank the "Five reasons" by evidence strength.** Right now they read as five equal, proven causes. A better order, by what the post can show:
1. Fan-out plus context growth (shown in Figure 3 and the session table: strong).
2. Weekly ceiling behind the 5-hour refresh (documented plus the lockout arithmetic: strong).
3. Flash removal (documented: strong, but it explains *why* you're on Hydrogen, not how fast Hydrogen burns).
4. Larger uncached input / visible output per call (local, but confounded by workload: medium).
5. `High` effort (plausible, not shown locally, partly contradicted: weak).

Labeling them "what I can show / what's likely / what's alleged" would match the honesty of l.104–110 and make the post sturdier against "correlation ≠ causation" pushback.

**5.3 Shorten the metrics table or move part of it.** Ten rows before the first figure is heavy. Figure 1 already carries uncached, cached, output, and latency. Keep context cap, cache hit rate, thinking tokens, and 429 in the table, and let the figure carry the rest. Alternatively, move the table below Figure 1 as the "exact numbers."

**5.4 Put the context figure next to the session numbers.** Figure 3 (context) is the visual proof of the "114 calls, 22 above 400k" paragraph (l.66), but it sits 25 lines later under Reason #3. Consider placing it right after l.68, and the timeline right after the lockout arithmetic (l.61). The story would then read: lockout arithmetic → timeline → what the sessions did (context figure) → why (reasons).

**5.5 Actionable advice: add one measurable habit.** Item 3 ("`/clear` before 150k–200k") is good and grounded in Figure 3. Add one line on *how* to see context size during a session, if `agy` exposes it. Otherwise the advice can't be followed in practice.

**5.6 The closing line overreaches slightly.** *"lock you out until Monday at 11:58 AM"* (l.122) implies the 12 prompts alone caused the lockout. After fixing 2.1, soften it to: "…and, on my account in mid-December, that was enough to lock me out until Monday at 11:58 AM."

## 6. Minor polish

- L.12: "my CLI moved onto the Gemini 4 line (`gemini-4-hydrogen`)". Say whether this was automatic or chosen. "Silently shifted" (l.36) implies automatic. Make that consistent.
- L.14: "cross-referenced them with … community reports". Link one here, or say "(linked below)."
- L.16: "it is five compounding mechanisms hitting at once." After the re-ranking in 5.2, "several compounding mechanisms" may be more accurate.
- L.36: "literally straddled" → "straddled."
- L.51: the log file name `cli-20261216_185557.log` interrupts the flow. Keep it in the evidence pack, or as a footnote.
- L.86: "which made Monday morning's attempt look like 'one turn killed my quota.'" Nice. This echoes l.51, so consider cutting one of the two.
- L.98: the sentence beginning "Worse, Antigravity's plans page states…" is 60+ words. Split it after the quote.
- L.114: "cut burn dramatically" is unquantified. Use "cut burn" or "should cut burn."
- L.120: "route heavy reasoning to the frontier model and routine loops to a cheaper or separately metered CLI." This is good advice. Name the category (e.g. "a Flash-class API key"), not a product, to stay vendor-neutral.
- Headings: "What actually drained my quota this week" spans Dec 14–21. "this week" is fine on publish day but will age, so consider "in one week."
- Figure 1 latency panel: the "+82%" label nearly touches the "3.13 s" bar label. Nudge it up.
- Figure 3 legend: "0 lockouts" for Flash vs no lockout count for Hydrogen looks asymmetric. Add "lockout 11h later" to the Hydrogen entry, or drop both.

## Suggested order of work

1. Add the Dec 3 paragraph (2.1) and fix "7-day lockout" (2.2). These are blocking because they change what the post claims.
2. Retitle Figures 1 and 2 (the timeline) so they stop claiming "cost" and "12 prompts hit the ceiling" as settled. Either drop "quadratic" from the context figure or add a cumulative panel. Split output into thinking vs visible.
3. Source or soften the mechanism claims in 2.3–2.5, and verify the `--effort` flag.
4. Publishing mechanics: move and rename the assets, use absolute paths, add `image:`, align figure numbering, convert to webp.
5. Restructure (5.1–5.4), then polish.

— Claude

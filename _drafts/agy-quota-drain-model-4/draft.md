---
layout: post
reading: true
title: "Why Antigravity drains your quota in a dozen turns after 3.8 Flash left"
date: 2026-12-21
permalink: /blog/why-antigravity-drains-your-quota-in-a-dozen-turns/
tags: [agentic-ai, developer-tools, antigravity, observability, quota]
---

For three weeks in November, [Google Antigravity](https://antigravity.google/) (`agy`) felt bottomless. I ran multi-hour agent loops on `gemini-3.8-flash-n` — up to 318 model calls in a single session — and never hit a rate limit; no Flash-era conversation record contains a 429. Responses came back fast, tool loops stayed snappy, and I stopped thinking about quota.

Then Google removed Gemini 3.8 Flash from personal plans on November 30, and my CLI ended up on the Gemini 4 line (`gemini-4-hydrogen`). Within two weeks, the tool felt completely different: a handful of interactive turns, and suddenly `agy` was throwing `HTTP 429 RESOURCE_EXHAUSTED` with a multi-day lockout.

It is easy to chalk that up to "Google silently slashed Pro quota." Maybe they did — Google does not publish token budgets for Antigravity. Before guessing, I parsed my own local `agy` SQLite session databases (`~/.gemini/antigravity-cli/conversations/*.db`) and CLI logs (`log/cli-*.log`) from November 11 through December 21, 2026, and cross-referenced them with [Google's Antigravity documentation](https://antigravity.google/docs/plans/) and community reports (linked below).

The logs tell a sharper story, but not a simple one. A user "turn" is not a unit of work: in my heaviest December session, 8 prompts fanned out into 114 model calls, about 14 calls and 3.5 million prompt tokens per prompt. Several mechanisms compound on top of that fan-out, and my own data contains one counterexample that keeps me from calling the case closed.

## The numbers from my own sessions

Every `agy` conversation is stored locally as a SQLite database whose `gen_metadata` table logs each LLM call as a protobuf record: exact model ID, uncached input tokens, cached input tokens, output tokens (split into thinking vs. visible tokens), context ceiling, total latency, and time-to-first-token (TTFT).

Across all 19 saved conversations on my machine (Nov 11 – Dec 21, 2026), the before-and-after contrast between `gemini-3.8-flash-n` and `gemini-4-hydrogen` is stark:

| Metric (local `agy` SQLite logs) | `gemini-3.8-flash-n` (Nov 11 – Dec 1) | `gemini-4-hydrogen` (Dec 1 – Dec 18) | Delta |
| --- | ---: | ---: | ---: |
| Conversations / LLM calls | 9 / 579 | 5 / 374 *(+11 tiered-high)* | — |
| Context window cap | 256,000 | 512,000 | **2.0×** |
| Avg uncached input / call | 3,538 | 14,655 | **4.1×** |
| Avg cached input / call | 71,476 | 166,707 | **2.3×** |
| Prompt cache hit rate | 95.3% | 91.9% | -3.4 pts |
| Avg output tokens / call | 443 | 1,129 | **2.55×** |
| Avg thinking tokens / call | 245 (55.3% of out) | 352 (31.2% of out) | **1.44×** |
| Avg visible output tokens / call | 198 | 776 | **3.9×** |
| Avg total latency / TTFT | 4.03 s / 1.72 s | 6.79 s / 3.13 s | **+68% / +82%** |
| HTTP 429 `RESOURCE_EXHAUSTED` | **0** | **Weekly ceiling hit** | — |

The Dec 1 session appears in both columns, because it switched models mid-thread.

One caveat before reading the multipliers: these are averages over real sessions on different tasks, not a controlled A/B test. About 73% of the Hydrogen calls come from two long sessions (Dec 3 and Dec 16–18), and 55% of the Flash calls come from the Nov 13 marathon. Cached input per call mostly reflects how far into a long session a call happens. The direction is clear; the exact multipliers are not model constants.

One conversation on December 1 straddled the deprecation cutoff mid-thread: its first 16 LLM calls executed on `gemini-3.8-flash-n`, and call 17 shifted onto `gemini-4-hydrogen`.

![Per-call averages for gemini-3.8-flash-n versus gemini-4-hydrogen: uncached input, cached input, output tokens, and latency / time to first token](assets/01-flash-vs-model4-per-call.png)

*Figure 1. Average tokens and latency per LLM call, from the per-call records in my local `agy` session databases. Moving from `gemini-3.8-flash-n` to `gemini-4-hydrogen`, uncached input per call rose 4.1×, cached input 2.3×, and output 2.55×; average latency rose 68% and time to first token 82%.*

## What actually drained my quota in one week

When an automated `agy -p` run failed on Monday morning, December 21 at 09:58 PT with:

```text
RESOURCE_EXHAUSTED (code 429): Individual quota reached.
Please upgrade your subscription to increase your limits. Resets in 1h59m27s.
```

my first instinct was that a single headless prompt had burned a 2-hour window. The CLI log proved otherwise.

Rewind almost 63 hours to Friday night, December 18 at 19:13:19 PT. I cleared my session and sent one short prompt. It failed immediately:

```text
E1218 19:13:19.913742 ... Individual quota reached. Resets in 64h44m45s.
```

Add `64h44m45s` to Friday `19:13:19 PT` and you land on **Monday, December 21 at 11:58:04 PT**. Add Monday's `1h59m27s` to `09:58:37 PT` and you land on the exact same second: **11:58:04 PT**.

Monday morning's error was not a fresh burn. It was the tail end of a **weekly-ceiling lockout** triggered on Friday night. The lockout itself lasted `64h44m45s`, about 2.7 days. Counting back seven days from the reset puts the start of that weekly window at about Monday, December 14 at 11:58 PT, which is why both the Dec 15 and Dec 16–18 sessions counted against it.

And how much `agy` work had I logged in that window before hitting 100%? The only `agy` CLI work recorded on this machine in that window was **two sessions**, both running `Gemini 4 Hydrogen (High)`:

1. **Dec 15 (diagramming session):** 4 user prompts → 42 LLM calls, 4.40M total prompt tokens (349k uncached, 4.05M cached), 59.8k output tokens, peak context 164k.
2. **Dec 16 & Dec 18 morning (literature research & HTML synthesis):** 8 user prompts → **114 LLM calls** (14.25 calls per user prompt), **27.67M** total prompt tokens (1.08M uncached, 26.59M cached), **181.3k** output tokens, peak context **481,935 tokens** — with 64 of 114 calls above 200k context and 22 calls above 400k.

Total `agy` CLI work logged on this machine in that window: **12 user prompts** (156 LLM calls, 32.06M total prompt tokens, 241k output tokens). Compare that to my November 13 marathon on `gemini-3.8-flash-n`, where a single session ran **318 LLM calls** (34.44M total prompt tokens, 137k output tokens) with no 429.

Six seconds after hitting the 429 on Friday night, I ran `/model` and switched to `Gemini Helium (High)`. Retrying at 19:13:51 and 19:14:13 PT returned the exact same `Resets in 64h44m13s` lockout. **Switching to Helium didn't help: the lockout is account-wide, not per model.**

![All 19 saved agy sessions from Nov 11 to Dec 21, 2026, showing prompt tokens per session, the Nov 30 Flash removal, the Dec 1 mid-thread switch, the Dec 3 Hydrogen session, and the Dec 18 weekly-ceiling lockout](assets/02-session-timeline-and-lockout.png)

*Figure 2. Every saved `agy` session, colored by model, with bar height equal to the session's total prompt tokens (uncached + cached input). The November Flash sessions include a 318-call marathon with no 429. The Dec 3 Hydrogen session is about as tall as the Dec 18 bar, yet logged no 429 (see below). The first 429 came on Fri Dec 18 at 19:13 PT, and every later attempt through Mon Dec 21 at 09:58 PT hit the same lockout ending Mon Dec 21 at 11:58 PT.*

### The Dec 3 counterexample

One complication keeps this from being a clean dose–response story. On **December 3**, a single `gemini-4-hydrogen` session used **32 prompts → 159 LLM calls** (160 call records, one with no model response), **32.85M prompt tokens** (3.76M uncached, more uncached input than the whole Dec 15–18 window), 142k output tokens, and a peak context of 374k — and **never logged a 429**. That is about as much prompt traffic as the entire Dec 15–18 window (32.06M), which ended in the lockout.

My logs cannot say why. Plausible explanations include:

- **Google's quota resets.** Google reset Antigravity Gemini quotas on December 1 and again around December 5, as tracked by [LimitDex](https://limitdex.com/antigravity-usage-limits) and discussed on [Hacker News](https://news.ycombinator.com/item?id=50780801). A reset between Dec 3 and Dec 15 would have wiped the earlier usage.
- **Effort level.** My CLI logs only start on Dec 15, so I can't tell which reasoning effort the Dec 3 session used.
- **Usage outside this CLI.** The weekly ceiling belongs to the account, not to one CLI on one machine. Local logs can't see Antigravity IDE sessions, other devices, or anything else on the same Google account. The Dec 16–18 session's last activity was Dec 18 at 08:12 PT and it ended without a 429; the first 429 came 11 hours later. That fits "the last call landed just under 100%," but it also fits "something else used quota in between."
- **A tighter weekly ceiling.** Forum users on Google AI Pro reported in December that weekly quota drained several times faster than before ([details below](#what-other-users-are-seeing)); Google has not confirmed a change.

So the honest claim is narrower than "12 prompts hit the weekly ceiling": in the Dec 14–21 window, the only `agy` CLI work logged on this machine was two Hydrogen (High) sessions totaling 156 calls and 32.06M prompt tokens, and by Friday night the account was locked out until Monday 11:58 PT.

![Per-call context size for the Nov 13 Flash marathon and the Dec 16–18 Hydrogen High session, with dashed lines at the 256k and 512k context caps](assets/03-context-growth.png)

*Figure 3. Context sent on each LLM call (uncached + cached input). The Nov 13 Flash session climbed slowly, peaked at 255,541 tokens just under its 256k cap, compacted once, and ran on to 318 calls. The Dec 16–18 Hydrogen session climbed much faster, passing 256k at call 58, and reached 481,935 tokens; 64 of its 114 calls ran above 200k context and 22 above 400k.*

## Why Gemini 4 sessions burn through quota so fast

Combining the local telemetry with [9to5Google's coverage of the November 30 removal](https://9to5google.com/2026/12/01/google-antigravity-argon-flash/), [Antigravity's model docs](https://antigravity.google/docs/models/), [Antigravity's plan docs](https://antigravity.google/docs/plans/), and December 2026 developer forum reports, I group the factors by how well I can support them.

### What I can show

#### 1. Prompt fan-out plus growing context

`gemini-3.8-flash-n` capped context at 256,000 tokens, forcing compaction before trajectories got out of hand. `gemini-4-hydrogen` doubled the ceiling to 512,000 tokens. In an agentic loop, every tool call re-sends the conversation so far. If context grows roughly linearly, the *cumulative* prompt tokens over a session grow roughly with the square of the number of calls until the next compaction. For a ramp that reaches a cap C, doubling C means about 4× the tokens per compaction cycle and 2× the average tokens per call.

In my December 16–18 session, 8 user prompts fanned out into 114 model calls, 22 of which carried more than 400,000 tokens of context each (Figure 3). The steeper slope matters too: Hydrogen passed 256k at call 58, while the Flash marathon took 229 calls to reach its 255,541-token peak. That points to bigger payloads per step — fetched literature and generated HTML — not just a higher ceiling. One caveat: about 92% of those re-sent tokens were cache hits, and if cached reads are discounted in Google's quota math (likely, but unpublished), the quota impact of large contexts is smaller than the token counts suggest.

#### 2. Even Google AI Pro has a hard weekly ceiling behind its 5-hour refresh

[Google's Antigravity plans page](https://antigravity.google/docs/plans/) says paid Google AI Pro and Ultra plans get quota "refreshed every five hours until the weekly limit is reached." That last clause is easy to miss until you hit it. On my Google AI Pro account, once the weekly ceiling was reached on Friday night, the 5-hour refresh stopped helping: I was locked out for about 2.7 days (`64h44m45s`) until the weekly window reset.

#### 3. The cheap workhorse model is gone on personal plans

On November 30, 2026, Google removed Gemini 3.8 Flash and Gemini 4 Argon from personal Antigravity plans ([9to5Google](https://9to5google.com/2026/12/01/google-antigravity-argon-flash/)). According to [Antigravity's model availability matrix](https://antigravity.google/docs/models/), `Gemini 3.8 Flash` is now Enterprise-only, and Google AI Pro accounts get Gemini Neon, Carbon, Helium, and Hydrogen. This explains why I was on Hydrogen; it does not by itself explain how fast Hydrogen burns quota.

### What's likely

#### 4. More uncached input and visible output per call

Per individual call, `gemini-4-hydrogen` used **4.1×** as many uncached input tokens (14,655 vs. 3,538) and **2.55×** as many output tokens (1,129 vs. 443) as `gemini-3.8-flash-n`, while prompt cache hit rate dipped from 95.3% to 91.9%. The output growth was mostly **visible** text: visible output rose from 198 to 776 tokens per call (**3.9×**), while thinking tokens rose only from 245 to 352 (**1.44×**) and fell from 55.3% to 31.2% of output. In public API pricing, cached reads are typically billed at a steep discount, so if Antigravity's quota follows similar logic, uncached input and output dominate — but Google does not publish Antigravity's quota formula, and part of the per-call jump may come from the tasks themselves.

### What's plausible, but not shown in my logs

#### 5. `High` reasoning effort

My CLI logs show that both December 15 and December 16–18 ran with `label="Gemini 4 Hydrogen (High)"`. [Google's model documentation](https://antigravity.google/docs/models/) separates reasoning effort into `Low`, `Medium` (default), `High`, and `Extra` (`xhigh`), and [a Google AI Developers Forum thread](https://discuss.ai.google.dev/t/gemini-usage-quota-is-being-consumed-so-quickly/216601) reports a user hitting a 5-hour limit in under two hours on `xhigh`. But my own numbers don't show thinking tokens driving the output growth, so I treat `High` effort as a plausible contributor rather than a demonstrated one. Antigravity's [plans page](https://antigravity.google/docs/plans/) says limits *"correlate with the amount of work done by the agent, which can differ from prompt to prompt."* My Dec 16–18 session logged 6 steps with errors (5 failed file edits and 1 invalid read offset), and each retry is more agent work.

## What other users are seeing

My logs are one account. Community threads from December 2026 describe the same pattern from other angles:

- [**"Hydrogen is draining my usage"**](https://discuss.ai.google.dev/t/hydrogen-is-draining-my-usage/209907) (Google AI Developers Forum, Dec 5): a user says that since the December update, Hydrogen burns quota much faster than Flash 3 did, and that their weekly quota is almost gone.
- [**"Sudden 3x–4x faster weekly quota consumption on Google AI Pro"**](https://discuss.ai.google.dev/t/sudden-3x-4x-faster-weekly-quota-consumption-on-google-ai-pro-in-antigravity/210779) (Forum, Dec 7–8): a Pro subscriber reports almost 40% of the weekly quota consumed in two days of light usage, and others reply with the same experience.
- [**"Severe quota drain in Antigravity (Google AI Pro)"**](https://discuss.ai.google.dev/t/severe-quota-drain-in-antigravity-google-ai-pro-both-gemini-and-claude-5h-weekly-limits-exhausted-in-minutes/214682) (Forum, Dec 16): a Pro subscriber says one short editing task wiped the 5-hour limit and two days of light-to-moderate work left 6% of the weekly Gemini limit; a community reply notes that Pro quota refreshes every 5 hours until the weekly limit is reached and scales with agent work.
- [**"Helium is burning my AI Pro quota faster than Hydrogen"**](https://discuss.ai.google.dev/t/helium-is-burning-my-ai-pro-quota-faster-than-hydrogen/215925) (Forum, ~Dec 18): a Pro user argues that Helium's efficiency claim compares different effort levels, and that at the same effort Helium makes more requests and writes more tokens per task.
- [**Reddit, r/GoogleAntigravityCLI: "Individual quota reached … Resets in 139h4m36s"**](https://www.reddit.com/r/GoogleAntigravityCLI/comments/1uu2bxn/individual_quota_reached_please_upgrade_your/): an `agy` CLI user hit the weekly limit after a few prompts and was told to come back in 5 days 18 hours — the same multi-day countdown shape as my `64h44m45s`.
- [**Hacker News comment on the Dec 5 quota reset**](https://news.ycombinator.com/item?id=50783429) (Dec 6): a user reports Hydrogen on low exhausting a weekly quota in minutes on a single standard task.
- [**X post comparing Hydrogen/Helium with 3.8 Flash**](https://x.com/krupesh_B_Patel/status/2135082147631497589) (Dec 21): a user says that since Hydrogen and Helium arrived, the 5-hour limit runs out much faster than with Gemini 3.8 Flash, and the weekly limit drains too.

These are anecdotes, not measurements, and several mix plans and models. They do show that the experience — fast drain, then a multi-day "Resets in" countdown — is not unique to my account.

## What local logs cannot prove

To keep this honest, here is what my local telemetry does **not** record:

- **Google's internal quota weights.** `agy` logs token counts locally, not the server-side quota-unit formula or the exact remaining percentage after each call (only the final 429 reset countdown is logged).
- **Usage outside this CLI.** The weekly ceiling is account-level; local logs only show `agy` CLI sessions on this machine.
- **Whether promotional vs. standard Pro quotas differ.** My account is on a 1-year Google AI Pro plan; local logs record `authMethod=consumer` and the `64h44m45s` weekly-ceiling lockout, without printing the exact billing SKU.
- **Whether Google quietly tightened the weekly cap in mid-December.** Forum reports such as [the Dec 7 Pro thread](https://discuss.ai.google.dev/t/sudden-3x-4x-faster-weekly-quota-consumption-on-google-ai-pro-in-antigravity/210779) allege December quota reductions, and the Dec 3 counterexample is consistent with that, but without published numbers it remains unconfirmed by Google.

## Practical changes that should save quota

Until Google restores a lightweight Flash-class tier for personal plans or publishes transparent token budgets, these habits should cut burn:

1. **Drop reasoning effort from `High` to `Medium` (or `Low`) by default.** The CLI exposes this as `--effort` (`none|low|medium|high|xhigh|max`). Reserve `high` / `xhigh` for genuinely hard turns, not routine file edits or summaries.
2. **If you use `Gemini Helium`, watch its default.** [The docs show Helium defaulting to `High`](https://antigravity.google/docs/models/), so set the effort explicitly if you switch.
3. **Run `/clear` before context gets large, e.g. past 150k–200k tokens.** Don't let an agentic session coast toward 480k tokens across unrelated tasks; a fresh session with a short handoff summary re-sends far less.
4. **Check `/usage` before launching headless batch runs.** Because even Google AI Pro enforces a hard weekly ceiling behind its 5-hour refresh, one heavy research session can eat the rest of the week for every other client sharing that account.
5. **Split workloads across tools.** If you need a fast, high-turn daily driver for routine edits and repo chores, don't spend a weekly Gemini 4 reasoning budget on it — route heavy reasoning to the frontier model and routine loops to a lighter or separately metered option.

The broader lesson is the same one behind every opaque AI subscription right now: when a vendor removes a fast, cheap model and moves users onto a heavier default with twice the context ceiling and no per-turn cost meter, "a few turns" stops being a meaningful unit of work. Twelve user prompts can quietly become 156 model calls and 32 million tokens — and, on my account in mid-December, that week ended with a lockout until Monday at 11:58 AM.

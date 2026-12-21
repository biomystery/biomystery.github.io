---
layout: post
reading: true
title: "Why Antigravity drains your quota in a dozen turns after 3.8 Flash left"
date: 2026-12-21
permalink: /blog/why-antigravity-drains-your-quota-in-a-dozen-turns/
tags: [agentic-ai, developer-tools, antigravity, observability]
---

For three weeks in November, [Google Antigravity](https://antigravity.google/) (`agy`) felt bottomless. I ran multi-hour agent loops on `gemini-3.8-flash-n` — up to 318 model calls in a single session — and never saw a rate limit once. Responses came back fast, tool loops stayed snappy, and I stopped thinking about quota.

Then Google removed Gemini 3.8 Flash from personal plans on November 30, and my CLI moved onto the Gemini 4 line (`gemini-4-hydrogen`). Within two weeks, the tool felt completely different: a handful of interactive turns, and suddenly `agy` was throwing `HTTP 429 RESOURCE_EXHAUSTED` with a multi-day lockout.

It is easy to chalk that up to "Google silently slashed Pro quota." Maybe they did — Google does not publish token budgets for Antigravity. Before guessing, I parsed my own local `agy` SQLite session databases (`~/.gemini/antigravity-cli/conversations/*.db`) and CLI logs (`log/cli-*.log`) from November 11 through December 21, 2026, and cross-referenced them with [Google's Antigravity documentation](https://antigravity.google/docs/plans/) and community reports.

The logs tell a sharper story. The sudden drain is not one bug — it is five compounding mechanisms hitting at once.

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
| Avg total latency / TTFT | 4.03 s / 1.72 s | 6.79 s / 3.13 s | **+68% / +82%** |
| HTTP 429 `RESOURCE_EXHAUSTED` | **0** | **Weekly bucket exhausted** | — |

One conversation on December 1 literally straddled the deprecation cutoff mid-thread: its first 16 LLM calls executed on `gemini-3.8-flash-n`, and call 17 silently shifted onto `gemini-4-hydrogen`.

![Per-call averages for gemini-3.8-flash-n versus gemini-4-hydrogen: uncached input, cached input, output tokens, and latency / time to first token](assets/01-flash-vs-model4-per-call.png)

*Figure 1. Average cost per LLM call, from the per-call records in my local `agy` session databases. Moving from `gemini-3.8-flash-n` to `gemini-4-hydrogen`, uncached input per call rose 4.1×, cached input 2.3×, and output 2.55×; average latency rose 68% and time to first token 82%.*

## What actually drained my quota this week

When an automated `agy -p` run failed on Monday morning, December 21 at 09:58 PT with:

```text
RESOURCE_EXHAUSTED (code 429): Individual quota reached.
Please upgrade your subscription to increase your limits. Resets in 1h59m27s.
```

my first instinct was that a single headless prompt had burned a 2-hour window. The CLI log (`cli-20261216_185557.log`) proved otherwise.

Rewind 62 hours to Friday night, December 18 at 19:13:19 PT. I cleared my session and sent one short prompt. It failed immediately:

```text
E1218 19:13:19.913742 ... Individual quota reached. Resets in 64h44m45s.
```

Add `64h44m45s` to Friday `19:13:19 PT` and you land on **Monday, December 21 at 11:58:04 PT**. Add Monday's `1h59m27s` to `09:58:37 PT` and you land on the exact same second: **11:58:04 PT**.

Monday morning's error was not a fresh burn. It was the tail end of a **7-day weekly lockout** triggered on Friday night.

And how much work had I actually done in that entire weekly window before hitting 100%? Exactly **two sessions**, both running `Gemini 4 Hydrogen (High)`:

1. **Dec 15 (diagramming session):** 4 user prompts → 42 LLM calls, 4.40M total prompt tokens (349k uncached, 4.05M cached), 59.8k output tokens, peak context 164k.
2. **Dec 16 & Dec 18 morning (literature research & HTML synthesis):** 8 user prompts → **114 LLM calls** (14.25 calls per user prompt), **27.67M** total prompt tokens (1.08M uncached, 26.59M cached), **181.3k** output tokens, peak context **481,935 tokens** — with 64 of 114 calls above 200k context and 22 calls above 400k.

Total work for the entire week: **12 user prompts** (156 LLM calls, 32.06M total prompt tokens, 241k output tokens). Compare that to my November 13 marathon on `gemini-3.8-flash-n`, where a single session ran **318 LLM calls** (34.44M total prompt tokens, 137k output tokens) with zero throttling.

Even more telling: six seconds after hitting the 429 on Friday night, I ran `/model` and switched to `Gemini Helium (High)`. Retrying at 19:13:51 and 19:14:13 PT returned the exact same `Resets in 64h44m13s` lockout. **Hydrogen and Helium draw from the same weekly quota bucket.**

![All 19 saved agy sessions from Nov 11 to Dec 21, 2026, showing prompt tokens per session, the Nov 30 Flash removal, the Dec 1 mid-thread switch, and the Dec 18 weekly-ceiling lockout](assets/03-session-timeline-and-lockout.png)

*Figure 2. Every saved `agy` session, colored by model, with bar height equal to the session's total prompt tokens (uncached + cached input). The November Flash sessions include a 318-call marathon with no rate limit. In the Gemini 4 era, the two Dec 15–18 sessions (12 user prompts, 156 calls, 32.06M prompt tokens on Hydrogen High) were followed by the first 429 on Fri Dec 18 at 19:13 PT, and every later attempt through Mon Dec 21 at 09:58 PT hit the same lockout ending Mon Dec 21 at 11:58 PT.*

## Five reasons Model 4 burns through quota so fast

Combining the local telemetry with [9to5Google's coverage of the November 30 removal](https://9to5google.com/2026/12/01/google-antigravity-argon-flash/), [Antigravity's model docs](https://antigravity.google/docs/models/), [Antigravity's plan docs](https://antigravity.google/docs/plans/), and [December 2026 developer forum reports](https://discuss.ai.google.dev/t/gemini-usage-quota-is-being-consumed-so-quickly/216601), five factors stack on top of each other:

### 1. The cheap workhorse model is gone on personal plans

On November 30, 2026, Google removed Gemini 3.8 Flash and Gemini 4 Argon from personal Antigravity plans to consolidate capacity around Gemini 4 Neon (and reset quotas on December 1 and December 5 as weekly active users hit 5 million, per [LimitDex's tracking](https://limitdex.com/antigravity-usage-limits)). According to [Antigravity's model availability matrix](https://antigravity.google/docs/models/), `Gemini 3.8 Flash` is now Enterprise-only. Personal plans — including my **Google AI Pro** account — are left with `Gemini Helium` and `Gemini Hydrogen`, both heavier Gemini 4-generation reasoning models with higher per-token quota weight than Flash.

### 2. Even Google AI Pro has a hard weekly ceiling behind its 5-hour refresh

[Google's Antigravity plans page](https://antigravity.google/docs/plans/) advertises 5-hour quota refreshes for Google AI Pro ($20/mo) and Ultra ($100–$200/mo) — *up to a weekly limit*. That second clause is easy to miss until you hit it. Even on my Google AI Pro account, once two heavy Model 4 sessions exhausted the weekly ceiling by Friday night, the 5-hour refresh stopped helping: I was locked out for nearly three days (`64h44m45s`) until the 7-day timer expired, which made Monday morning's attempt look like "one turn killed my quota."

### 3. A 2× larger context cap invites quadratic token burn

`gemini-3.8-flash-n` capped context at 256,000 tokens, forcing compaction before trajectories got out of hand. `gemini-4-hydrogen` doubled the ceiling to 512,000 tokens. In an agentic loop where every tool call re-sends the entire conversation history, doubling the context ceiling does not double token consumption — it multiplies it. In my December 16–18 session, 8 user prompts fanned out into 114 model calls, 22 of which carried more than 400,000 tokens of context each.

![Per-call context size for the Nov 13 Flash marathon and the Dec 16–18 Hydrogen High session, with dashed lines at the 256k and 512k context caps](assets/02-context-growth-quadratic-burn.png)

*Figure 3. Context sent on each LLM call (uncached + cached input). The Nov 13 Flash session climbed slowly, peaked at 255,541 tokens just under its 256k cap, compacted once, and ran on to 318 calls. The Dec 16–18 Hydrogen session climbed much faster toward its 512k cap, reaching 481,935 tokens; 64 of its 114 calls ran above 200k context and 22 above 400k.*

### 4. `High` thinking effort multiplies output and tool-loop burn

My CLI logs show that both December 15 and December 16–18 ran with `label="Gemini 4 Hydrogen (High)"`. [Google's model documentation](https://antigravity.google/docs/models/) explicitly separates reasoning effort into `Low`, `Medium` (default), `High`, and `Extra` (`xhigh`), and [community reports on the Google AI Developers Forum](https://discuss.ai.google.dev/t/gemini-usage-quota-is-being-consumed-so-quickly/216601) confirm that even paid Pro users running Hydrogen or Helium at `High` / `xhigh` exhaust their 5-hour limits in under two hours. Worse, Antigravity's [plans page](https://antigravity.google/docs/plans/) states that limits *"correlate with the amount of work done by the agent, which can differ from prompt to prompt"* — meaning multi-step tool retries (my Dec 16–18 session had 6 failed file-edit retries on top of 114 calls) silently eat quota.

### 5. Uncached input and output both expanded sharply

Even per individual call, `gemini-4-hydrogen` used **4.1×** as many uncached input tokens (14,655 vs. 3,538) and **2.55×** as many output tokens (1,129 vs. 443) as `gemini-3.8-flash-n`, while prompt cache hit rate dipped from 95.3% to 91.9%. Because uncached input and output tokens are priced far more heavily than cached reads in every modern LLM quota formula, a 4× jump in uncached input and a 2.5× jump in output dominates the effective bill.

## What local logs cannot prove

To keep this honest, here is what my local telemetry does **not** record:

- **Google's internal quota weights.** `agy` logs token counts locally, not the server-side quota-unit formula or the exact remaining percentage after each call (only the final 429 reset countdown is logged).
- **Whether promotional vs. standard Pro quotas differ.** My account is on a 1-year Google AI Pro plan; local logs record `authMethod=consumer` and the `64h44m45s` weekly-cap lockout, without printing the exact billing SKU.
- **Whether Google quietly tightened the weekly cap in mid-December.** Multiple [Google AI Developers Forum](https://discuss.ai.google.dev/t/severe-quota-drain-in-antigravity-google-ai-pro-both-gemini-and-claude-5h-weekly-limits-exhausted-in-minutes/214682) and [DEV Community](https://dev.to/its-tahir/antigravity-said-individual-quota-reached-so-i-mapped-the-quota-for-every-plan-and-tested-agys-257b) reports allege December quota reductions, but without published numbers, that remains unconfirmed by Google.

## Practical changes that actually save quota

Until Google restores a lightweight Flash-class tier for personal plans or publishes transparent token budgets, five concrete habits cut burn dramatically:

1. **Drop reasoning effort from `High` to `Medium` (or `Low`) by default.** Reserve `--effort high` / `xhigh` for genuinely hard architectural or debugging turns, not routine file edits or summaries.
2. **Test `Gemini Helium` at `Medium` (watch its default).** Google claims [Helium uses up to 30% less quota per task than Hydrogen](https://limitdex.com/antigravity-usage-limits), *but* [the docs note Helium defaults to `High` thinking](https://antigravity.google/docs/models/) — so explicitly set `--effort medium` or `--effort low` if you switch.
3. **Run `/clear` aggressively before context crosses 150k–200k tokens.** Do not let an agentic session coast to 480k tokens across unrelated tasks; a fresh session with a 20-line handoff summary costs a fraction of re-sending 400k tokens 22 times.
4. **Check `/usage` before launching headless batch runs.** Because even Google AI Pro enforces a hard weekly cap behind its 5-hour refresh, one heavy research session can wipe out the rest of the week for every other script sharing that account.
5. **Split workloads across tools.** If you need a fast, high-turn daily driver for routine edits and repo chores, do not burn a weekly Gemini 4 reasoning bucket on it — route heavy reasoning to the frontier model and routine loops to a cheaper or separately metered CLI.

The broader lesson is the same one behind every opaque AI subscription right now: when a vendor removes a fast, cheap model and moves users onto a heavier default with twice the context ceiling and no per-turn cost meter, "a few turns" stops being a meaningful unit of work. Twelve user prompts can quietly become 156 model calls and 32 million tokens — and lock you out until Monday at 11:58 AM.

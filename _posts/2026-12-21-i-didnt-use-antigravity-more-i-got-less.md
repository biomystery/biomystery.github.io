---
layout: post
reading: true
title: "I didn't use Antigravity more. I just got less."
date: 2026-12-21
permalink: /blog/i-didnt-use-antigravity-more-i-got-less/
image: /assets/posts/2026-12-21-i-didnt-use-antigravity-more-i-got-less/banner.webp
tags: [agentic-ai, developer-tools, antigravity, observability, quota]
contributions:
  - role: Idea & data
    name: Frank Cheng (local agy session logs)
  - role: Draft
    name: Grok
  - role: Review
    name: Claude
  - role: Data analysis & restructure
    name: Frank Cheng & Claude
  - role: Figures (v1.1 vector diagram)
    name: Grok Bot (Blog Editorial Team)
  - role: Banner & publishing mechanics
    name: "[Muse](https://muse.ai/join) (invite code Q6074K)"
revisions:
  - version: "v1.1"
    date: "2026-12-24"
    note: "Added a blog-themed vector timeline and causal-elimination diagram summarizing how local logs rule out heavier usage."
  - version: "v1.0"
    date: "2026-12-21"
    note: "Initial publication."
    commit: "19dae6e"
---

For months, [Google Antigravity](https://antigravity.google/) (`agy`) on Gemini 3.8 Flash felt bottomless, and I stopped thinking about quota. Then Google removed Flash from personal plans on November 30, my CLI moved to Gemini 4 Hydrogen, and the difference was obvious: a few prompts, then an error and a lockout lasting days.

Was I using it more, or was I getting less? I went to my own logs to find out.

**My answer: I was getting less.** I didn't send more prompts, and each prompt didn't use more tokens. The same subscription now stops me after about a quarter of the tokens it once let me use in a week. Google publishes neither the size of the weekly limit nor how much each model counts against it, so the only way I could see this was to measure it myself.

I also lost the model that suited most of my work. Flash was fast, cheap on quota, and good enough for everyday reading, writing, and reasoning over text. That option is gone.

## How I checked

`agy` saves every conversation in a local database that records the model, tokens, and timing of each model call. I analyzed all my saved conversations from August 26 to December 21, 2026: about 10,500 model calls. Those conversations survive because I archive my coding-agent sessions myself — [session-archiver](https://biomystery.github.io/blog/archiving-five-ai-coding-agents/), the tool I built for exactly this, collected the data behind this post. I compared the numbers with [Google's plan docs](https://antigravity.google/docs/plans/). To see what I had used Flash for, I also had an agent sort my prompts by type of task.

## The lockout was a weekly limit, not one bad prompt

On Monday, December 21, a single automated prompt failed:

```text
RESOURCE_EXHAUSTED (code 429): Individual quota reached.
Resets in 1h59m27s.
```

Code 429 is the error the service returns when your quota is used up. It looked as if one prompt had burned a two-hour allowance. But the first 429 had come on Friday evening, with `Resets in 64h44m45s`. Add each countdown to its own timestamp and both land on the same second: Monday, 11:58:04 a.m. It was one lockout, 2.7 days long.

Switching to another model, Gemini Helium, gave the same error and the same reset time. So this was a limit on the whole account. Google's docs describe it in half a sentence: Pro quota is "refreshed every five hours *until the weekly limit is reached*."

## I hit it with far less usage

If I had simply worked harder that week, the lockout would make sense. I hadn't.

**Table 1**
{: .kicker}

*Usage in Seven-Day Windows Before and After the Model Change*
{: .note}

| Measure | Typical Flash week | Busiest Flash week | Lockout week (Hydrogen) |
| --- | ---: | ---: | ---: |
| User prompts | 52 | 100 | 25 |
| Model calls | 751 | 1,374 | 233 |
| Prompt tokens | 77M | 161M | 39M |
| Locked out | No | No | Yes, on day 5 |

*Note.* Every column covers a seven-day window starting Monday at 11:58 a.m. PT. Typical = median of the 12 windows from August 31 to November 23. Busiest = the window starting September 7. Lockout week = the window starting December 14; its use stops on day 5 because I was locked out, and its prompt count excludes refused prompts. Prompt tokens include cached and uncached input. "No" means no quota error appears in my saved conversations.
{: .note}

By Friday I had sent half as many prompts as in a typical Flash week and used a quarter of the tokens of my busiest one. Figure 1 shows that this wasn't one odd comparison: I went past 39M tokens in 11 of the 13 Flash weeks without a recorded lockout.

**Figure 1**
{: .kicker}

*Prompt Tokens per Seven-Day Window, August 24 to December 21, 2026*
{: .note}

![Bar chart of prompt tokens per seven-day window. Flash weeks range from 25 to 161 million tokens. The three Hydrogen weeks are 37, 41, and 39 million, and the last one ends in a lockout.](/assets/posts/2026-12-21-i-didnt-use-antigravity-more-i-got-less/02-session-timeline-and-lockout.png)

*Note.* The dashed line marks the lockout week's total (39M). The window boundary is known only for the last bar, from the error countdown; earlier windows reuse the same weekday and time. The first two windows include Gemini 3.7 Flash.
{: .note}

## The prompts weren't heavier either

The next suspect was the new model. Maybe Hydrogen simply uses more tokens to do the same work. Per call, it does. Per prompt, it doesn't.

**Table 2**
{: .kicker}

*Average Token Use and Speed by Model*
{: .note}

| Measure | Gemini 3.8 Flash | Gemini 4 Hydrogen | Ratio |
| --- | ---: | ---: | ---: |
| *Per model call* | | | |
| Input tokens | 99,988 | 175,986 | 1.8 |
| Output tokens | 616 | 1,155 | 1.9 |
| Time to first token (s) | 1.15 | 3.43 | 3.0 |
| Total response time (s) | 5.29 | 6.61 | 1.2 |
| *Per user prompt* | | | |
| Model calls | 15.7 | 7.3 | 0.5 |
| Input tokens | 1.56M | 1.35M | 0.9 |

*Note.* Flash: 9,282 calls, September 2 to November 23. Hydrogen: 664 calls, November 30 to December 18. The periods differ in length, so the table shows averages, not totals. Per-prompt rows use only conversations that stayed on one model. The tasks differed, so this is not a controlled test. Ratio = Hydrogen divided by Flash.
{: .note}

Each Hydrogen call was bigger and slower, partly because it allows twice the context (512k tokens against 256k), so conversations grow longer before they are compacted. But it made half as many calls per prompt, and the two roughly cancel out. Heavier calls are real, but they don't explain the lockout.

## So what changed?

More work is ruled out, and so are heavier prompts. In the logs I have, that leaves two explanations:

1. **Each Hydrogen token counts for more.** If the weekly limit stayed the same size, Hydrogen must cost at least four times as much quota per token as Flash did. Measured by output tokens instead, it is at least three times.
2. **The weekly limit got smaller.** [Forum users suspect this](https://discuss.ai.google.dev/t/sudden-3x-4x-faster-weekly-quota-consumption-on-google-ai-pro-in-antigravity/210779), and one thread reports quota draining three to four times faster in December.

I can't tell which, and it may be both. For me as a user the result is the same: the plan's name and price stayed put while the work it covers shrank.

**Figure 2**
{: .kicker}

*Timeline and Causal Elimination From Local Antigravity Logs*
{: .note}

![Timeline from Flash to Hydrogen and the same 2.7-day lockout, with a causal-elimination diagram: lighter usage and heavier prompts are ruled out by the logs, leaving two explanations the logs cannot separate](/assets/posts/2026-12-21-i-didnt-use-antigravity-more-i-got-less/i-didnt-use-antigravity-more-i-got-less-diagram.png)

*Note.* How I got from the question to the answer. In my own agy logs, the lockout week was lighter than a typical Flash week, and Hydrogen prompts were not heavier. That leaves two explanations the logs cannot separate; either way, the same plan now covers less work.
{: .note}

Three things could weaken this conclusion:

- **Usage I can't see.** The limit covers the whole account, and my logs cover only the CLI.
- **Two earlier Hydrogen weeks didn't lock me out,** at 37M and 41M tokens. Google [reportedly reset quotas](https://limitdex.com/antigravity-usage-limits) around December 1 and 5, which may be why.
- **One lockout is one data point.** Others describe [the](https://discuss.ai.google.dev/t/hydrogen-is-draining-my-usage/209907) [same pattern](https://discuss.ai.google.dev/t/severe-quota-drain-in-antigravity-google-ai-pro-both-gemini-and-claude-5h-weekly-limits-exhausted-in-minutes/214682), but those are anecdotes, not measurements.

## Another $20 plan went further

Maybe every AI plan feels like this now. I had one direct comparison: in the same seven days, I was also using Claude Code on a personal Claude Pro plan. Both plans list at [about](https://limitdex.com/antigravity-usage-limits) [$20 a month](https://claude.com/pricing).

**Table 3**
{: .kicker}

*Two Plans at a Similar List Price Over the Same Seven Days*
{: .note}

| Measure | Google AI Pro (agy) | Claude Pro (Claude Code) |
| --- | ---: | ---: |
| User prompts | 25 | 120 |
| Model calls | 233 | 789 |
| Prompt tokens | 39M | 98M |
| Output tokens | 0.32M | 0.93M |
| Longest lockout | 2.7 days | 2.1 hours |
| Weekly limit reached | Yes | No |

*Note.* Both columns cover December 14 to 21, 2026, starting Monday at 11:58 a.m. PT. `agy` ran Gemini 4 Hydrogen; Claude Code ran almost entirely on Opus 5.5. Prompt tokens include cached and uncached input. The two companies count tokens differently and the tasks differed, so small differences mean little. Prompt counts are approximate.
{: .note}

Claude Code did hit a limit that week, on Wednesday evening. But it was the five-hour kind, and I was working again about two hours later. By the end of the week it had handled 2.5 times the prompt tokens and nearly three times the output, without reaching its weekly limit, so its real ceiling is higher than this table shows.

This is one person's week, not a ranking of the two products. I also use Grok through Cursor and have no limit on record there, but Cursor doesn't log tokens, so I can't compare it fairly. And a disclosure: Claude did the data analysis for this post, including this table.

## Flash was fast, cheap, and good enough

The smaller allowance would matter less if I could still choose Flash. To see what I had used it for, I sorted every prompt I sent it by type of task.

**Figure 3**
{: .kicker}

*What I Asked Gemini 3.8 Flash to Do, by Type of Task*
{: .note}

![Horizontal bar chart of 560 prompts by task: notes and records 238, questions and advice 108, drafting and editing 90, reviewing and checking 49, tools and device setup 43, calendar, email, and files 32.](/assets/posts/2026-12-21-i-didnt-use-antigravity-more-i-got-less/04-flash-use-by-task.png)

*Note.* *N* = 560 prompts, September 2 to November 23, 2026. Each prompt has one label, assigned by an AI agent that read it, so the split is approximate. Another 46 short replies, such as "done" or "sent," are left out. Dark bars are text work.
{: .note}

Almost nine in ten were ordinary text work: keeping notes, answering questions, drafting, and checking documents. Little of that seems to need a frontier model. I had stronger models in other tools the whole time, and I still kept bringing this work to Flash. It was good enough. That is my experience, not a benchmark.

It was also fast and cheap. Flash started answering in 1.2 seconds on average, against 3.4 for Hydrogen, and an agent makes several calls per prompt, so the waiting adds up. Cheap here means quota, not dollars: in my busiest week I put 161M tokens through it with no recorded lockout.

Now that choice is gone. Google's [model list](https://antigravity.google/docs/models/) keeps 3.8 Flash for Enterprise, and it was [reportedly removed](https://9to5google.com/2026/12/01/google-antigravity-argon-flash/) to consolidate capacity around Gemini Neon. So a two-line edit to a note now draws on the same tight weekly limit as a hard research question.

A newer model is not an upgrade for work the old one already did well. What I want back is not more power but a choice: a fast, cheap model for routine work, and a strong one for when I need it.

## What I do differently

- **Check `/usage` before any long or automated run.** One heavy session can use up the week for everything on the account.
- **Start fresh sooner.** Every call re-sends the conversation, so I `/clear` with a short handoff note at around 150k–200k tokens. One session that I let grow to 482k used 71% of that week's tokens.
- **Save Hydrogen for work that needs it.** Without Flash, routine edits are better done in another tool.

## The point

A subscription with an unpublished limit can shrink without anyone announcing it. The price stays the same, the plan keeps its name, and all you notice is that you run out sooner. And when the fast, cheap model disappears too, you can't even stretch what is left by matching the model to the task.

If you depend on one of these tools, keep your own usage log. Without one, you can't tell whether you used more or got less.

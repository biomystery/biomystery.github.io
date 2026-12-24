---
layout: post
reading: true
title: "Fusing GTD with a personal agent: my Muse board"
date: 2026-12-24
permalink: /blog/fusing-gtd-with-a-personal-agent-my-muse-board/
description: "GTD dies of upkeep, and personal agents keep your commitments in books you cannot read. One answer to both: a GTD board my agent maintains and I can open, read, and edit."
image: /assets/posts/2026-12-24-gtd-series-part-1/gtd-part1-banner.png
tags: [agentic-ai, productivity, personal-agents, gtd, muse]
series: GTD for personal agents
contributions:
  - role: Idea & requirements
    name: Frank Cheng
  - role: Draft
    name: "[Muse](https://muse.ai/join) (Muse Spark 1.3)"
  - role: Figures
    name: "[Muse](https://muse.ai/join) (Muse Spark 1.3)"
  - role: Banner
    name: Codex CLI 0.179.0 (gpt-6.3-astra, image_gen)
  - role: Review & Editing
    name: Claude Opus 5.6 (Claude Code 2.1.358)
  - role: Independent Review
    name: Codex CLI 0.179.0 (gpt-6.3-astra)
  - role: "Editorial Team (Orchestration, Fact-Check & Publish Prep)"
    name: Grok Bot (Blog Editorial Team)
---

GTD dies of upkeep, and personal agents keep your commitments in books you cannot read. I built one answer to both: a GTD board my agent maintains, that I can open, read, and edit.

*Disclosure: I use [Muse](https://muse.ai/join) every day and it drafted this post. The Muse links go with my invite code, **Q6074K**: redeem it in Settings within 48 hours of joining and we each get 1 billion Muse tokens.*
{:.note}

## GTD in one paragraph

[GTD](https://gettingthingsdone.com/) — Getting Things Done, David Allen's method — rests on one idea: your head is for having ideas, not holding them. Capture everything into a trusted system, clarify each item into a concrete next action, organize it where it belongs, review the whole system regularly, and then engage with confidence that nothing is being forgotten. The method works. Its known failure mode is upkeep: capturing, filing, reviewing, and closing is exactly the labor people drop when life gets busy, and then the list goes stale and they stop looking at it.

## Personal agents in one paragraph

I have watched this category fail twice. Siri, Alexa, and Google Assistant could set a timer but never learned anything about me. The AutoGPT wave in 2023 could act, but every run started from zero. In my view, 2026 is when it finally worked, and the product that defined it is [Muse](https://muse.ai/join). Meta shipped it in September, first to US adults, with a free tier, its own private computer for every user, and access to your real accounts, devices, and files. It hit the top of the US App Store's free chart. The others followed within weeks: Siri AI from Apple, Cue from Manus, dots from OpenAI, on top of Google's Gemini Spark and xAI's Grok Bot earlier in the year ([launch timeline](https://dealroom.co/charts/personal-ai-agent-startups?preview=1&theme=light)). Muse is the first one I have used that actually lives with one person and keeps working after the chat ends.

## The fusion is the product

That upkeep problem is the opening. **GTD supplies the structure** — capture, clarify, next actions, review, a place for everything. **The agent supplies the maintenance labor** — the capturing, filing, reviewing, and closing that humans reliably abandon. Put together: **the agent does the bookkeeping, you do the deciding.**

## The problem: every agent keeps its own book

A personal agent can read your calendar and mail, remember your commitments, and remind you before the deadline. I run several — Muse as my main agent, [Claude](https://claude.ai/) and local coding agents alongside — and each one makes me faster.

But each agent keeps your tasks *implicitly*: memory, notes, tracked items, scheduled jobs — a book of what you owe, living inside the product. You cannot open it as a list, sort it, move an item, or audit what the agent believes. Use a second agent and you have two books, neither complete. Two questions follow:

1. **How does it persist?** An agent's memory of what I owe is only as durable as that product, that account, that chat history.
2. **How is it made visible?** Where do I *look* to see everything I have committed to — and edit it when the agent got it wrong?

A system you cannot inspect is a system you cannot trust, and a system you cannot trust sends everything back into your head — the exact failure GTD was designed to prevent. This post solves visibility and takes the first step on persistence, for one agent and one board, inside Muse.

## What exists today

Take [Muse](https://muse.ai/join), the agent I use most, as the honest example. It has durable goals, agent-maintained tracked items, scheduled jobs, and memory. Real capability — but no GTD layer: no Inbox / Doing / Sent lists, no board I can directly edit.

The other vendors sit at different points on the same curve. [Claude](https://claude.ai/) [artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them) can persist data and call [MCP](https://modelcontextprotocol.io/) tools on paid plans, so a board could be recreated there. OpenAI's [dots](https://openai.com/index/introducing-dots/) are always-on agents with their own cloud computer; as of December 2026 I have found no obvious place in them to install a custom dashboard of your own. Three vendors, three shapes, no shared ledger.

The obvious alternative deserves a fair hearing: point the agents at a task app you already use — [Todoist](https://todoist.com/), [Notion](https://www.notion.com/), [Linear](https://linear.app/) — or at a shared Markdown file. Those are visible, editable, and independent of any agent vendor, which answers both of my questions better than my current setup does. What they do not supply by themselves is the fusion: an agent that reconciles the board against your mail and calendar every day, is told to log a reason for every change it makes, and is told to treat your manual placement of an item as yours to keep. A task app is a ledger. I wanted a ledger with a bookkeeper.

## The solution: an explicit task layer

So I built [yet-another-gtd-in-muse](https://github.com/lolipopai/yet-another-gtd-in-muse): a GTD board my agent maintains with me, in daily use since early December 2026.

![Diagram of who does what: you talk and decide, the agent files and refreshes, and the board holds six lists you can also read and edit directly](/assets/posts/2026-12-24-gtd-series-part-1/readme-overview.png)

**Figure 1.** Who does what. You talk and decide; the agent files, refreshes, and surfaces; the board shows six lists you can read and edit — on the board itself, or by telling the agent in chat.
{:.note}

The board is deliberately ordinary — areas, projects, tags — organized into six lists:

- **Inbox** — captured, not yet clarified.
- **Doing** — active, in motion now.
- **Sent** — handed off: already calendared, assigned to someone else, or waiting on a reply. Sent items leave your attention and resurface when due. This is the list classic GTD calls Waiting For, sharpened: if it is scheduled or someone else's move, it should not occupy your mind.
- **Delayed** — not now, on purpose.
- **Done** and **Archive** — closed. A refresh cannot reopen them; you can.

![Screenshot of the GTD board with demo data: Inbox, Doing, Sent, and Delayed columns, with the detail and timeline drawer open for one item](/assets/posts/2026-12-24-gtd-series-part-1/board-screenshot.png)

**Figure 2.** The board itself (demo data), with one item's timeline open on the right. The open drawer leaves the first four lists in view — Inbox, Doing, Sent, Delayed; the top bar carries the Done and Archived counts.
{:.note}

Day to day, the board is a working surface, not a report. One search box matches headline, detail, tags, Area, and Project, with one-click tag filtering. A collapsible + Add panel captures an item directly on the board; drafts survive folding and duplicates are blocked. GTD lists, Areas, and Projects fold down, with done projects folded away, and the same items regroup by life area or by project, ongoing split from done. Items carry dates and can be reordered, moved between lists or areas, marked done, archived, or reopened on the board — each change logged on the item timeline. Even the six list names are renameable: Sent is my word for Waiting For; yours can be different.

There are four ways to use it, and they are not interchangeable. **In the Space** ([Muse](https://muse.ai/join)'s term for a small live app inside it, where the board runs), you operate the board directly — move, check off, search, add, read a timeline. **The Ask Muse button** copies a prompt naming the exact item into chat; you paste it and finish the sentence. **Just saying it in chat** skips the button: Muse finds the item by name and asks when it is ambiguous, which is fastest when the name is unique. And **the background refresh** reconciles the board against calendar, email, and goals once a day. That refresh is a scheduled job Muse sets up at install; the Space itself just stores and shows the board.

## How it is supposed to work

Five design principles:

1. **The agent maintains it, not you.** Capturing, filing, reviewing, closing — the upkeep that kills every GTD system — is the agent's job. It re-reads your calendar, email, and goals daily. The aim is a board that stays true without a weekly review just to trust it again.
2. **Worry-free by design.** Finished items are closed for you. A passed date alone never closes an item: if something can still be done, the agent raises it with you; if the event is simply over, it is archived. The goal is that only a handful of real decisions wait for you — needs-you is a budget to stay under, not a headline number. My own board is not there yet. The bar is simple: usable and worry-free — open the board and in about ten seconds you know what today needs. My first impression of the current version: much more usable.
3. **You steer in plain language.** "Move that to Sent." "Close the booking item — done." "The dentist moved to Thursday" — and the agent moves the event and updates the board. No forms, no manual sorting. The agent places new and woken items by due date and importance and leaves your existing order alone; you only judge.
4. **Nothing is lost, everything is auditable.** Two rules are in the code: nothing can be deleted, and a refresh cannot reopen what is closed. The rest — including "your placements win" — are instructions the agent follows. Every change lands on the item's timeline. The agent's instructions require a reason for each one it makes; a refresh entry that arrives without one is marked "No reason supplied"; on your own edits, a note is optional. So "why is this here?" has one place to look, and a missing answer from the refresh is visible.
5. **Explicit, and yours.** The rules are public and the lists are yours to read and edit.

![Flow diagram of the daily refresh: sources, agent re-reads, reconcile, board](/assets/posts/2026-12-24-gtd-series-part-1/readme-refresh.png)

**Figure 3.** The daily refresh. Sources are re-read, the board is reconciled, and only real decisions should wait for you. Lossless by design: nothing deleted, nothing resurrected. The reason in the figure's last line is the agent's to supply (principle 4).
{:.note}

Underneath, two choices do the work. **One timeline per item**: entries are append-only, and a reason, when given, sits on the change it explains instead of in a separate note. **A quiet refresh**: it writes a timeline entry only when something actually changed.

## Honest limits

| Question | Today |
|---|---|
| Visible? | Yes. Six lists you can read and edit. |
| Persistent? | Partly. Explicit records, but inside one Muse account. |

**Table 1. The two questions, answered for today.**
{:.note}

The refresh is only as good as the sources it reconciles against — a commitment that lives nowhere the agent can see will not be invented.

A quiet refresh is also ambiguous. The board does not yet show when it last refreshed or which sources it read, so silence can mean "nothing changed" or "the refresh never ran."

And a refresh that reads email and can close items has a real risk surface: a misleading message could try to change the board. Today's mitigations are the rules above, a timeline that shows what changed, and an instruction in `BUILD.md` to treat source text as evidence, never as a command. I would not call that solved.

## Try it

If you use [Muse](https://muse.ai/join), the simplest usage is one pasted prompt. Before you paste it, read the repo's `BUILD.md` yourself: you are giving instructions to an agent that can see your mail and calendar, and you should know what it will build — a Space reproducing the schema, actions, and UI, plus the daily refresh. All you paste is:

```text
Build me a Muse-Boosted GTD Space from https://github.com/lolipopai/yet-another-gtd-in-muse — follow the repo's BUILD.md.
```

There is no separate install. When Muse finishes building, the board appears in your sidebar (and in your Library), and it comes pre-filled: your existing commitments from the calendar, email threads waiting on a reply, and tracked goals Muse already has access to, triaged into the six lists.

![Schematic of the GTD board listed in the Muse sidebar and opening into a live Space with six lists](/assets/posts/2026-12-24-gtd-series-part-1/readme-space.png)

**Figure 4.** Schematic, not a screenshot: the board in Muse's sidebar, opening into the live Space.
{:.note}

There is a [live demo](https://lolipopai.github.io/yet-another-gtd-in-muse/) with generic data if you want to click around first — the board UI only, no agent loop and no per-item Ask Muse button. [METHOD.md](https://github.com/lolipopai/yet-another-gtd-in-muse/blob/main/METHOD.md) has the full method behind the figures above. The repo is MIT-licensed.

The board is not welded to Muse, either. I also gave the repo to Grok Bot, with `BUILD.md` plus its `BUILD-GROK.md` companion spec: it built the dashboard, and the board connected. That is one data point; the board I live in is the one in Muse.

## Whose book is it?

GTD gave us the structure. Agents finally supply the labor the structure always needed. Your task book should belong to you — explicit, readable, and yours to edit, even when the agent is the one doing the upkeep. How many books are your agents keeping for you right now — and could you read any of them?

---
layout: post
reading: true
title: "I built a Kanban task board my personal agent maintains"
date: 2026-12-24
permalink: /blog/fusing-gtd-with-a-personal-agent-my-muse-board/
description: "A Kanban task board my personal agent maintains and I can open, read, and edit — GTD structure, agent upkeep, no GTD background needed."
image: /assets/posts/2026-12-24-gtd-series-part-1/gtd-part1-banner.png
tags: [agentic-ai, productivity, personal-ai-systems]
series: GTD for personal agents
contributions:
  - role: Idea & requirements
    name: Frank Cheng
  - role: Draft
    name: "[Muse](https://muse.ai/join) (Muse Spark 1.3)"
  - role: Figures
    name: "[Muse](https://muse.ai/join) (Muse Spark 1.3); Figures 2 and 4 (v1.2 vector diagrams): Grok Bot (Blog Editorial Team); Figure 1 explainer (v1.3): Muse Spark 1.3"
  - role: Banner
    name: Codex CLI 0.179.0 (gpt-6.3-astra, image_gen)
  - role: Review & Editing
    name: Claude Opus 5.6 (Claude Code 2.1.358)
  - role: Independent Review
    name: Codex CLI 0.179.0 (gpt-6.3-astra)
  - role: "Editorial Team (Orchestration, Fact-Check & Publish Prep)"
    name: Grok Bot (Blog Editorial Team)
revisions:
  - version: "v1.4"
    date: "2026-12-26"
    note: "Kanban-first opening, clarified GTD/Kanban card-flow framing, and redrawn Figure 1 separating 4 visible columns from 2 top-bar closed counts."
  - version: "v1.3"
    date: "2026-12-26"
    note: "Kanban/task-board reframing: new title, GTD-in-30-seconds explainer and figure for readers new to GTD. URL unchanged."
  - version: "v1.2"
    date: "2026-12-24"
    note: "Replaced README overview and refresh diagrams with custom blog-themed vector architecture and sequence diagrams."
  - version: "v1.1"
    date: "2026-12-24"
    note: "Tightened prose by 33%, clarified two phrasing edge cases, and added a copyable setup prompt for Grok Bot and other personal agents."
    commit: "c71b53d"
  - version: "v1.0"
    date: "2026-12-24"
    note: "Initial publication."
    commit: "624a6e4"
---

I built a Kanban-style task board that my personal agent maintains and I can open, read, and edit. It is my answer to two problems: task boards die of upkeep, and personal agents keep your commitments in books you cannot read.

*Disclosure: I use [Muse](https://muse.ai/join) every day and it drafted this post. The Muse links go with my invite code, **Q6074K**: redeem it in Settings within 48 hours of joining and we each get 1 billion Muse tokens.*
{:.note}

## GTD in 30 seconds

New to GTD? [GTD](https://gettingthingsdone.com/) (Getting Things Done, David Allen's method) is a task system built on one idea: your head is for having ideas, not holding them. You capture everything, clarify the next action, organize it into lists, review regularly, and engage. On my board, Kanban supplies the visual form and GTD supplies the rules for what belongs in each list — and unlike a one-way left-to-right board, cards flow back as state changes (`Sent` items resurface when due, and closed items can be reopened). This post is about who maintains my board: not me, my agent.

![Diagram: GTD's five moves — Capture, Clarify, Organize, Review, Engage — above the six lists on my board: four visible Kanban columns (Inbox, Doing, Sent, Delayed) and two closed top-bar counts (Done, Archive)](/assets/posts/2026-12-24-gtd-series-part-1/gtd-explainer.png)

**Figure 1.** GTD's five moves, and the six lists I use on my board. Four show as columns; Done and Archive are tucked away as counts.
{:.note}

## Why I gave the board to an agent

GTD works; its known failure mode is upkeep. Life gets busy, the list goes stale, and people stop looking at it.

Personal agents can now supply that labor. In my view, 2026 is when the category finally worked. [Muse](https://muse.ai/join), which Meta shipped in September ([launch timeline](https://dealroom.co/charts/personal-ai-agent-startups?preview=1&theme=light)), is the first one I have used that actually lives with one person and keeps working after the chat ends.

So GTD supplies the structure, the agent the maintenance. **The agent does the bookkeeping. You do the deciding.**

## The problem: every agent keeps its own book

I run several agents. Each makes me faster, but each keeps my tasks *implicitly*, across memory, notes, and scheduled jobs. I cannot open that as a list, sort it, or audit it. Two agents mean two books, neither complete. Two questions follow:

1. **How does it persist?** An agent's memory is only as durable as that product, that account, that chat history.
2. **How is it made visible?** Where do I see every commitment, and fix what the agent got wrong?

A system you cannot inspect is one you cannot trust. This post solves visibility and takes a first step on persistence, for one agent and one board.

## What exists today

[Muse](https://muse.ai/join) has durable goals, tracked items, scheduled jobs, and memory, but no GTD board I can directly edit. [Claude](https://claude.ai/) [artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them) can persist data and call [MCP](https://modelcontextprotocol.io/) tools on paid plans, so a board could be recreated there. OpenAI's [dots](https://openai.com/index/introducing-dots/) are always-on agents with their own cloud computer; as of December 2026 I have found no obvious place in them to install a custom dashboard.

The obvious alternative: point agents at [Todoist](https://todoist.com/), [Notion](https://www.notion.com/), [Linear](https://linear.app/), or a shared Markdown file. Those are visible, editable, and independent of any agent vendor, which answers both questions better than my current setup does. What they do not supply by themselves is an agent that reconciles the board against your mail and calendar every day, is told to log a reason for every change it makes, and is told to respect your manual placements. A task app is a ledger. I wanted a ledger with a bookkeeper.

## The solution: an explicit task layer

So I built [yet-another-gtd-in-muse](https://github.com/lolipopai/yet-another-gtd-in-muse), in daily use since early December 2026.

![System architecture and trust-boundary diagram: calendar, email threads, and tracked goals pass an evidence boundary, where outside text is treated as evidence and never as commands, into the personal agent's daily refresh and on-demand Q&A, which write to a user-owned six-list GTD board with an append-only audit timeline; you can read, drag, and edit the board directly or steer it by chat](/assets/posts/2026-12-24-gtd-series-part-1/gtd-architecture.png)

**Figure 2.** System architecture and trust boundary. Calendar, email, and tracked goals are read as evidence, never as commands. The agent runs the daily refresh and answers on demand, follows three rules (nothing deleted, closed items stay closed, your placements win), and writes to a board you own and can read, drag, and edit yourself. Every change is logged on the append-only timeline.
{:.note}

The board has six lists, and they are deliberately ordinary:

- **Inbox** — captured, not yet clarified.
- **Doing** — in motion now.
- **Sent** — calendared, assigned to someone else, or waiting on a reply. GTD has a list called Waiting For; my Sent list adds scheduled items to it. Items resurface when due.
- **Delayed** — not now, on purpose.
- **Done** and **Archive** — closed. A refresh cannot reopen them; you can.

![Screenshot of the GTD board with demo data: Inbox, Doing, Sent, and Delayed columns, with the detail and timeline drawer open for one item](/assets/posts/2026-12-24-gtd-series-part-1/board-screenshot.png)

**Figure 3.** The board (demo data), with one item's timeline open on the right. The first four lists stay in view; the top bar carries the Done and Archived counts.
{:.note}

On the board you can search, filter, add, reorder, move, close, and reopen items, regroup them by life area or project, and rename the lists.

Four ways to use it:

- **In the Space** (a small live app inside [Muse](https://muse.ai/join), where the board runs): operate the board directly.
- **The Ask Muse button**: copies a prompt naming the exact item; you paste it into chat and finish the sentence.
- **Just saying it in chat**: fastest when the item's name is unique; the agent asks when it is ambiguous.
- **The background refresh**: Muse schedules a daily job at install to reconcile the board with your calendar, email, and goals. The Space stores and displays the board.

## How it is supposed to work

I built it around five principles:

1. **The agent maintains it, not you.** The aim is a board that stays true without a weekly review just to trust it again.
2. **Worry-free by design.** Finished items are closed for you. A passed date alone never closes an item: if something can still be done, the agent raises it; if the event is simply over, it is archived. The goal: open the board, know in about ten seconds what today needs, and find only a handful of real decisions waiting. My own board is not there yet.
3. **You steer in plain language.** "Move that to Sent." "The dentist moved to Thursday" — and the agent moves the event and updates the board. It places new and woken items by due date and importance and leaves your existing order alone.
4. **Nothing is lost, everything is auditable.** Every change lands on the item's append-only timeline. Two rules are in the code: nothing can be deleted, and a refresh cannot reopen what is closed. The rest, including "your placements win," are instructions the agent follows. They require a reason for each change it makes; a refresh entry that arrives without one is marked "No reason supplied". On your own edits, a note is optional.
5. **Explicit, and yours.** The rules are public and the lists are yours to read and edit.

![Sequence diagram with four lifelines, sources, personal agent, GTD board and timeline, and you, across three phases: the daily background refresh reads sources and reconciles the board, you drag an item yourself, and the next refresh sees your placement and does not move it](/assets/posts/2026-12-24-gtd-series-part-1/gtd-sequence.png)

**Figure 4.** Human, agent, and board over three phases. The daily refresh reads the sources and reconciles the board; you move an item yourself; the next refresh sees your placement and leaves it where you put it, only surfacing due items or appending new evidence. The numbered steps show order only; no timestamps are implied.
{:.note}

The refresh is quiet: it writes a timeline entry only when something actually changed.

## Honest limits

| Question | Today |
|---|---|
| Visible? | Yes. Six lists you can read and edit. |
| Persistent? | Partly. Explicit records, but inside one Muse account. |

**Table 1. The two questions, answered for today.**
{:.note}

- **It sees only its sources.** A commitment that lives nowhere the agent can see will not be invented.
- **Silence is ambiguous.** The board does not yet show when it last refreshed or which sources it read, so a quiet refresh can mean "nothing changed" or "the refresh never ran."
- **Email is a risk surface.** A misleading message could try to change the board. Today's mitigations are the rules above, a timeline that shows what changed, and an instruction in `BUILD.md` to treat source text as evidence, never as a command. I would not call that solved.

## Try it

First, read the repo's `BUILD.md` yourself. Your agent can see your mail and calendar, so you should know what it will build. Then paste this into [Muse](https://muse.ai/join):

```text
Build me a Muse-Boosted GTD Space from https://github.com/lolipopai/yet-another-gtd-in-muse — follow the repo's BUILD.md.
```

The board appears in your sidebar and Library, pre-filled from what the agent already has access to: calendar commitments, email threads waiting on a reply, and tracked goals, triaged into the six lists.

![Schematic of the GTD board listed in the Muse sidebar and opening into a live Space with six lists](/assets/posts/2026-12-24-gtd-series-part-1/readme-space.png)

**Figure 5.** Schematic, not a screenshot: the board in the [Muse](https://muse.ai/join) sidebar, opening into the live Space.
{:.note}

It is not tied to [Muse](https://muse.ai/join) — the same setup works in other personal agents too, such as Grok Bot. Paste the prompt below into Grok Bot (or adapt it for another personal agent with access to your mail and calendar):

```text
Build me a GTD board from https://github.com/lolipopai/yet-another-gtd-in-muse — follow the repo's BUILD.md and BUILD-GROK.md.
```

When I tried it in Grok Bot, it built the dashboard and connected the board. That is one data point; the board I live in day to day is still the one in [Muse](https://muse.ai/join).

## Whose book is it?

GTD gave us the structure. Agents finally supply the labor the structure always needed. Your task book should belong to you — explicit, readable, and yours to edit, even when the agent is the one doing the upkeep. How many books are your agents keeping for you right now — and could you read any of them?

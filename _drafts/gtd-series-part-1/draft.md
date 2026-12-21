---
created: 2026-12-20
status: draft — not published
series: GTD for personal agents, Part 1 of 3
banner: ![[gtd-part1-banner.png]] (front-matter only when published)
---

# Your agents keep the book. You should be able to read it.

*Part 1 of a three-part series on a task system for personal agents. Part 2 extracts a vendor-neutral spec with a [Supabase](https://supabase.com/) backend; Part 3 connects a second agent to the same board.*

Personal-efficiency tools are genuinely good now. A [personal agent](https://en.wikipedia.org/wiki/Intelligent_agent) can read your calendar and mail, remember your commitments, chase the unanswered email, and remind you before the deadline. I run several of them — [Muse](https://muse.ai) as my main agent, [Claude](https://claude.ai/) and local coding agents alongside — and each one makes me faster.

But three questions kept bothering me, and no vendor answers them well yet:

1. **How does it persist?** （持续化） An agent's memory of what I owe is only as durable as that product, that account, that chat history.
2. **How is it made visible?** （显示出来） Where do I *look* to see everything I have committed to — and edit it when the agent got it wrong?
3. **How does it go cross-platform?** If I use three agents from three vendors, whose version of my task list is the real one?

This post is about the layer I built to answer those questions: an explicit, user-owned task board that sits *above* the agents, maintained by them, readable and editable by me. Today it runs inside [Muse](https://muse.ai) and you can install it with one copy-pasted prompt (at the end). Cross-platform is next, honestly not done yet — that is Part 2.

## The problem: every agent keeps its own book

Each [personal agent](https://en.wikipedia.org/wiki/Intelligent_agent) keeps your tasks *implicitly*. It has memory, notes, tracked items, scheduled jobs — a book of what you owe. But the book lives inside the product. You cannot open it as a list, sort it, move an item, or audit what the agent believes. And the moment you use a second agent, you have two books, and neither is complete.

![[gtd-part1-fig1-fragmented-books.png]]
*Every agent keeps its own implicit book. You stand in the middle with no single list to trust.*

The pain is concrete. The agent says "you have three things this week" — based on what? Did it close the item I finished yesterday? Is the thing I handed off last week still being watched, or did it fall out of memory? A system you cannot inspect is a system you cannot trust, and a system you cannot trust sends everything back into your head. That is the exact failure [GTD](https://gettingthingsdone.com/) was designed to prevent.

## Where things stand today

Take [Muse](https://muse.ai), the agent I use most, as the honest example. It has three layers: a Goals tab for durable milestones (a goal is active or completed, subgoals nest one level, there is no pause state), tracked items the agent maintains in the background, and scheduled jobs plus memory for reminders and context. That is real capability. What it does not have is a [GTD](https://gettingthingsdone.com/) layer: no Inbox / Doing / Sent lists, no board I can directly edit, and no join between long-term goals and daily tasks. The book exists; I just cannot read it as a book.

The other vendors are at different points on the same curve. [Claude](https://claude.ai/) [artifacts](https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them) can now persist data and call [MCP](https://modelcontextprotocol.io/) tools on paid plans, so a board like mine could be recreated there. OpenAI's [dots](https://openai.com/) are always-on agents with their own cloud computer, but there is no public API and no place to install a custom dashboard — you see an activity view of what the dot is doing, not your task board. Three vendors, three shapes, no shared ledger.

## The solution: an explicit task layer above the agents

So I built [yet-another-gtd-in-muse](https://github.com/lolipopai/yet-another-gtd-in-muse): a [GTD](https://gettingthingsdone.com/) board my agent maintains with me, in daily use since December 2026. The board is deliberately ordinary — areas, projects, tags — organized into six lists:

- **Inbox** — captured, not yet clarified.
- **Doing** — active, each with a next action.
- **Sent** — handed off: already calendared, assigned to someone else, or waiting on a reply. Sent items leave your attention surfaces and resurface when due. This is the list classic [GTD](https://gettingthingsdone.com/) calls Waiting For, sharpened: if it is scheduled or someone else's move, it should not occupy your mind.
- **Delayed** — not now, on purpose.
- **Done** and **Archive** — closed, permanent, never resurrected by a refresh.

![[gtd-part1-fig3-board-mock.png]]
*The board, with mock data. Six lists; Sent is handed off and out of attention until due.*

Three design choices do the work. First, **one timeline per item**: every change — created, moved, dated, closed — is an append-only entry with its reason attached, so "what changed and why" is one list to read, not a note field reconciled against a history. Second, **a daily refresh**: once a day the agent re-reads my calendars, mail, and goals and reconciles the board — new commitments filed, finished work closed, dates corrected. My own placements always win over the refresh, and a timeline entry is written only when something actually changed. Silence means nothing changed, so the board never quietly goes stale. Third, **steering by conversation**: I say "the class moved to next Saturday" and the agent moves the calendar event, updates the board, and logs the reason. An Ask Muse button on every item and tab turns anything on the board back into a chat with context attached.

![[gtd-part1-fig2-architecture.png]]
*Target architecture. The ledger in the middle — a vendor-neutral spec on [Supabase](https://supabase.com/), reached over [MCP](https://modelcontextprotocol.io/) — is Part 2, dashed because it is planned, not built.*

## Why GTD, and why an agent changes it

I have tried to run [GTD](https://gettingthingsdone.com/) many times. The method is not the problem: capture, clarify, organize, reflect, engage is a sound loop, and its core insight — a system you trust is a system you can stop carrying in your head — is right. The problem is upkeep. Every step of classic [GTD](https://gettingthingsdone.com/) is manual. Skip a week of reviews and the lists rot; once the lists are stale you stop trusting them; once you stop trusting them you are holding everything in your head again, with a task app as decoration.

The combination that works is **human judgment plus AI maintenance** — [GTD](https://gettingthingsdone.com/)'s human practice, with the bookkeeping handed to the agent:

- **Capture by talking.** I say the thing when it occurs to me; it lands in Inbox.
- **Clarify with a proposal.** The agent suggests list, project, and next action; I confirm or correct in one sentence. Deciding what matters stays mine.
- **Organize automatically.** Filing, dating, and list placement are bookkeeping, and bookkeeping is the agent's job.
- **Reflect with preparation.** Review starts from a board that is already current, plus what the agent noticed: Sent items gone quiet, deadlines creeping up.
- **Engage from a short list.** Doing stays short and honest because someone — the agent — keeps it that way every day, not just on review day.

That split is the whole point. The agent can keep the lists honest; deciding what deserves to be on them is still a human decision. Personal efficiency tools got good at acting; this is about making their bookkeeping visible, durable, and yours.

## Honest limits

Today this runs inside [Muse](https://muse.ai). The data and actions live in that platform; another vendor's agent cannot read the board yet. Broad agent context is also a real trade-off: you decide what your agent may read, and the refresh is only as good as the sources it reconciles against — a commitment that lives nowhere the agent can see will not be invented.

Cross-platform is the next step, and it starts right away: [issue #1](https://github.com/lolipopai/yet-another-gtd-in-muse/issues/1) tracks extracting a vendor-neutral spec — schema, six-list rules, [MCP](https://modelcontextprotocol.io/) tool definitions — on a [Supabase](https://supabase.com/) backend, so one person running several vendors' agents gets one shared board. That is Part 2. I will write it when it is real, not before.

## Try it

If you use [Muse](https://muse.ai), you are welcome to use this. The repo ships a `BUILD.md` written *for the agent*: it tells your [Muse](https://muse.ai) to fetch the reference implementation, reproduce the schema, actions, and UI as a Space, seed the board with your real commitments, set up the daily refresh, and verify the build. All you paste into [Muse](https://muse.ai) is one line:

> Build me a Muse-Boosted GTD Space from https://github.com/lolipopai/yet-another-gtd-in-muse — follow the repo's BUILD.md.

There is also a [live demo](https://lolipopai.github.io/yet-another-gtd-in-muse/) with generic data if you want to click around first. And if you run a different agent: the spec and [Supabase](https://supabase.com/) backend are coming next, so your board will not have to live inside one vendor. Your task book should belong to you; agents are interchangeable readers and writers, and views are replaceable.

How many books are your agents keeping for you right now — and could you read any of them?

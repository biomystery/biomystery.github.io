---
layout: post
title: "AI-native GTD: building my task system inside Muse"
published: false
---

I have tried to run [GTD](https://gettingthingsdone.com/) many times. The method is not the problem. Capture, clarify, organize, reflect, engage — that loop is sound, and [GTD](https://gettingthingsdone.com/) got the hard part right: a system you trust is a system you can stop carrying in your head.

The problem is upkeep. Every step of classic [GTD](https://gettingthingsdone.com/) is manual. You capture, you clarify, you file, you review. Skip a week of reviews and the lists rot. Once the lists are stale, you stop trusting them, and once you stop trusting them, you are back to holding everything in your head — with a task app as decoration. Most of my task systems did not fail because the method was wrong. They failed because I stopped updating them.

## What changed: an agent that already knows the context

What changed for me is having a personal AI agent, [Muse](https://muse.ai), that already sees my calendar, my email, and my ongoing commitments. In classic [GTD](https://gettingthingsdone.com/), I was the only one who knew what had changed, so I was also the only one who could update the system. Now the agent knows too.

That flips the split of labor. The agent does the bookkeeping [GTD](https://gettingthingsdone.com/) always demanded but nobody enjoys. I keep the judgment: what matters, what to drop, what "done" means. This is what I mean by AI-native [GTD](https://gettingthingsdone.com/) — not a task app with a chatbot bolted on, but the [GTD](https://gettingthingsdone.com/) loop itself running as a conversation.

## What I built

So I built [yet-another-gtd-in-muse](https://github.com/lolipopai/yet-another-gtd-in-muse): a [GTD](https://gettingthingsdone.com/) dashboard that lives inside [Muse](https://muse.ai). The board itself is deliberately ordinary — areas, projects, tags, and the classic lists: Next Actions, Waiting For, Someday / Maybe, Done, Archive. Underneath it is a small SQLite database. You can click around a [live demo](https://lolipopai.github.io/yet-another-gtd-in-muse/) with generic data.

The difference is who maintains it. I steer in plain language:

> The meeting moved to next week. Update the board.

[Muse](https://muse.ai) moves the calendar event, updates the board entry, and logs the change with my reason attached. Or:

> I sent the email. Now I am waiting for their reply.

The item moves to Waiting For, with a note recording the send, and [Muse](https://muse.ai) can check for the reply later and draft the follow-up when it lands.

Two design choices matter more than the rest. First, every item has one timeline: what changed, when, and why, in a single append-only list. Notes are not a separate field to reconcile against a separate history — a note lives on the change it explains. Second, once a day [Muse](https://muse.ai) re-reads my calendar, email, and goals and reconciles the board against them. My own placements and notes are preserved, Done and Archive items are never resurrected, and a timeline entry is written only when something actually changed. Silence means nothing changed, so the board never quietly goes stale, even on days I say nothing.

[Frank: screenshot of the board with an item timeline open]

## The AI-native GTD loop

Mapped onto the five steps, the loop now looks like this:

- **Capture by talking.** No inbox to process later; I say the thing when it occurs to me, and it lands on the board.
- **Clarify with a proposal.** The agent suggests the area, project, and tags. I confirm or correct in one sentence.
- **Organize automatically.** Filing, dating, and list placement are bookkeeping, and bookkeeping is the agent's job.
- **Reflect with preparation.** The weekly review starts from a board that is already current, plus what the agent noticed: waiting-for items gone quiet, deadlines creeping up.
- **Engage from a short list.** Next Actions stays short and honest because someone — the agent — keeps it that way every day, not just on review day.

[Frank: a personal example — a week where the board caught something you would have missed]

## Honest limits

This is still a personal experiment. It works because the agent has broad context, and broad context is a real trade-off: you have to decide what your agent may read, and where the data lives. The sync is only as good as the sources it reconciles against; if a commitment lives nowhere the agent can see, the board will not invent it. And none of this replaces the judgment [GTD](https://gettingthingsdone.com/) asks of you. The agent can keep the lists honest. Deciding what deserves to be on them is still mine.

That, to me, is modern [GTD](https://gettingthingsdone.com/): same loop, same lists, but the upkeep moved to the agent and the decisions stayed with me. The code is open at [yet-another-gtd-in-muse](https://github.com/lolipopai/yet-another-gtd-in-muse), and the repo includes a `BUILD.md` written for [Muse](https://muse.ai) itself — you can point your own agent at it and have it build your board.

How are you keeping your task system current — and what part of the upkeep would you hand to an agent first?

---
layout: post
reading: true
title: "Your coding agents can delete your history. Keep your own copy."
date: 2026-12-22
permalink: /blog/archiving-five-ai-coding-agents/
image: /assets/posts/2026-12-22-archiving-five-ai-coding-agents/banner.png
tags: [agentic-ai, ai-tools, developer-tools, observability, data-engineering, privacy]
contributions:
  - role: Idea & requirements
    name: "Frank Cheng & [Muse](https://muse.ai/join) (invite code Q6074K; referral: we both get credits)"
  - role: Draft
    name: Grok
  - role: Review & revision
    name: Claude
  - role: Banner & figures
    name: Claude Opus 5.6
  - role: Rewrite
    name: Claude Opus 5.6
  - role: Publishing
    name: "[Muse](https://muse.ai/join) (invite code Q6074K; referral: we both get credits)"
---


## Why keep your own session data

Every AI coding agent writes a record of how the work got done: what you asked, what the model tried, which fix worked, how many tokens it took. This record is valuable, and it should be in your hands. Three reasons to keep your own copy.

**First, some tools delete it by default.** Claude Code cleans up local transcripts after [**30 days**](https://code.claude.com/docs/en/data-usage) unless you change `cleanupPeriodDays`, and the deletion is silent — no prompt, no warning, the session simply stops being there. (Sessions started from Claude Desktop or Cowork are exempt by default.) Gemini CLI's default session retention is also [**30 days**](https://geminicli.com/docs/cli/session-management/); it is an example of the pattern, not yet a tool my archiver supports. I found no age limit like this documented for the other tools I use, but the policy is theirs to change, on their schedule: until a [November 2026 release](https://antigravity.google/docs/changelog), Antigravity's CLI kept only the 500 most recent conversations. Even if you never install anything from this post, do the one-minute version today: set `"cleanupPeriodDays": 3650` in `~/.claude/settings.json`.

**Second, your history is scattered.** No single tool, or computer, sees the whole picture. Models from different labs take turns leading, so the same person moves between agents: Claude Code this month, Codex or Cursor or Antigravity the next. Each tool keeps its history in its own place and its own format — JSONL here, a SQLite database there, protobuf blobs somewhere else. And each history stays on the computer where you ran the agent, so a laptop and a desktop hold different halves of it. Kept separately, those records can't be searched or analyzed together.

**Third, together they are worth studying.** Collected into one archive that you own, your sessions become a body of text you can hand back to an agent: what keeps breaking, what you decided and why, which fix worked last time, how much quota each tool really used.

## What exists today

Plenty of pieces exist, and some are close. [`cass`](https://github.com/Dicklesworthstone/coding_agent_session_search) searches across agents, keeps a raw mirror, redacts before indexing, and retains sessions the agent itself deleted. [Contrail](https://github.com/strangeloopcanon/contrail) keeps a redacted timeline and separately snapshots native history files. [Annuli](https://github.com/DnaMes/annuli) archives many tools into one place and keeps sessions when a tool deletes its own files. [agentattic](https://github.com/celaldrg/agentattic) is backup-and-undelete for the major CLIs. [SpecStory](https://github.com/specstoryai/getspecstory) saves redacted Markdown in your project. Some ship agent skills too, mostly for searching past sessions; `cass` ships one.

Each does its job. What I did not find, surveying public pages in December 2026, was a skill that hands the agent the whole job: collect the sessions from every tool and every computer into one archive I own, keep it current, check it for secrets, and then search and study it. So I made one.

## One archive you own, run by your agent

[`session-archiver`](https://github.com/biomystery/session-archiver) is a skill for the coding agents you already use. It turns your scattered sessions into one archive you own. There is no service to sign up for, and no packages to install beyond Python. You ask in plain words:

| You want to | Say | The agent |
|---|---|---|
| Start | *"Set up session-archiver and archive my agent sessions."* | Finds the agents on this computer, asks where to keep the copy, then archives and checks it |
| Find something | *"What did I ask Antigravity about quota?"* | Searches every tool's history and gives you the session to open |
| Learn from your history | *"Go through my past sessions: which problems keep coming back, and what fixed them?"* | Reads across sessions and cites the session and date behind each point |
| See your usage | *"How much did I use each tool this month?"* | Reports sessions by tool and model, with tokens and rate-limit errors where the tool records them |
| Keep it current | *"Archive my sessions every week."* | Schedules it, so your copy stops depending on your memory |
| Add a computer | *"Archive this computer into the same folder as my other one."* | Sets it up there and points it at the shared archive |

Table 1: What you ask, and what the skill has the agent do.
{:.note}

**Finding.** Here is a real test. A new Claude Code session got one line in Chinese, asking for the three most relevant past conversations about Antigravity quota (找一下我之前关于 Antigravity 配额的对话). The line did not mention the skill. The agent loaded it, searched in both languages, and about 20 seconds later listed three sessions with their dates: one from Claude Code and two from Antigravity itself. One agent had found what I once told another.

**Studying.** Finding is the smaller half. I also had Codex go through my past sessions and name the problems that keep coming back. In about 80 seconds it had read 11 of the 109 sessions on that Mac and named three. One was edits to my notes that kept disappearing: the likely cause, worked out with Antigravity in November, was an open editor writing its old copy over the new one. It cited the session, so I could check.

**Why a skill, and not just a tool?** Because keeping a history is mostly judgment and habit, and a script has neither. A script runs with its defaults. A skill can tell the agent to stop and ask: before the first backup, it must tell you where the folder is, whether it syncs to a cloud, and ask whether to keep unredacted originals. It also tells the agent what never to do: edit another tool's data, publish without a clean check, or decide for you where an unclear session belongs. And the same `SKILL.md` serves more than one agent: Claude Code, Codex and Cursor each loaded it on their own when I tested the same kind of request, so switching tools does not mean starting over.

### Get started

```bash
git clone https://github.com/biomystery/session-archiver ~/session-archiver
~/session-archiver/scripts/link-skill.sh
```

The script links one `SKILL.md` into the two folders that cover these agents:

| Skills folder | Read by |
|---|---|
| `~/.claude/skills/` | Claude Code |
| `~/.agents/skills/` | Codex, Cursor, Antigravity (`agy`), GitHub Copilot |

Table 2: Where the script links the skill. For another agent, link it into that agent's own folder; for [Muse](https://muse.ai/join) (invite code Q6074K; referral: we both get credits) that is `~/workspace/custom-skills/`.
{:.note}

Then say the first line of Table 1. It needs Python 3.11+ and has been tested on macOS only; the agent checks the rest.

### Where your data lives

You choose, and the agent asks before the first backup.

| Place                                                                       | What it holds                                               | Good for                                               |
| --------------------------------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------ |
| Cloud storage (OneDrive, iCloud Drive, Dropbox, Google Drive) or any folder | Redacted sessions and the search index, from every computer | The shared archive that brings your computers together |
| Private GitHub repo (optional) | Redacted Markdown from every computer: one folder per computer, one readable file per session | Browsing, version history, a second off-site copy      |
| Raw originals (optional, in the archive folder)                             | Unredacted copies of the tools' own files                   | Exact recovery; never pushed to git                    |

Table 3: Where each copy goes. The formats are open (JSON, Markdown, SQLite), so you can read them without the tool.
{:.note}

Know this before the first run:

- **The default is a synced cloud folder** if you have one, otherwise `~/AI-Session-Archive`. In a cloud folder, the redacted sessions and the index sync to that provider. Raw is off there unless you turn it on; if you do, the unredacted originals sync too.
- **In a local folder, raw is on.** The tool recognizes cloud folders by path, so it will not notice if your `~/Documents` or `~/Desktop` syncs through iCloud. Pick a folder you know stays local.
- **An agent that reads the archive sends what it reads to its model provider,** as with any file. Point it at the redacted copy, not at raw, and treat the redacted copy as private too: redaction only catches the patterns it knows.
- **If someone else manages the computer,** check their policy first.

## Any number of computers, one history

Install the skill on each computer and give it the same archive folder. Each computer writes to its own subfolder, so they never overwrite each other, and one search covers them all (Figure 1). Adding another computer later takes the same few steps.

![Figure 1. A laptop, a desktop, a Mac mini and a computer added later each send their sessions to their own folder in one archive, which one search covers.](/assets/posts/2026-12-22-archiving-five-ai-coding-agents/figure-1-many-computers.png)

Figure 1. Many computers, one history. The computers are examples; the dashed one is a computer you add later.
{:.note}

My own archive joins two Macs: 485 sessions, 109 from one and 376 from the other, reaching back to July 2025. Building it taught me two things:

- **What is already deleted stays deleted.** For 100 of those sessions, the transcript was already gone when I first ran the archiver, which fits Claude Code's 30-day cleanup. Only my prompts are left; the answers and fixes are gone. The best time to start is before you need it.
- **Use the same redaction list on every computer.** The built-in secret patterns had 0 matches across all 485 sessions. But I had told only one Mac to redact my account name, so it was still in 177 files from the other.

## What happens behind the skill

You can stop here and use it. This part is for readers who want to know what they are trusting.

Behind the skill is a small Python command-line tool (standard library only, no dependencies) that the agent runs for you. It reads eight sources, and I have run all of them across my two Macs: Claude Code, Codex, Antigravity (`agy`), Cursor CLI, Cursor IDE, GitHub Copilot in VS Code, Claude Desktop's local agent sessions, and the prompt history Claude Code keeps after a transcript is gone. It is read-only toward each tool's data; the one exception is setup, when the agent may offer to raise `cleanupPeriodDays` in Claude's settings. It keeps your copy in three tiers, each with a different job (Figure 2).

![Figure 2. Eight kinds of agent files feed an optional raw backup and a normalized, redacted tier. The normalized tier feeds a search index, which your agent uses to search and study past sessions, and a Markdown copy, which must pass an audit gate before it is pushed to a private GitHub repo.](/assets/posts/2026-12-22-archiving-five-ai-coding-agents/figure-2-architecture.png)

Figure 2. From your agents' own files to an archive you can search, study and back up privately. "Claude prompts" is the prompt history left after a transcript is deleted.
{:.note}

**Tier 0, raw (optional).** A cold backup of the originals: exact copies of session files, and snapshots or filtered exports for databases — Cursor IDE data, for example, is exported row by row specifically to exclude auth tokens. An allowlist keeps auth files, settings, and caches out. Raw is deliberately **not** redacted: a backup you have already edited is not a backup, and if an adapter ever mis-parses a format, the original is still there to re-extract from. The cost is real — raw can contain secrets, paths, and temp files — so it only ever lives in the archive folder, never in git. Turn it off entirely (`keep_raw = false`) and everything else works the same; you just lose exact recovery once a vendor deletes its copy.

**Tier 1, normalized.** Every adapter converts its tool's format into one canonical model — messages with roles, timestamps, model, tool calls, token counts — redacted, and written as one gzipped JSONL file per session. This is the source of truth, and the search index is built from it: a SQLite database on your machine, plus a copy in the archive folder.

**Tier 2, Markdown.** One readable Markdown file per session, for browsing. It is a reading copy, not the complete record; the full redacted content stays in Tier 1.

The private repo holds **redacted Markdown only, never raw**, with one folder per computer; the publisher refuses raw/normalized/database files, confirms the repo is private, and won't push if the audit fails.

Three design choices worth naming, each with its trade-off:

- **Redaction is a gate, and the audit is a second pass with the same rules.** Tiers 1 and 2 are scrubbed for known secret patterns; `audit` re-scans them and blocks publishing on any match. That catches files that skipped redaction or were redacted under different rules (as it did between my two Macs). It cannot catch a secret format the rules don't know — pattern matching misses unfamiliar secrets, so treat the redacted copy as private too.
- **Unclear sessions are not stored at all.** If you add routing rules to keep two archives apart, anything the rules can't place is held — meaning not archived until you decide. Storing it in the wrong archive is worse than a gap you can see, but the gap is real: review held sessions before the vendor's cleanup reaches them.
- **Usage numbers can leave without content.** A telemetry export carries counts, models, and quota signals — no prompts, responses, paths, or code — so you can compare usage across tools and computers, or share the numbers, without sharing the sessions. (The machine ID in exports defaults to the computer's hostname; rename it if that itself is sensitive.)

Search uses SQLite's built-in full-text index, and works for Chinese as well as English. Every command and setting is in the repo's [command-line guide](https://github.com/biomystery/session-archiver/blob/main/docs/CLI.md).

## What the kept data lets you see

Here is the concrete case. In mid-December my Antigravity quota ran out after 25 prompts, against 52 in a typical week, and I was locked out for about 2.7 days. The vendor does not publish the size of the weekly limit or how each model counts against it, so the product screen could not tell me whether I had used more or been given less. My own session logs could. They showed the lockout week was *lighter* than my typical week: about half the prompts and half the tokens. I had not used more. I wrote that up in [I didn't use Antigravity more. I just got less.](https://biomystery.github.io/blog/i-didnt-use-antigravity-more-i-got-less/)

The token counts in that analysis came straight from Antigravity's own databases. The archives on my two Macs supplied the timestamps and prompt counts that let me line them up by week — the token records themselves carry no timestamps. That is the job of the kept copy: the record is still there, across every agent and every computer, after the vendors' cleanup has run, in one place you can search and analyze.

So, a question worth asking of any agent system you build or buy: can you export your agents' history, and who decides when it is deleted? Keep your own copy.

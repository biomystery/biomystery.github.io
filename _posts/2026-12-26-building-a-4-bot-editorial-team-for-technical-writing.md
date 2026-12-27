---
layout: post
reading: true
title: "Building a 4-Bot Editorial Team for Technical Writing"
date: 2026-12-26
permalink: /blog/building-a-4-bot-editorial-team-for-technical-writing/
description: "How to run a 4-bot editorial team yourself: four roles, one editor, dual-repo versioned playbooks and skills, privacy-first cross-model review, and three human gates."
image: /assets/posts/2026-12-25-building-a-4-bot-editorial-team-for-technical-writing/banner.png
tags: [agentic-ai, ai-governance, productivity]
contributions:
  - role: Idea & requirements
    name: Frank Cheng
  - role: Draft
    name: Grok Bot (Blog Editorial Team; underlying model version not exposed)
  - role: Figures (1–2)
    name: Grok Bot (Blog Editorial Team; underlying model version not exposed)
  - role: Figure 3
    name: Codex CLI 0.179.0 (gpt-6.3-astra) & Writer & Visuals Bot (Grok Bot; underlying model version not exposed)
  - role: Banner
    name: Codex CLI 0.179.0 (gpt-6.3-astra, image_gen)
  - role: Independent Review (Draft)
    name: Codex CLI 0.179.0 (gpt-6.3-astra)
  - role: Independent Review (Outline, Draft & Maintenance Architecture)
    name: Claude Opus 5.6 (Claude Code CLI 2.1.358)
revisions:
  - version: "v1.4"
    date: "2026-12-27"
    note: "Merged opening paragraphs, added academic-style inline references to every figure and table, removed the manual-limits section, and updated Discussion with an open experimental framing comparing the 4-bot org against a single agent with the same external layer."
  - version: "v1.3.1"
    date: "2026-12-26"
    note: "Added the blog-editorial-org repository link with inline GitHub icon to the opening sentence and matched the closing blueprint link."
  - version: "v1.3"
    date: "2026-12-26"
    note: "Trimmed opening paragraph to an open question on editorial levers and removed redundant disclosure note."
  - version: "v1.2"
    date: "2026-12-26"
    note: "Reframed opening motivation around the AI newsroom experiment, added design rationale for the four-role split and three human gates, and shifted the Discussion and opinion claims to first-person voice."
  - version: "v1.1"
    date: "2026-12-26"
    note: "Replaced hero banner with 4-bot editorial workflow illustration and tightened opening paragraph."
  - version: "v1.0"
    date: "2026-12-26"
    note: "Initial publication."
    commit: "3daafac"
---

I built a four-bot editorial team for my technical blog, and I am running it live now (<a href="https://github.com/biomystery/blog-editorial-org"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" style="display:inline-block;vertical-align:-2px;fill:currentColor;margin-right:4px;"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"></path></svg>blog-editorial-org</a>). My motivation was simple: to test whether organizing AI agents like a real human newsroom actually beats a single general-purpose agent—and if it can, what levers make the overhead worth it?

## Four roles, one reporting line

The team divides orchestration, evidence gathering, drafting with visuals, and review with publishing across four resident bots. They coordinate in an internal group chat, while I talk only to the Editor-in-Chief in 1:1 chat (Figure 1). I designed it this way to keep each bot's context focused and separate writing from review, while funneling everything through one Editor-in-Chief so I am not arbitrating four competing chat threads.

![Figure 1 — 4-Bot Editorial Organization: Reporting & Approval Topology](/assets/posts/2026-12-25-building-a-4-bot-editorial-team-for-technical-writing/figure-1-org-topology.png)

*Figure 1. Reporting and approval topology, human-gated one-way targets, and the split between the Private Org Git Repo (Layers 1–2) and Private Vault (Layer 3).*
{:.note}

| Role | Owns | Hard constraint |
|---|---|---|
| **Editor-in-Chief** | Collect, Distill, Structure, Feedback, orchestration | Locks core judgment, reader + promise, and outline before drafting; owns model-version ledger |
| **Evidence & Radar** | Evidence pack, industry radar | Verifies URLs live; separates first-hand data from external claims; returns Top 3 items only |
| **Draft & Visuals** | Drafting, vector diagrams, banner | Passes file paths and concise goals instead of full drafts; creates banner after title lock |
| **Review & Publish** | Privacy scan, URL/YAML checks, review packaging, publishing | Scans privacy before external dispatch; enforces cross-model review; zero publishes without 1:1 approval |

*Table 1. Role boundaries and hard constraints across the four-bot editorial team.*
{:.note}

Two rules tie the roles in Table 1 together: **single-line reporting** (specialists resolve overlap through the Editor-in-Chief) and **token discipline** (handoffs pass file paths and short objectives instead of full drafts).

## The Collect-to-Feedback pipeline and three human gates

Each post follows seven file-backed stages—**Collect → Distill → Structure → Draft & Illustrate → Independent Review → Publish → Feedback (Post-mortem)**—governed by three 1:1 human gates (Figure 2).

![Figure 2 — Collect-to-Feedback Editorial Pipeline & Three Human Gates](/assets/posts/2026-12-25-building-a-4-bot-editorial-team-for-technical-writing/figure-2-editorial-pipeline.png)

*Figure 2. Seven-stage pipeline across the Private Vault, Private Org Git Repo, stateless External Reviewer, and Public Blog Repo, with three 1:1 human gates.*
{:.note}

- **Gate 1 — Pre-draft (Outline Sign-off).** I put a hard stop before drafting because fixing a wrong angle in a short outline takes minutes, while fixing it after a full draft means rewriting from scratch. The Editor-in-Chief confirms the `vX.Y.Z` org tag pinned at Collect and brings the core judgment, target reader and promise, and evidence-backed `outline.md` to 1:1 chat; an optional external outline review can run here. Drafting starts only after explicit sign-off.
- **Gate 2 — Pre-publish (Privacy-First Independent Review & Publish Approval).** I gate publishing here because once a post goes public—or raw notes leave my workspace for an external model—I cannot un-leak private details or undo a factual error. Strict order:
  1. **Local privacy scan and redaction first**, stripping private paths, internal names, or secrets before anything leaves the workspace.
  2. **Bot #4 packages the redacted draft and evidence pack**, running live URL and YAML checks.
  3. **Stateless External Reviewer audit.** A fresh session from another model family—memory off, no project instructions or connectors—audits factual claims and qualifiers. A local CLI is optional: pasting the redacted package into a fresh chat window (with memory, custom instructions, and connectors off) gives the same isolation with less automation.
  4. **Fixes and 1:1 publish approval** before touching `Public Blog Repo`.
- **Gate 3 — Post-publish Evolution Gate.** I want the team to learn from each post without silently mutating its own rules behind my back. After publication, `post lessons` from the vault feed a brief four-bot retro in private group chat (including rule pruning every 3–5 posts). The Editor-in-Chief brings one consolidated proposal to 1:1 chat—**"No change"** is valid. I approve the **exact Git diff** before committing and tagging `vX.Y.Z` in `Private Org Git Repo`, followed by one-way deploy and read-back verification to `Runtime (Outside Git)`.

## Dual-repo boundaries, decoupled rules, and versioned maintenance

Chats expire and underlying models change. In my experience, keeping state outside chat prevents silent drift only when every artifact has **one writable Single Source of Truth (SSOT)** and every downstream copy is strictly one-way.

I split storage into two sources of truth and three read-only targets (Figure 3):

- **Private Org Git Repo (SSOT for Layers 1–2).** Holds **Layer 1** (`roles/` and `workflow/`, the reusable skeleton) and **Layer 2** (`playbooks/` and `skills/`, personal standards and callable skills such as site-matched vector diagrams and an exact `contributions:` ledger). I think of decoupled rules as **tailored clothes**: any writer can swap in their own tone and verification habits without rebuilding the bots.
- **Private Vault (SSOT for Layer 3, unversioned).** Holds per-post working files (`drafts/<slug>/` moved to `archive/<slug>/` after publish) plus a **pointer link only → Org Repo**, so rules are never duplicated in the vault.
- **One-Way Targets (read-only).** `Runtime (Outside Git)` holds live bot profiles and the skills store synced only from a tagged checkout (while `playbooks/` are read directly from that pinned checkout); `Public Blog Repo` receives published posts and figures via Gate 2; and `Public Blueprint Repo` (`blog-editorial-org`) receives **allowlist-only sanitized exports** with **zero private Git history**.

![Figure 3 — Compounding Artifacts & Versioned Maintenance](/assets/posts/2026-12-25-building-a-4-bot-editorial-team-for-technical-writing/figure-3-artifacts-maintenance.png)

*Figure 3. Source-of-truth boundaries across the Private Org Git Repo (Layers 1–2) and Private Vault (Layer 3), Gate 3 exact-diff evolution, and strictly one-way runtime and public targets.*
{:.note}

Evolution is tracked solely by **`vX.Y.Z` Git tags + `CHANGELOG.md`** (no redundant `VERSION` file): **Major** for Layer 1 skeleton changes, **Minor** for Layer 2 `playbooks/` and `skills/`, and **Patch** for fixes and typos so every deployed edit remains drift-checkable. Each post pins its org `vX.Y.Z` tag at **Collect** so mid-draft releases cannot shift rules underneath it. If a rule adds friction, rollback follows `git revert → new tag → redeploy` without rewriting history.

## Three failures that changed the workflow

1. **Skipping Gate 1 forced a full rewrite.** On this post, drafting ahead of an approved outline produced a drifting manuscript I had to rebuild from `outline.md`—making Gate 1 a hard stop.
2. **Condensation introduced factual regressions.** On December 24, cutting [GTD Part 1](https://biomystery.github.io/blog/fusing-gtd-with-a-personal-agent-my-muse-board/) by ~33% (2,188 to ~1,462 words) overstated "agent-vendor agnostic" as "vendor-independent" and dropped scheduled tasks in `Sent`. After [Muse](https://muse.ai/join) Spark 1.3 (invite code `Q6074K`) drafted and Claude Opus 5.6 edited before the cut, Codex CLI 0.179.0 (`gpt-6.3-astra`) caught both errors. New rule: cuts over 20% trigger a fresh external fact check.
3. **Open group-chat asks produced overlapping lists.** Brainstorming directly in group chat returned competing topic lists. Single-line reporting fixed that—even in Gate 3, specialists discuss in group chat while only the Editor-in-Chief brings one consolidated proposal to me.

## Discussion: Why build an editorial org when one agent can already do the job?

Before building this, I looked at recent 2025–2026 engineering guidance, and most of it argues for cautious multi-agent design. [Anthropic's multi-agent guide](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) splits by context boundary—independent research and black-box evaluation—while noting **3–10× token overhead**. Its [March harness study](https://www.anthropic.com/research/harness-design-long-running-apps) uses file-backed Planner, Generator, and Evaluator roles; its [coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns) and [August research](https://www.anthropic.com/research/multiagent-systems) favor clear hierarchy. [OpenAI's Agents SDK](https://openai.github.io/openai-agents-js/guides/multi-agent/) contrasts centralized orchestration with peer handoffs, while [Cognition](https://cognition.com/blog/dont-build-multi-agents) (June 2025) warns that parallel subagents fracture shared context.

Those warnings bring me right back to my opening question—and honestly, I do not know yet whether this four-bot organization will beat a single strong agent paired with the exact same external persistence layer. Individual agents from frontier labs are getting stronger fast, and on a single run—especially a one-off note or cold start—one agent already wins on speed, latency, and token cost. Role-based splits also carry Anthropic's "telephone game" risk of lost handoff context, which file-backed handoffs try to mitigate but have not yet proved at scale.

If the multi-bot org does pull ahead, I expect it will come from **long-term compounding across recurring posts** rather than single-shot speed, on three specific fronts:

- **Bias isolation:** separating drafting from review so the writer stops defending its own framing or glossing over weak evidence.
- **Independent cross-model perspective:** using a stateless reviewer from another model family to catch factual regressions and overstatements that one self-reviewing thread misses.
- **Specialist memory and skill accumulation:** letting role-scoped rules and reusable skills compound across posts instead of resetting every chat.

Right now, I am treating this as an open experiment. I want to run more real writing cycles and see where the four-bot team actually wins—and where a single agent with the same external layer is enough. To keep myself honest, I will log `v1.0.0`, `v2.0.0`, and standalone-agent runs on rework rounds, editing time, external blockers caught, and recurrence of past bugs, while pruning `playbooks/` every three to five posts to avoid rule bloat.

## You can run this yourself

Start with four roles, one editor, clean storage boundaries, and human approval at every gate:

1. Create a private Git repo for `roles/`, `workflow/`, `playbooks/`, and `skills/`, plus a private vault for `drafts/` and `archive/`.
2. Write four role prompts and make the Editor-in-Chief your sole 1:1 contact.
3. Pin the org tag at Collect and pause at Gate 1 until `outline.md` matches your judgment.
4. Scan for privacy locally, then send the redacted package to a stateless reviewer from another model family.
5. Approve every publish (Gate 2) and every exact rule diff (Gate 3) yourself.

For a starter blueprint, <a href="https://github.com/biomystery/blog-editorial-org"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" style="display:inline-block;vertical-align:-2px;fill:currentColor;margin-right:4px;"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"></path></svg>blog-editorial-org</a> holds the allowlist-sanitized role prompts, gate checklists, library template, diagrams, and vector-diagram skill. This has run on one blog so far—treat it as a customizable skeleton, not a finished benchmark.

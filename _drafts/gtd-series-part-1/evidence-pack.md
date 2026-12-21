---
created: 2026-12-20
status: evidence pack for [[2026-12-20 GTD series Part 1 — draft]]
---

# GTD series Part 1 — evidence pack

Checked live 2026-12-20 (PT) unless noted. Every factual claim in the draft maps to a row below; opinion/design claims are Frank's and need no source.

| Claim in draft | Source | Status |
|---|---|---|
| Muse Goals: active/completed only, no pause, subgoals nest one level | `~/docs/goals.md` (Muse product docs, read 2026-12-20) | Verified (internal docs; not a public URL — draft states it without a link target beyond muse.ai) |
| Muse has agent-maintained tracked items, scheduled jobs, memory; no GTD lists / user-editable board | Frank's daily use + Dash build history (Dec 2026); absence claim scoped to "what it does not have" from first-hand use | First-hand; flag for Frank review |
| Claude artifacts persist data + call MCP tools on paid plans | Anthropic support article "What are artifacts and how do I use them?" (support.claude.com, via search 2026-12-20): MCP integration + persistent storage on Pro/Max/Team/Enterprise | Verified; draft links the support article |
| OpenAI dots: always-on agents, own cloud computer, no public API, activity view not a task dashboard | Secondary coverage checked 2026-12-20 (thecitingcompany.com guide; my2cents.ai hands-on: "No API — no official page offers an API or SDK"; softwaredevelopment.hu: activity view). OpenAI primary pages not directly fetched | Partially verified — primary source not opened; draft wording kept general ("no public API and no place to install a custom dashboard"). Frank may want the openai.com dots page linked instead of homepage |
| Repo is public; README one-line install prompt verbatim: "Build me a Muse-Boosted GTD Space from https://github.com/lolipopai/yet-another-gtd-in-muse — follow the repo's BUILD.md." | Public repo page fetched 2026-12-20 16:16 PT (commit 3cf6d83); matches MBP clone README lines 208–210 | Verified verbatim |
| BUILD.md instructs agent to fetch reference implementation, reproduce schema/actions/UI as fullstack Space, seed real commitments, daily refresh, verify | Public README "Use it with Muse" section, same fetch | Verified |
| Live demo with generic data | README links https://lolipopai.github.io/yet-another-gtd-in-muse/ ; demo verified live Dec 10, 2026 (memory record), not re-fetched today | Link from README; re-verify before publish |
| Six lists Inbox/Doing/Sent/Delayed/Done/Archive; Sent semantics; daily refresh; human placement wins; silence = no change; Ask Muse buttons | Frank's Dash in daily use; repo README refresh rules (upsert by headline, placements win, Done/Archive permanent, timeline only on real change) | Verified against README; note repo Features section still lists old names (Next Actions / Waiting For / Someday-Maybe) — draft discloses this lag |
| Issue #1 tracks spec + Supabase extraction | https://github.com/lolipopai/yet-another-gtd-in-muse/issues/1 created 2026-12-20 with 3 comments (platform check, shared board design, Supabase choice) | Verified (created this session) |
| GTD five steps capture/clarify/organize/reflect/engage | gettingthingsdone.com (standard method description) | Common knowledge; linked |
| Board in daily use since Dec 2026 | Dash refresh running daily 07:00 PT; counts checked 2026-12-20 (Inbox 1 / Doing 32 / Sent 16 / Done 12) — counts NOT used in draft (privacy) | Verified; counts withheld from draft |

## Reuse from _drafts/gtd-with-muse.md (Dec 12, unpublished)
Kept: upkeep-failure framing, five-step loop mapping, honest-limits paragraph shape, closing question style.
Changed: new core (implicit book / three questions persist-visible-cross-platform), six-list names (old draft: Next Actions/Waiting For/Someday), Sent semantics, platform comparison, series framing, install prompt as ending, figures. Old placeholders (screenshot, personal example) replaced by mock-data figure; no personal example invented.

## Could not verify / flags
1. OpenAI dots primary page not fetched; "no public API" rests on secondary sources.
2. Live demo not re-fetched today.
3. Muse product claims rest on internal docs + first-hand use, no public citation.
4. Supabase/MCP/GTD links are homepages (standard); swap for deeper links if Frank prefers.

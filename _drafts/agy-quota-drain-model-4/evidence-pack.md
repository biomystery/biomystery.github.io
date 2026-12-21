# Evidence Pack — Antigravity (`agy`) Quota Drain Investigation

- **Date compiled:** 2026-12-21
- **Target draft:** `_drafts/agy-quota-drain-model-4/draft.md`
- **Local environment inspected:** `mbp-home` (`agy` CLI v1.6.1, `~/.gemini/antigravity-cli/`)
- **Privacy note:** All personal names, family references, employer details, local paths, and email addresses have been omitted or generalized.

---

## 1. Local Forensic Provenance (`~/.gemini/antigravity-cli/`)

### Sources inspected
- `conversations/*.db`: 19 SQLite databases totaling 69.5 MB (Nov 11 – Dec 21, 2026).
  - Parsed `gen_metadata` protobuf blobs (`f1.f19` = model ID; `f1.f4.f2` = uncached input tokens; `f1.f4.f5` = cached input tokens; `f1.f4.f3` = total output tokens; `f1.f4.f9` = thinking tokens; `f1.f4.f10` = visible output tokens, verified `f9 + f10 == f3`; `f1.f9.f10.f4` = max context window; `f1.f11` = total latency duration; `f1.f12` = TTFT duration).
  - Parsed `steps` table (`step_type == 14` = user input steps; `error_details` = tool/transport errors).
- `conversation_summaries.db`: 19 rows with `step_count` and `last_modified_time`.
- `history.jsonl`: 117 lines of user prompts and slash commands (`/model`, `/usage`, `/clear`).
- `settings.json`: last modified 2026-12-19 19:00 PT (`"model": "Gemini Hydrogen (Medium)"`).
- `log/cli-20261215_091906.log` (107 KB), `log/cli-20261216_185557.log` (3.2 MB), `log/cli-20261221_095752.log` (18 KB), `log/cli-20261221_095833.log` (19 KB).

### Aggregated model comparison (all 19 conversations)

| Model (`f1.f19`) | Convs | Calls | Uncached In (avg) | Cached In (avg) | Cache Hit | Output (avg) | Thinking (% out) | Avg Lat | Avg TTFT | Max Ctx |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `gemini-3.8-flash-n` | 9 | 579 | 2,048,470 (3,538) | 41,384,687 (71,476) | 95.3% | 256,522 (443) | 141,878 (55.3%) | 4.03 s | 1.72 s | 256,000 |
| `gemini-4-hydrogen` | 5 | 374 | 5,480,924 (14,655) | 62,348,293 (166,707) | 91.9% | 422,145 (1,129) | 131,787 (31.2%) | 6.79 s | 3.13 s | 512,000 |
| `gemini-4-hydrogen-tiered-high` | 1 | 11 | 37,513 (3,410) | 70,310 (6,392) | 65.2% | 5,149 (468) | 3,184 (61.8%) | 5.45 s | 1.53 s | 512,000 |
| `claude-opus-4-6-thinking` | 1 | 1 | 9,479 (9,479) | 0 (0) | 0.0% | 31 (31) | 0 (0.0%) | 1.48 s | 0.59 s | — |
| `<unknown>` (failed/zero-token) | 6 | 8 | 0 | 0 | 0.0% | 0 | 0 | 0.00 s | 0.00 s | — |

### Key session benchmarks (sanitized)

| Session (short ID) | Date (PT) | Model(s) | User turns | Steps | LLM calls | Effective Prompt (in + cached) | Uncached In | Output | Peak Ctx | Calls >200k / >300k / >400k |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `f12b0d46` (Flash marathon) | 2026-11-13 | `gemini-3.8-flash-n` | 11 | 653 | 318 | 34,437,779 | 873,574 | 137,245 | 255,541 | 38 / 0 / 0 |
| `10ef3e88` (cutoff straddle) | 2026-12-01 | `gemini-3.8-flash-n` (16), `gemini-4-hydrogen` (40) | 6 | 124 | 56 | 2,472,488 | 265,783 | 25,264 | — | — |
| `baeebde0` (H4 long session) | 2026-12-03 | `gemini-4-hydrogen` | 32 | 456 | 160 | 32,853,667 | 3,763,818 | 142,160 | 374,254 | 88 / 29 / 0 |
| `386af9cf` (H4 diagramming) | 2026-12-15 | `gemini-4-hydrogen` (`High`) | 4 | 94 | 42 | 4,397,213 | 349,411 | 59,821 | 164,197 | 0 / 0 / 0 |
| `a1da8ba6` (H4 research/HTML) | 2026-12-16–18 | `gemini-4-hydrogen` (`High`) | 8 | 286 | 114 | 27,666,117 | 1,075,376 | 181,334 | 481,935 | 64 / 45 / 22 |

### Exact 429 lockout timeline (verified from CLI logs)
- **2026-12-15 09:19:09 PT** (`cli-20261215_091906.log`): `Propagating selected model override to backend: label="Gemini 4 Hydrogen (High)"`
- **2026-12-16 18:55:59 PT** (`cli-20261216_185557.log`): `Propagating selected model override to backend: label="Gemini 4 Hydrogen (High)"`
- **2026-12-18 19:13:19 PT** (`cli-20261216_185557.log`, session `5db69cf9`): `HTTP 429 RESOURCE_EXHAUSTED: Individual quota reached... Resets in 64h44m45s.` -> exact reset = **2026-12-21 11:58:04 PT**.
- **2026-12-18 19:13:25 PT** (`cli-20261216_185557.log`): Switched to `label="Gemini Helium (High)"`; retries at 19:13:51 (`Resets in 64h44m13s`) and 19:14:13 (`Resets in 64h43m51s`) hit the **exact same 11:58:04 PT reset**.
- **2026-12-19 19:00:56 PT** (`cli-20261216_185557.log`): Switched to `label="Gemini Hydrogen (Medium)"`.
- **2026-12-21 09:57:56 PT** (`cli-20261221_095752.log`, session `9062fd04`): `HTTP 429 RESOURCE_EXHAUSTED... Resets in 2h0m8s.` -> exact reset = **2026-12-21 11:58:04 PT**.
- **2026-12-21 09:58:37 PT** (`cli-20261221_095833.log`, session `10c0e26f`): `HTTP 429 RESOURCE_EXHAUSTED... Resets in 1h59m27s.` -> exact reset = **2026-12-21 11:58:04 PT**.

---

## 2. External Sources (all fetched & verified 2026-12-21)

| Claim | Source | URL | Checked |
| --- | --- | --- | --- |
| Gemini 3.8 Flash & Gemini 4 Argon removed Nov 30, 2026 to consolidate capacity around Neon; Dec 1 quota reset | 9to5Google (2026-12-01) | https://9to5google.com/2026/12/01/google-antigravity-argon-flash/ | 2026-12-21 |
| Model plan matrix (`3.8 Flash` & `Argon` Enterprise-only; Free/Plus get `Helium` & `Hydrogen`); thinking levels (`Low`/`Medium`/`High`/`Extra`; Helium defaults to `High`) | Google Antigravity Docs — Models | https://antigravity.google/docs/models/ | 2026-12-21 |
| Plan refresh cadence (Free/Plus = weekly refresh; Pro/Ultra = 5-hour refresh + weekly limit); limits correlate with agent work | Google Antigravity Docs — Plans | https://antigravity.google/docs/plans/ | 2026-12-21 |
| Plan pricing ($0 Free, $20 Pro, $100 Ultra 5×, $200 Ultra 20×), Varun Mohan Dec 1 & Dec 5 resets (5M WAU), Google's claim of 30% less quota per task for Helium vs Hydrogen | LimitDex (updated 2026-12-21) | https://limitdex.com/antigravity-usage-limits | 2026-12-21 |
| Paid Pro users hitting 5h limit in <2h on Helium/Hydrogen `xhigh`; confirmation that `High`/`xhigh` thinking multiplies quota burn | Google AI Developers Forum | https://discuss.ai.google.dev/t/gemini-usage-quota-is-being-consumed-so-quickly/216601 | 2026-12-21 |
| Community reports of severe December 2026 quota drain and opaque metering | Google AI Developers Forum & DEV Community | https://discuss.ai.google.dev/t/severe-quota-drain-in-antigravity-google-ai-pro-both-gemini-and-claude-5h-weekly-limits-exhausted-in-minutes/214682 ; https://dev.to/its-tahir/antigravity-said-individual-quota-reached-so-i-mapped-the-quota-for-every-plan-and-tested-agys-257b | 2026-12-21 |

## Account tier update (2026-12-21)
- Confirmed by author: account is a **1-year Google AI Pro** plan (not Free/Plus). Therefore, the `64h44m45s` lockout logged on Fri Dec 18 19:13:19 PT confirms that just 12 user prompts (156 LLM calls, 32.06M prompt tokens on `Gemini 4 Hydrogen (High)`) exhausted **Google AI Pro's weekly ceiling** behind its 5-hour refresh window.

## Charts added (2026-12-21)

All three charts are generated by `assets/plot_agy_quota.py` from `~/.gemini/antigravity-cli/conversations/*.db` (per-call `gen_metadata` protobuf records) on the author's Mac. The script reads a numeric-only export of those records (model ID, token counts, latency, session last-modified time); no conversation text is used. Chart labels contain no personal, family, or employer details.

| File | What it plots | Source records | Values shown (verified against this pack) |
| --- | --- | --- | --- |
| `assets/01-flash-vs-model4-per-call.png` | Per-call averages, `gemini-3.8-flash-n` (579 calls) vs `gemini-4-hydrogen` (374 calls) | `gen_metadata` f1.f4.f2 (uncached input), f5 (cached input), f3 (output), f1.f11 (latency), f1.f12 (TTFT) | Uncached 3,538 → 14,655 (4.1×); cached 71,476 → 166,707 (2.3×); output 443 → 1,129 (2.55×); latency 4.03 s → 6.79 s (+68%); TTFT 1.72 s → 3.13 s (+82%) |
| `assets/02-context-growth-quadratic-burn.png` | Context per call vs call index for sessions `f12b0d46` (Nov 13, Flash) and `a1da8ba6` (Dec 16–18, Hydrogen High) | Per-call f2 + f5; caps from f1.f9.f10.f4 | Flash: 318 calls, peak 255,541 at call 229, one compaction (256k → 16k), cap 256,000. Hydrogen: 114 calls, peak 481,935 at call 110, 64 calls >200k, 22 calls >400k, cap 512,000 |
| `assets/03-session-timeline-and-lockout.png` | Prompt tokens per session for all 19 saved conversations, ordered by last-modified time (PT), colored by model | Per-session sum of f2 + f5; 429 events from `log/cli-*.log` | Nov 13 Flash marathon 34.44M / 318 calls; Dec 3 Hydrogen 32.85M / 159 calls; Dec 15 4.40M / 42 calls; Dec 18 08:12 27.67M / 114 calls; 429s on Dec 18 19:13 PT and Dec 21 09:57–09:58 PT. One undated empty conversation (0 steps) is shown as an open circle. |

Notes:
- Chart 3 dates are each session's last-modified timestamp converted from UTC to PT; the Dec 16–18 session's last modification is Dec 18 08:12 PT.
- "0 rate limits" for the Flash era means no HTTP 429 / `RESOURCE_EXHAUSTED` appears in any Flash-era conversation record; CLI log files only exist from Dec 15 onward.
- Draft images use relative paths (`assets/...`) inside `_drafts/agy-quota-drain-model-4/`. On publishing, move them to `assets/posts/YYYY-MM-DD-why-antigravity-drains-your-quota-in-a-dozen-turns/` and update the paths, per the README post/asset convention.

## Chart restyle (2026-12-21)

- Re-rendered all three figures with the blog's light-theme palette from `css/main.css`: background `#f8f9fa`, surface `#ffffff`, text `#212529`, muted text `#52585e`, border `#dfe5ea`, navy `#003366` (Flash), blue `#005CAB` (Dec 1 mixed session), gold `#b8860b` (Hydrogen). Lockout markers use `#9B2335`, since the site defines no error color. Font: Inter, the site's body font. Each figure sits on the light canvas with a subtle `#dfe5ea` border so it reads as a card in the site's dark mode too.
- Titles now state each figure's conclusion. Figure 3 (`03-...`) gained light era shading and a footnote that the logs cannot explain why the large Dec 3 session logged no 429. Figure 2 (`02-...`) shades the region above Flash's 256k cap.
- No data values changed; the same `agy_plot_data.json` export is used. `assets/plot_agy_quota.py` expects that numeric export next to itself (or as its first argument) and writes into the second argument directory.

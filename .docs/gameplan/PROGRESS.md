# PROGRESS — Magnet Jam: The Invisible Kingdom

- Game slug: `magnet-jam`
- Output root (absolute): `C:\Work\Game-dev\magnet-jam\.docs\gameplan\`
- Repository: `WaterWheelSite/magnet-jam` (private) · branch `main` · local repo root `C:\Work\Game-dev\magnet-jam\`
- Preset: **Standard** (`ASM-001`, `DEC-001`)
- Mode: **one-go** — Checkpoints 1–3 completed in this run without waiting for `"continue"`, as the user explicitly authorized no approvals and asked for the complete design + implementation plan in one go.
- Last updated: 2026-12-24 (Gates 1–6 design package complete; prototype and release evidence HOLD)

## Gate status

| Gate / checkpoint | Status | Evidence / note |
|---|---|---|
| Gate 1 — Understand (Checkpoint 1: Profile) | **PASS (design)** | `profile.md` complete; Experience Hypothesis falsifiable; classification axes separate; `module-activation.md` covers all 23 catalog modules (21 ACTIVE, 2 N/A, 0 BLOCKED); 7 registers + manifest + master initialized. |
| Gate 2 — Reuse audit | **PASS** | `reuse-register.csv` (24 rows) after inspecting local workspace and WaterWheelSite: no game-specific runtime code/art/audio reused; all Magnet Jam systems/assets NEW; `ORG-PIPE-01` CONFIGURE/COMPOSE; fonts REUSE under OFL 1.1. |
| Gate 3 — Design (Checkpoint 2: Design) | **PASS (design)** | All active modules written: mechanics, simulation, AI, levels (24 levels, 9 full samples, 2 JSON), narrative (32 beats, 3 endings), economy (zero-currency), reward map (24 DM rows), UI (18 screens), art (117 base assets/236 outputs), animation/audio (122 ANM, 85 SFX outputs, 28 music stems, 8 haptics), technical, accessibility/localization, analytics/privacy (38 events), QA (86 tests), release/legal, ethics (111 rows PASS at design), asset prompts (484 outputs + 2 fonts). |
| Gate 4 — Prototype result (Checkpoint 3) | **HOLD — awaiting prototype test results** | No greybox build or playtest exists in this design-only run; protocol, tasks, measures and thresholds are in `test-notes.md` §6; `OQ-004` open. Never claimed PASS. |
| Gate 5 — Design batches complete | **PASS (design)** | Batches A–D + final asset pack rebuilt into `GAME-DESIGN.md`; registers and traceability (629 links, 36/36 REQs) rebuilt; package validator run (see Validation performed). |
| Gate 6 — Release readiness (Checkpoint 3: handoff) | **HOLD — verification pending** | Design package complete; Unity build, automated/manual tests, playtest rounds, 100-run determinism, 30-min soak, save fault injection, accessibility measurements, ethics re-audit and legal/trademark/rating/store capture sign-off are pending (`OQ-012`). |

## One-go checkpoints

| Checkpoint | Status | Summary |
|---|---|---|
| 1 — Profile | Completed (internal, no stop) | Standard preset; 21 active / 2 N/A / 0 blocked modules; 24 open assumptions; initial decisions/OQ/risk/policy registers. |
| 2 — Design | Completed (internal, no stop) | Full Standard package: 18 screens, 24 levels (9 full samples, 2 JSON), 32 story beats + 3 endings, 24 Echoes, 24 reward rows, 122 ANM, 85 SFX variants, 28 music stems, 13 store assets, 2 fonts, 111 ethics rows, 86 tests, 484 generated prompts + 2 fonts, 629 traceability links. |
| 3 — Prototype result and handoff | Completed with honest `HOLD` | Gate 4 `HOLD` (no test evidence); Gate 6 `HOLD` (no build/legal evidence); asset pack coverage PASS; final handoff in `GAME-DESIGN.md` §19 and this file. |

## Design batch checklist

| Batch | Files | Status |
|---|---|---|
| A — Core play and content | `mechanics.md`, `simulation.md`, `ai-procedural.md`, `levels.md`, `data/levels/LVL-01-01.json`, `data/levels/LVL-04-06.json`, `narrative.md`, `economy.md`, `reward-map.md` | Written |
| B — Presentation | `screens-and-ui.md`, `art-assets.md`, `data/asset-register.csv`, `animation-audio.md` | Written |
| C — Engagement and operations | `analytics-privacy.md`; `monetization.md` and `retention.md` N/A under `DEC-010` (premium, no ads/IAP/live ops/retention) | Written / N/A |
| D — Technical, quality and release | `technical-plan.md`, `accessibility-localization.md`, `test-notes.md`, `release-legal.md`, `ethics-audit.md` | Written |
| Final — prompts, registers, master, tools | `asset-engine.md`, `deliverable-manifest.md`, `registers/*`, `GAME-DESIGN.md`, `PROGRESS.md`, `README.md`, `.gitignore`, `tools/*` | Written |

## Open counts (at handoff)

| Register / family | Count | Notes |
|---|---|---|
| Requirements | 36 (`REQ-001..036`) | P0/P1/P2; all traced; 629 total trace links |
| Assumptions | 24 (`ASM-001..024`) | All `Open`; starting values labelled `ASM`; confirm at design review |
| Decisions | 18 (`DEC-001..018`) | Recorded 2026-12-24 |
| Open questions | 12 (`OQ-001..012`) | `OQ-005` Deferred; rest Open with owners/needed-by |
| Risks | 18 active (`RSK-001..018`) | Owners/mitigations/early warnings recorded |
| Policy rows | 16 (`POL-001..016`) | Conservative values; **live verification pending** on every row |
| Ethics rows | 111 (`ETH-001..111`) | All PASS at design; 0 open FIX; release re-audit pending |
| Test cases | 86 (`TC-*`) | Specified / not run; execution HOLD |
| Rewards | 24 (`DM-001..024`) | Complete with reduced-motion alternatives |
| Screens | 18 (`SCR-*`) | Complete |
| Levels | 24 (`LVL-01-01..LVL-04-06`) | 9 full samples; 2 machine-readable JSON; 24 Echoes |
| Story beats / endings | 32 (`STB-001..032`) + 3 (`EPI-001..003`) | Two lines ≤72 chars each; skippable; 4 mystery boxes |
| Asset outputs | 117 base AST → 236 visual outputs; 122 ANM; 85 SFX; 28 music stems; 13 store; 2 fonts | Asset-engine coverage PASS, missing 0 |
| Entity IDs | 870 across 31 types | `registers/id-registry.md` |
| Traceability links | 629 | 36/36 requirements; entity families incl. all screens/levels/story/ANM/SFX/MUS/ANL/A11Y/DM |
| Manifest | 47 DEL rows (45 Written, 2 N/A) | `deliverable-manifest.md`; N/A modules: monetization, retention |

## Validation performed

- `python tools/build_assets.py` → `data/asset-register.csv` (119 rows: 117 base visual assets + 2 fonts), `asset-engine.md` (**484 generated outputs + 2 fonts, missing 0, prompt check failures 0**), `data/asset-counts.json`.
- `python tools/build_animation_audio.py` → `animation-audio.md` (122 ANM, 68 SFX bases → 85 variants, 14 music cues → 28 stems, 8 haptics).
- `python tools/embed_inventory.py` → embedded 117 base assets + 2 fonts into `art-assets.md` §5.3.
- `python tools/build_ethics.py` → `ethics-audit.md` (111 rows; EQ-01..EQ-21 coverage asserted; 0 open FIX).
- `python tools/build_test_notes.py` → `test-notes.md` (86 concrete test cases + playtest protocol).
- `python tools/build_traceability.py` → `registers/traceability.csv` (629 links; 36/36 requirements).
- `python tools/build_id_registry.py` → `registers/id-registry.md` (870 IDs across 31 types).
- `python tools/build_master.py` → `GAME-DESIGN.md` (complete master, register snapshots, traceability summary, final self-check).
- `python tools/validate_package.py` → **PASS, zero validation errors, zero warnings** (run after final edits; see `Validation result` below):
  - required deliverables present; register counts/IDs correct;
  - 18 screens, 24 launch levels, 9 full samples, 24 Echoes, 32 story beats (2 lines ≤72 chars each), 3 endings, 5 cast entries, 4 mystery boxes;
  - JSON sample levels structurally valid; logical canonical proofs: `LVL-01-01` 1 counted action/par 2 with 2/2 required goals; `LVL-04-06` 8 counted actions/par 9 with 7/7 required goals;
  - `asset-engine.md` 486 rows = 484 generated outputs + 2 fonts; zero missing, zero duplicates, zero prompt-check failures; `data/asset-register.csv` 119 rows;
  - all `ANM`, `SFX`, `MUS`, `HAP`, `AST`, `STORE`, `SCR`, `LVL`, `STB`, `EPI`, `TC`, `ANL`, `ETH`, `OBJ`, `MECH`, `SYS`, `CMP`, `A11Y`, `DM`, `AIB`, `CH`, `JRN`, `UL`, `RES`, `REQ`, `ASM`, `DEC`, `OQ`, `RSK`, `POL` references resolve; no unspecified placeholder tokens; manifest has no Planned/Blocked rows.
- **Not run / HOLD:** no Unity project, build, EditMode/PlayMode test, 100-run determinism, 30-min soak, save fault injection, accessibility measurement, playtest, store capture or legal/trademark/rating review exists. Package-level logical validation is **not** a physics replay; Unity solver/playtest evidence remains required.

## Next actions

| # | Action | Owner | Needed by |
|---|---|---|---|
| 1 | Review package; confirm/revise `ASM-001..024` (preset, Windows PC, premium price, scope, audience, team/budget, tuning constants, analytics opt-in, art approach, language). | User / product owner | Design review / M0 |
| 2 | Resolve `OQ-001` (title/trademark), `OQ-003` (rating), `OQ-006` (team/budget), `OQ-007` (English-only), `OQ-008` (price/demo), `OQ-009` (AI/tool disclosure), `OQ-010` (analytics processor/privacy), `OQ-011` (legal sign-off) as their milestones require. | Assigned owners | M0–M5 |
| 3 | Bootstrap Unity 6 LTS project; pin exact patch/package versions; configure Windows PC profile in `unity-publishing-pipeline`; add `BUILD.md`, ThirdPartyNotices and string-table export from keyed docs. | Tech lead | M1 start |
| 4 | Build the 3-room greybox prototype (`test-notes.md` §6) and run Round 1 with 5 target testers; record Gate 4 outcome; fix/retest with ≥3 testers if a threshold fails. | Game designer + QA | Before content scale (M2) |
| 5 | Implement production systems (`technical-plan.md`, `simulation.md`, `ai-procedural.md`); run EditMode/PlayMode tests, 100-run determinism on 2 PC classes, save fault injection. | Gameplay/tools devs | M2–M4 |
| 6 | Generate/commission assets in `asset-engine.md` batch order; replace all `TEMP-ASSET-*`; review 2.5D look, accessibility, licences and AI disclosure. | Art director + audio designer | M3 content freeze |
| 7 | Run Round 2 playtest (5–8 testers incl. ≥2 accessibility/low-skill); full test suite, 5-resolution/150% text/pseudo-locale, muted/reduced-motion passes, 30-min soak, store captures, ethics re-audit, legal/privacy/rating sign-off. | QA lead / producer / legal | M4–M6 |
| 8 | Finalize store page, real screenshots/trailer, policy register live re-check, release candidate CI artifact, sign-offs and submission. | Producer + legal + QA | M5–M6 |

**Handoff state:** Design package complete at Standard depth; **no build, test execution, playtest or legal sign-off evidence exists**. Gate 4 and Gate 6 remain `HOLD` until real evidence is produced. The next concrete action is the 3-room greybox prototype + Round 1 playtest after assumption review and Unity bootstrap.

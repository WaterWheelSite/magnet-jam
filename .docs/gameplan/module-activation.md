# Module Activation Report — Magnet Jam: The Invisible Kingdom

- Preset: **Standard** (`ASM-001`, `DEC-001`)
- Classification summary: Puzzle / gentle narrative adventure; level-session; 4 chapters × 6 levels; **2.5D** side-view (3D-rendered sprites on 2D gameplay plane); keyboard + mouse and gamepad on Windows PC; premium one-time purchase; small team.
- Experience Hypothesis: as stated in `profile.md` (falsifiable; Gate 4 tests 5 target players).
- Active module count: **21** · NOT APPLICABLE: **2** · BLOCKED: **0** (`DEC-011`).

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core for every game; user brief supplies premise, fantasy and 4-chapter arc. | User brief (`FACT-USER`), classification and routing references | `profile.md` | Gate 1 checklist; hypothesis falsifiable |
| Mechanics and interaction | ACTIVE | Core magnetic verbs, rules, controls, tutorial, hints, failure and recovery are the game. | `profile.md`, simulation, reward reference | `mechanics.md` | Mechanics acceptance checklist; MECH tests |
| UI and screens | ACTIVE | Standard requires full screen map, popups, tokens, components and focus/back rules. | `mechanics.md`, art/2.5D look, accessibility rules | `screens-and-ui.md` | UI acceptance checklist; UI tests |
| Player experience | ACTIVE | Always-loaded lens; needs, psych rationale and evidence strength are recorded for every mechanic. | `profile.md`, player-experience reference | Rationale in `profile.md`, `mechanics.md`, `levels.md`, `narrative.md` | Psych rationale present per mechanic; Thank You Test |
| Prototype and validation | ACTIVE | Gate 4 greybox pass test must be defined; no build yet means `HOLD` until tested. | Quality-gates reference, `test-notes.md` | Prototype protocol in `test-notes.md` §6; Gate 4 status in `PROGRESS.md` | Gate 4 thresholds; `OQ-004` |
| Reuse audit | ACTIVE | Must inspect workspace and WaterWheelSite before designing new systems. | Local workspace, WaterWheelSite repos, reuse reference | `reuse-register.csv` | Gate 2 checklist; every row has evidence and decision |
| Technical architecture | ACTIVE | Unity 6 LTS project needs systems, deterministic solver, save, budgets, CI and strip list. | Unity standards, mechanics, simulation, accessibility, analytics | `technical-plan.md` | Technical acceptance checklist; SAVE/PERF tests |
| Art and asset pipeline | ACTIVE | 2.5D look, 4 worlds × 4 layers, characters, objects, UI, VFX and asset budgets are required. | Dimension guide, art module, UI palette, asset prompt rules | `art-assets.md`, `data/asset-register.csv`, `asset-engine.md` | Art acceptance checklist; asset coverage audit |
| QA and playtesting | ACTIVE | Standard requires test cases across all areas, two playtest rounds and a gate record. | Requirements, all active modules, QA module | `test-notes.md`, `registers/traceability.csv` | QA acceptance checklist; ≥70 test cases; coverage audit |
| Accessibility and localization | ACTIVE | Colour-coded polarity, motion, story captions and keyboard/gamepad play require measurable rules. | Accessibility module, UI tokens, animation/audio | `accessibility-localization.md` | A11Y tests; checklist |
| Level and content design | ACTIVE | 24 authored rooms, 9 full samples, difficulty curve, data format and hint solutions are core. | Mechanics, simulation, narrative, AI, audio | `levels.md`, `data/levels/*.json` | Level validation; solvability and sample coverage |
| Narrative and world | ACTIVE | User brief specifies story-driven 4 chapters, Magnet Souls and final polarity decision. | User brief, level map, art direction | `narrative.md` | Story/cast/mystery-box acceptance checks; NAR tests |
| Progression and economy | ACTIVE | Chapter unlocks, 24 Memory Echoes and third-ending unlock exist; no currency, shop or upgrades invented. | Level map, narrative, mechanics | `economy.md` | Zero-currency progression checklist; PROG tests |
| Simulation and systems | ACTIVE | Magnetic force, polarity rules, chains, deterministic update order and creature auras are a real system model. | Mechanics, Unity standards | `simulation.md` | Simulation acceptance checklist; SIM tests |
| AI and procedural systems | ACTIVE | Magnet Souls need four deterministic behaviour FSMs (Lark, Nim/Orla, Sleeper, city cores); no procedural generation. | Mechanics, simulation, levels | `ai-procedural.md` | AI acceptance checklist; AI tests |
| Animation and audio | ACTIVE | Every state, world layer, button, character, VFX and reward hit needs motion and sound; 2.5D look requires ambient layer loops. | Art, UI, game-feel reference, accessibility limits | `animation-audio.md` | Animation/audio acceptance checklist; AUD tests; `asset-engine.md` rows |
| Monetization and live ops | NOT APPLICABLE | `ASM-003`/`DEC-010`: premium one-time PC game with no ads, IAP, subscription, events or live operations. No ad/IAP/placement file created. | Business model | `N/A — premium one-time purchase; no ads, IAP, subscriptions or live ops` | Re-check if model changes (`OQ-008`) |
| Retention | NOT APPLICABLE | No daily rewards, streaks, daily puzzles, notifications, events or return-visit loop; story game has natural stopping points. `N/A — no retention system; closure owned by reward/level design`. | Business model, player promise | `N/A — no retention system` | Re-check if live ops added later |
| Analytics and privacy | ACTIVE | Optional opt-in anonymised analytics and consent gate are used to validate difficulty and funnel; no vendor named. | Analytics module, technical plan, release/legal | `analytics-privacy.md` | Analytics acceptance checklist; ANL tests |
| Release and legal | ACTIVE | Standard requires policy register, store checklist, rating/privacy/licence/IP review, production plan and risk register. | Release module, policy template, all modules | `release-legal.md`, `registers/policy-register.md`, `registers/risk-register.md` | Release checklist; REL tests |
| Ethics | ACTIVE | Full `EQ-01..EQ-21` audit at Standard depth; no ads/IAP simplifies but does not remove the audit. | Ethics reference, all screens/mechanics/features | `ethics-audit.md` | All rows PASS at design stage; zero open FIX; release re-audit pending |
| Game feel and reward | ACTIVE | Feedback ladder, reward map, six-step colour combo, pitch ladder, quiet dip and reduced-motion alternatives are required. | Game-feel reference, animation/audio, UI | `reward-map.md`, combo table in `art-assets.md`/`animation-audio.md` | Reward-map checklist; DM tests |
| Asset prompts | ACTIVE | Mandatory for every preset: every AST variant, ANM sheet, SFX variant, music stem and store asset gets one standalone prompt. | Asset register, animation/audio specs, store plan | `asset-engine.md` | Coverage audit `PASS — zero missing prompts`; validator |

## Notes
- Every conditional module has an explicit status and reason; no module is silently omitted.
- **Multiplayer / networking / social:** not requested; no network module exists. Marked `N/A — single-player offline game; no networking, server trust or moderation needed`.
- **Combat, physics, puzzle rules and education:** designed inside `mechanics.md`, `simulation.md`, `ai-procedural.md` and `levels.md`, not as separate modules.
- **Files not created because their modules are N/A:** `monetization.md`, `retention.md` — recorded as `N/A — reason` in `deliverable-manifest.md` and `GAME-DESIGN.md`.
- **Analytics privacy trade-off:** opt-in, no personal data, no third-party SDK inside gameplay logic; the game is fully playable offline and with consent declined.
- **Module count reconciliation:** 23 catalog rows; 21 ACTIVE, 2 NOT APPLICABLE, 0 BLOCKED.

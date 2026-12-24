# Deliverable Manifest — Magnet Jam: The Invisible Kingdom

- **Preset:** Standard (`ASM-001`, `DEC-001`)
- **Output root:** `.docs/gameplan/`
- **Package date:** 2026-12-24
- **Status legend:** `Written` = file delivered in this package; `N/A — reason` = omitted because the module/feature does not apply; `HOLD` = expected evidence not yet available (build/test/legal). Status is not a claim that a gate or build passed.

| ID | File | Purpose | Module | Status | Preset required | Owner | Dependencies | Acceptance criteria |
|---|---|---|---|---|---|---|---|---|
| `DEL-001` | `GAME-DESIGN.md` | Complete master document rebuilt after every gate/batch | SKILL | Written | All | Designer | All files/registers | Reflects all sections, register snapshots, traceability, self-check |
| `DEL-002` | `PROGRESS.md` | Gate/batch checklist, next actions, open counts | SKILL | Written | All | Producer/designer | All registers/files | Current; one-go mode and HOLD items stated honestly |
| `DEL-003` | `profile.md` | Game Profile, hypothesis, classification, risks, smallest prototype | Game understanding | Written | All | Designer | User brief | Gate 1 checklist; hypothesis falsifiable |
| `DEL-004` | `module-activation.md` | Module Activation Report (21 ACTIVE, 2 N/A, 0 BLOCKED) | Game understanding | Written | All | Designer | Catalog/routing reference | Every module has status + reason |
| `DEL-005` | `reuse-register.csv` | Gate 2 reuse audit with evidence and NEW/REUSE/CONFIGURE/COMPOSE decisions | Reuse audit | Written | All | Tech lead | Workspace + WaterWheelSite inspection | Every row has decision, evidence, limitations, tests, reuse-failure rationale |
| `DEL-006` | `mechanics.md` | Core loop, controls, rules, objects, physics summary, tutorial, hints, recovery, mechanics | Mechanics | Written | All | Designer | Simulation/AI/levels/reward | Mechanics acceptance checklist; psych rationale per mechanic |
| `DEL-007` | `reward-map.md` | 6-step colour/pitch combo and `DM-001..DM-024` reward rows | Game feel/reward | Written | All | Designer | Game-feel reference, audio/anim specs | Every row complete; reduced-motion; no paid/chance reward |
| `DEL-008` | `ethics-audit.md` | Full `EQ-01..EQ-21` ethics audit | Ethics | Written | Standard/Full | Designer/producer | All features/screens | 111 rows, all PASS at design, 0 open FIX, release re-audit pending |
| `DEL-009` | `test-notes.md` | 86 test cases, coverage, matrices, playtest protocol, gate status | QA | Written | All | QA lead | Requirements, specs | ≥84 tests; every applicable area; HOLD stated honestly |
| `DEL-010` | `screens-and-ui.md` | 18 screens, flow, UI tokens, typography, layout, components, scene/prefab plan | UI | Written | Standard/Full | UI/UX + designer | Mechanics, art, accessibility | UI acceptance checklist; every screen specified |
| `DEL-011` | `levels.md` | 4×6 launch map, difficulty curve, data format, 9 full samples, pipeline | Level/content | Written | All | Level designer | Mechanics, simulation, AI, narrative | Level acceptance checklist; 9 full samples; 24 IDs |
| `DEL-012` | `narrative.md` | Premise, cast, 32 story beats, 3 endings, mystery boxes, world changes | Narrative | Written | If active (ACTIVE) | Narrative lead | User brief, level map | Narrative checklist; 32 beats × 2 lines ≤72 chars; 4 mystery boxes |
| `DEL-013` | `economy.md` | Zero-currency progression, unlock schedule, Echo collection, integrity | Progression/economy | Written | If active (ACTIVE) | Designer | Level/narrative | All 24 levels, unlock schedule, no paid/negative/clock exploit; simulator N/A reason |
| `DEL-014` | `simulation.md` | Magnetic force model, fixed-point update order, chains, invariants, validation scenarios | Simulation/systems | Written | If active (ACTIVE) | Tech lead/designer | Mechanics, Unity standards | System boundary/entities/update order/tuning/scenarios; simulator N/A reason |
| `DEL-015` | `ai-procedural.md` | Lark, Nim & Orla, Sleeper, City Cores FSMs; determinism, budgets, validation | AI/procedural | Written | If active (ACTIVE) | Gameplay dev/designer | Simulation, levels | AI acceptance checklist; no generative content; scenarios |
| `DEL-016` | `art-assets.md` | Art direction, 2.5D look system, budgets, placeholder policy, full base-asset inventory | Art/assets | Written | Standard/Full | Art director | Dimension guide, UI tokens, prompts | Art checklist; 4-layer worlds; 117 base assets + 2 fonts inventory |
| `DEL-017` | `animation-audio.md` | 122 animations, 68 SFX bases/85 outputs, 14 music cues/28 stems, 8 haptics, mix/reduced-motion rules | Animation/audio | Written | If active (ACTIVE) | Animator/audio designer | Art, UI, reward map, a11y | Animation/audio checklist; every row has timing/priority/reduced-motion/sound-off |
| `DEL-018` | `monetization.md` | Ad/IAP/live-ops design | Monetization/live ops | **N/A — premium one-time PC game; no ads, IAP, subscriptions, events or live ops (`DEC-010`)** | If active | Product owner | — | Not created; reason recorded in activation/manifest/master |
| `DEL-019` | `retention.md` | Daily/streak/event/notification retention design | Retention | **N/A — no daily loop, streak, notification, event or return-pressure system; story game has natural stopping points (`DEC-010`)** | If active | Product owner | — | Not created; reason recorded in activation/manifest/master |
| `DEL-020` | `technical-plan.md` | Unity 6 LTS baseline, 17 systems, component map, save, determinism, budgets, CI, debug strip | Unity engineering | Written | Standard/Full | Tech lead | Simulation, accessibility, analytics | Technical acceptance checklist; build/test evidence HOLD |
| `DEL-021` | `accessibility-localization.md` | Measurable a11y rules, settings, English localization, pseudo-locale, workflow | Accessibility/localization | Written | Standard/Full | Accessibility lead | UI, animation/audio | A11Y checklist; build measurements HOLD |
| `DEL-022` | `analytics-privacy.md` | 38 opt-in events, KPIs, decision rules, consent, privacy safeguards | Analytics/privacy | Written | If telemetry (ACTIVE) | Producer/privacy reviewer | Analytics module, release/legal | Event schema/consent/KPIs/decision rules; build tests HOLD |
| `DEL-023` | `release-legal.md` | Policy use, MVP/cut list, roles, milestones, budget, store copy, soft launch, 90-day plan, legal/privacy/licences/IP | Release/legal | Written | Standard/Full | Producer/legal | Policy register, risk register, all modules | Release checklist; legal sign-off HOLD |
| `DEL-024` | `asset-engine.md` | Standalone prompts for 484 generated outputs + 2 source-only fonts | Asset prompts | Written | All (mandatory) | Art director/tools | Asset/anim/audio/store specs | Coverage PASS, missing 0, prompt check failures 0, no TEMP-ASSET |
| `DEL-025` | `registers/*` | Requirements, IDs, assumptions, decisions, OQs, risks, policy, traceability | Registers | Written | Per preset | Producer/designer | All files | Every register current; IDs resolve; traceability covers 36/36 REQs |
| `DEL-026` | `deliverable-manifest.md` | This manifest | SKILL | Written | All | Producer | All deliverables | Every item Written or N/A — reason |
| `DEL-027` | `data/asset-register.csv` | Full asset contract rows for 117 base assets + 2 fonts | Art/assets | Written | Standard/Full | Art director | spec_assets.py | 119 rows; every base/variant and acceptance check |
| `DEL-028` | `data/levels/LVL-01-01.json` | Machine-readable tutorial level sample (`magnet-level/1`) | Level/content | Written | Standard/Full | Level designer | Level schema | JSON valid; references resolve; canonical steps valid; par 2 |
| `DEL-029` | `data/levels/LVL-04-06.json` | Machine-readable finale level sample (`magnet-level/1`) | Level/content | Written | Standard/Full | Level designer | Level schema, narrative | JSON valid; all goals produced; par 9; ending music map |
| `DEL-030` | `README.md` | Repository landing page, map, validation commands, status | Repository | Written | Supporting | Producer | All files | Accurate counts/links/status |
| `DEL-031` | `.gitignore` | Unity/Python/secrets/build ignore rules | Repository | Written | Supporting | Tech lead | — | Unity generated folders, LFS-unfriendly artifacts, secrets ignored |
| `DEL-032` | `tools/build_ethics.py` | Builds ethics audit and asserts EQ coverage | Tooling | Written | Supporting | Designer | ethics reference | Generates 111 rows; asserts 21/21 EQ coverage |
| `DEL-033` | `tools/spec_assets.py` | Single source for 117 visual assets, 13 store assets, 2 fonts | Tooling | Written | Supporting | Art director | Asset module | Asserts 236 visual outputs |
| `DEL-034` | `tools/spec_anim.py` | Single source for 122 animation sheets | Tooling | Written | Supporting | Animator | Animation module | Asserts 122 unique ANM IDs |
| `DEL-035` | `tools/spec_audio.py` | Single source for 68 SFX bases, 14 music cues, 8 haptics | Tooling | Written | Supporting | Audio designer | Audio module | 85 SFX outputs, 28 stems |
| `DEL-036` | `tools/build_assets.py` | Builds asset-register.csv, asset-engine.md, asset-counts.json | Tooling | Written | Supporting | Art director | spec_assets/anim/audio | 484 prompts, 0 missing, 0 failures |
| `DEL-037` | `tools/build_animation_audio.py` | Builds animation-audio.md | Tooling | Written | Supporting | Animator/audio | spec_anim/audio | 122 ANM, 68 SFX bases, 14 cues, 8 haptics |
| `DEL-038` | `tools/embed_inventory.py` | Embeds base-asset inventory into art-assets.md | Tooling | Written | Supporting | Art director | spec_assets | 119 inventory rows embedded |
| `DEL-039` | `tools/spec_tests.py` | Single source for 86 test cases | Tooling | Written | Supporting | QA lead | Test plan | 86 unique TC IDs; 15 prefixes |
| `DEL-040` | `tools/build_test_notes.py` | Builds test-notes.md | Tooling | Written | Supporting | QA lead | spec_tests | 86 cases + playtest protocol |
| `DEL-041` | `tools/build_traceability.py` | Builds registers/traceability.csv | Tooling | Written | Supporting | Producer | All specs/registers | 629 links; 36/36 REQs; test IDs resolve |
| `DEL-042` | `tools/build_id_registry.py` | Builds registers/id-registry.md from package files/specs | Tooling | Written | Supporting | Producer | All specs/registers | Every entity ID listed with owner/status |
| `DEL-043` | `tools/validate_package.py` | Package/content/prompt/traceability/ID validator | Tooling | Written | Supporting | QA lead/tech lead | All specs/docs | Exits 0 with zero errors on completed package; reports warnings separately |
| `DEL-044` | `data/asset-counts.json` | Generated asset counts for other docs/tools | Tooling | Written | Supporting | Art director | build_assets | 484 generated, 236 visual, 122 ANM, 85 SFX, 28 music, 13 store, 2 fonts |
| `DEL-045` | `registers/traceability.csv` | Requirement/entity → design/system/component/asset/test links | Registers | Written | Standard/Full | Producer | Requirements/specs | 629 links; 36/36 requirements; all test IDs exist |
| `DEL-046` | `registers/id-registry.md` | Complete entity ID registry with owning file and status | Registers | Written | All | Producer | All specs/docs | Every ID has owning file and status; no unspecified placeholders |
| `DEL-047` | `tools/build_master.py` | Builds `GAME-DESIGN.md` with all sections, register snapshots, traceability summary and final self-check | Tooling | Written | Supporting | Producer | All files/specs/registers | Master rebuilt after every gate/batch with current counts and HOLD status |

## Omitted deliverables and N/A rule

| Catalog item | Status | Reason |
|---|---|---|
| `monetization.md` | N/A | `ASM-003`/`DEC-010`: premium one-time Windows PC game; no ads, IAP, subscriptions, events or live ops. No placements/IAP products exist. |
| `retention.md` | N/A | No daily rewards, streaks, daily puzzle, notifications, events or return-pressure loop. Natural stopping points are specified in `profile.md`, `mechanics.md`, `reward-map.md` and `release-legal.md` §4. |
| Shop / Ad offer / Daily / Rate / Parent Gate / Purchase-Restore / Notification settings / Language selector screens | N/A | No commerce, ads, daily loop, external links or localization choice exist; consent is optional and non-blocking (`screens-and-ui.md` §1). |
| `data/strings/en.csv` | Planned production output (not an empty placeholder) | It is generated from the keyed story/UI tables in `narrative.md` and `screens-and-ui.md` during Unity bootstrap; no empty file was created here. |
| Build/test evidence, playtest logs, store captures, legal sign-offs | HOLD | No Unity project, build, playtest or legal review was possible in this design-only run (`OQ-004`, `OQ-012`); `PROGRESS.md` lists exact next actions. |

## Manifest rules check
- Every Planned deliverable was produced; no empty placeholder files were created.
- Both N/A modules have reasons copied into `module-activation.md` and `GAME-DESIGN.md`.
- All additional files referenced by active modules (`data/asset-register.csv`, level JSON samples, specs, builders, validator) are listed.
- `asset-engine.md` is final, built from stable specs; `tools/validate_package.py` recomputes coverage and reports zero missing prompts.

# Magnet Jam — The Invisible Kingdom

A 2.5D story-driven magnetic puzzle adventure about **Mags**, a tiny two-pole spark who can pull and push a drifting world back together — and must decide how close it should be.

> *An invisible force connects everything in the world. Sometimes the things you push away are exactly what you need to bring back.*

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a **design package, not a Unity project or playable build**.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document with register snapshots, traceability summary and final self-check.
- **Progress, next actions & honest HOLD items:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — 484 standalone prompts (236 visual variants, 122 animation sheets, 85 SFX variants, 28 music stems, 13 store assets) plus 2 source-only OFL fonts; zero missing prompts.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (21 ACTIVE, 2 N/A, 0 BLOCKED) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, rules, objects, tutorial, hints, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Fixed-point magnetic/chain simulation & validation scenarios | [`simulation.md`](.docs/gameplan/simulation.md) |
| Magnet Soul FSMs (Lark, Nim & Orla, Sleeper, City Cores) | [`ai-procedural.md`](.docs/gameplan/ai-procedural.md) |
| 4 chapters × 6 levels, difficulty curve, 9 full samples, JSON data format | [`levels.md`](.docs/gameplan/levels.md) |
| Machine-readable level samples | [`data/levels/LVL-01-01.json`](.docs/gameplan/data/levels/LVL-01-01.json), [`data/levels/LVL-04-06.json`](.docs/gameplan/data/levels/LVL-04-06.json) |
| Cast, 32 story beats, 3 endings, mystery boxes, world restoration | [`narrative.md`](.docs/gameplan/narrative.md) |
| Zero-currency progression, unlocks, Echoes, day-1/7/30 journey | [`economy.md`](.docs/gameplan/economy.md) |
| 6-step reward combo and 24 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 18 screens, UI tokens, typography, components, scene/prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, 2.5D look system, budget, full asset inventory | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 122 animations, 68 SFX bases/85 variants, 14 music cues/28 stems, haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, 17 systems, save, determinism, budgets, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility (`A11Y-01..18`) and English/pseudo-locale workflow | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| 38 opt-in events, KPIs, decision rules, consent/privacy | [`analytics-privacy.md`](.docs/gameplan/analytics-privacy.md) |
| 86 concrete tests, matrices, playtest protocol, Gate 4/6 HOLD record | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store copy, milestones, budget, soft launch, 90-day plan, legal/privacy/licences/IP | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Full ethics audit (`EQ-01..EQ-21`, 111 rows, 0 open FIX at design) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Reuse audit (24 rows) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers (requirements, IDs, assumptions, decisions, OQs, risks, policy, traceability) | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; 3D-rendered sprites on a 2D gameplay plane, layered sets, 3 parallax layers + foreground.
- **Core rule:** opposite polarities attract, matching polarities repel — Crimson `+` vs Azure `−`; Mags switches polarity, holds Magnet Grip on one target, rides anchors, moves relay chains, and calms magnet-soul Aura.
- **Scope:** 4 chapters × 6 handcrafted levels = 24 rooms; 6 core mechanics; 4 soul behaviours; 24 optional Memory Echoes; 3 endings; 32 story beats; 18 screens.
- **Platform / model (assumptions pending confirmation):** Windows PC (Steam), keyboard+mouse and gamepad, English-only launch, premium one-time purchase; **no ads, IAP, subscriptions, notifications, live ops or multiplayer**.
- **Assets:** 117 base visual assets → 236 visual outputs; 122 animation sheets; 85 SFX variants; 28 music stems; 13 store assets; 2 OFL fonts; **484 generated prompts + 2 source-only fonts, zero missing**.
- **Validation:** 36 requirements, 86 tests, 629 traceability links, 870 registered IDs; package validator passes with zero errors/warnings at design stage.

## Status

- **Design package:** complete at Standard depth (Gates 1, 2, 3 and 5 pass at design level).
- **Prototype result (Gate 4):** `HOLD — awaiting prototype test results` — no greybox build or 5-player Round 1 has been run.
- **Release readiness (Gate 6):** `HOLD — verification pending` — no Unity build, automated/manual test run, determinism/soak, accessibility measurement, store capture, trademark, privacy or legal sign-off yet.
- **Next steps:** review and confirm `ASM-001..ASM-024`; bootstrap Unity 6 LTS and pin package versions; build the 3-room greybox and run the Gate 4 playtest; then proceed to the vertical slice and production milestones in `release-legal.md` §2.4.

## Validate and regenerate the package

Requires Python 3.10+ (standard library only; no pip installs).

```powershell
python tools\validate_package.py
```

Expected final line: `RESULT: PASS — zero validation errors`.

Regenerate generated documents and registers after editing specs:

```powershell
python tools\build_assets.py
python tools\build_animation_audio.py
python tools\embed_inventory.py
python tools\build_ethics.py
python tools\build_test_notes.py
python tools\build_traceability.py
python tools\build_id_registry.py
python tools\build_master.py
python tools\validate_package.py
```

`validate_package.py` checks required files, registers, 18 screens, 24 levels, 9 full samples, 32 story beats (two lines ≤72 chars), 24 Echoes, 3 endings, 4 mystery boxes, 86 test IDs, 629 traceability links, 486 asset-engine rows (484 generated + 2 fonts), 119 asset-register rows, JSON level structure and canonical logical proofs (`LVL-01-01`: 1 action/par 2; `LVL-04-06`: 8 actions/par 9), forbidden placeholders and cross-file ID resolution. It is **not** a Unity physics replay or playtest.

## Working assumptions

Every value marked `ASM` in [`.docs/gameplan/registers/assumptions.md`](.docs/gameplan/registers/assumptions.md) is a starting assumption pending confirmation or measured evidence — notably the Standard preset, Windows PC (Steam) target, premium model and price, 9+ audience, 24-level scope, team/budget/timeline, tuning constants, 2.5D art pipeline, English-only launch and opt-in analytics. Open decisions and questions are tracked in `registers/decision-log.md` and `registers/open-questions.md`; risks in `registers/risk-register.md`; platform policy rows in `registers/policy-register.md` (live re-verification pending).

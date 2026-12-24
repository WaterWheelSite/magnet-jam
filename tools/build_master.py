#!/usr/bin/env python3
"""Build the complete master document GAME-DESIGN.md from the package files and specs."""
from __future__ import annotations
import csv, re
from collections import Counter
from pathlib import Path
from spec_assets import ASSETS, FONTS, STORE, visual_output_ids
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS
from spec_tests import TESTS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"

def read(rel): return (DOCS / rel).read_text(encoding="utf-8")

def section(text, start, end):
    i = text.index(start)
    j = text.index(end, i + len(start)) if end else len(text)
    return text[i:j].strip()

def table_rows(text, prefix):
    out = []
    for line in text.splitlines():
        if re.match(r"^\|\s*`?" + re.escape(prefix), line):
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            out.append(cols)
    return out


def demote(md):
    lines = md.splitlines()
    if lines and lines[0].startswith("## "):
        lines = lines[1:]
    out = []
    for line in lines:
        if line.startswith("### "):
            line = "##### " + line[4:]
        elif line.startswith("## "):
            line = "#### " + line[3:]
        out.append(line)
    return "\n".join(out).strip()

def clean_md(s):
    return s.replace("`", "").strip()

REQ = read("registers/requirements.md")
ASM = read("registers/assumptions.md")
DEC = read("registers/decision-log.md")
OQ = read("registers/open-questions.md")
RSK = read("registers/risk-register.md")
POL = read("registers/policy-register.md")
ETH = read("ethics-audit.md")
PROF = read("profile.md")
ACT = read("module-activation.md")
MECH = read("mechanics.md")
SIM = read("simulation.md")
AIP = read("ai-procedural.md")
LEV = read("levels.md")
NAR = read("narrative.md")
ECO = read("economy.md")
REW = read("reward-map.md")
SCR = read("screens-and-ui.md")
ART = read("art-assets.md")
AA = read("animation-audio.md")
TECH = read("technical-plan.md")
A11Y = read("accessibility-localization.md")
ANL = read("analytics-privacy.md")
TEST = read("test-notes.md")
REL = read("release-legal.md")
MAN = read("deliverable-manifest.md")
ENG = read("asset-engine.md")

counts = dict(total_generated=len(visual_output_ids()) + len(ANIMS) + sum(len(s["variants"]) for s in SFX) + sum(len(m["layers"]) for m in MUSIC) + len(STORE),
              visual=len(visual_output_ids()), anim=len(ANIMS), sfx=sum(len(s["variants"]) for s in SFX), music=sum(len(m["layers"]) for m in MUSIC), store=len(STORE), fonts=len(FONTS), bases=len(ASSETS))
with (DOCS / "registers" / "traceability.csv").open(encoding="utf-8") as f:
    trace = list(csv.DictReader(f))
trace_types = Counter(r["entity_type"] for r in trace)
trace_reqs = len({r["requirement_id"] for r in trace})
man_rows = re.findall(r"^\|\s*`DEL-\d{3}`\s*\|[^|]+\|[^|]+\|[^|]+\|\s*([^|]+?)\s*\|", MAN, re.M)
man_counts = Counter("Written" if x == "Written" else "N/A — reason" for x in man_rows)

# launch map section
launch = section(LEV, "## 4. Launch map (all 24 levels)", "## 5. Example content")
# cast & mystery
cast = section(NAR, "## 2. Cast", "## 3. Story arc")
mystery = section(NAR, "## 6. Mystery boxes", "## 7. How the world visibly changes")
endings = section(NAR, "## 5. Endings and epilogues", "## 6. Mystery boxes")
reward_combo = section(REW, "## 1. Colour / pitch combo (6 steps)", "## 2. Reward map rows")
a11y_table = section(A11Y, "## 1. Accessibility requirements", "### 1.1 Settings controls")
milestones = section(REL, "### 2.4 Milestones, durations and exit criteria", "### 2.5 Work breakdown and pipelines")
ethics_summary = section(ETH, "## Audit summary", "## Sign-off")

# requirements snapshot
req_rows = table_rows(REQ, "REQ-")
asm_rows = table_rows(ASM, "ASM-")
dec_rows = table_rows(DEC, "DEC-")
oq_rows = table_rows(OQ, "OQ-")
rsk_rows = table_rows(RSK, "RSK-")
pol_rows = table_rows(POL, "POL-")

L = []
L.append("# Magnet Jam — The Invisible Kingdom — Master Game Design and Implementation Plan\n")
L.append("> *An invisible force connects everything in the world. Sometimes the things you push away are exactly what you need to bring back.*\n")
L.append("## Document control\n")
L.append("| Field | Value |")
L.append("|---|---|")
L.append("| Game / slug | **Magnet Jam — The Invisible Kingdom** / `magnet-jam` |")
L.append("| Output root | `.docs/gameplan/` (absolute: `C:\\Work\\Game-dev\\magnet-jam\\.docs\\gameplan\\`) |")
L.append("| Repository | `WaterWheelSite/magnet-jam` (private; created and pushed from this package) |")
L.append("| Preset | **Standard** (`ASM-001`, `DEC-001`) — 9 full level samples (within 5–10), full ethics audit, core traceability, mandatory asset prompts |")
L.append("| Mode | **One-go** — Checkpoints 1–3 completed in one run without waiting for `continue` (user explicitly requested no approvals and the complete design + implementation plan in one go) |")
L.append("| Package date | 2026-12-24 |")
L.append("| Status | **Design package complete (design-level gates pass); prototype and release gates `HOLD`** — no Unity project, build, playtest or legal sign-off exists yet |")
L.append("| Start here | This file; `PROGRESS.md` for next actions; `deliverable-manifest.md` for every deliverable; `asset-engine.md` for prompts |")
L.append("| Source of truth | Owning files under `.docs/gameplan/`; this master is rebuilt from them by `tools/build_master.py` |")
L.append("")
L.append("## 1. Executive summary\n")
L.append("**Magnet Jam — The Invisible Kingdom** is a family-friendly **2.5D story-driven magnetic puzzle adventure** for Windows PC (Steam, premium one-time purchase, keyboard+mouse and gamepad, English-only launch). The player is **Mags**, a tiny two-pole magnetic creature who wakes in the abandoned Cinderworks foundry and accidentally starts **The Unthreading** by waking **The First Engine**. Across **4 chapters × 6 handcrafted rooms = 24 levels**, Mags uses one simple rule — **opposite polarities attract, matching polarities repel** — to pull and push loose bodies, ride magnetic anchors, move linked chains and care for **Magnet Souls**, while learning that the world's magnetic Lattice was deliberately separated to keep **The Unison** asleep. At the Last Polarity, the player chooses **One Pull** (reconnect everything), **Many Repels** (preserve separation) or — with all 24 optional Memory Echoes — **A Lattice of Many Poles** (a balanced third way).\n")
eth_count = len(table_rows(ETH, "ETH-"))
L.append(f"**What is in this package:** Standard-preset design and implementation plan with **{counts['total_generated']} generated asset prompts + {counts['fonts']} source-only fonts**, **{len(TESTS)} test cases**, **{len(req_rows)} requirements**, **24 levels** (9 fully specified, 2 machine-readable JSON), **32 story beats + 3 endings**, **18 screens**, **{len(ANIMS)} animation sheets**, **{counts['sfx']} SFX variants**, **{counts['music']} music stems**, **{counts['store']} store assets**, **{eth_count} ethics-audit rows**, **{len(trace)} traceability links** and **{len(rsk_rows)} active risks**. No ad, IAP, subscription, notification, retention or live-ops system exists (`DEC-010`).\n")
L.append("**Design identity in one line:** the core verb is not moving boxes; it is **flipping the relationship** — switching Mags's polarity to reverse what pulls and what pushes, then watching bodies, anchors, chains and creatures answer.\n")
L.append("**Next hard step:** review/confirm assumptions, build the 3-room greybox and run the 5-player Gate 4 playtest (`test-notes.md` §6, `OQ-004`); Gate 4 and Gate 6 are `HOLD`, not passed.\n")

L.append("## 2. Game profile and classification\n")
L.append("| Axis / field | Decision | Label |")
L.append("|---|---|---|")
L.append("| Working title | Magnet Jam — The Invisible Kingdom | `FACT-USER` |")
L.append("| Primary genre / experience | Puzzle adventure; cozy tactile toy-box physics | `ASM` |")
L.append("| Secondary influences | Gentle side-view platforming, character-led story, systemic Magnet Souls | `ASM` |")
L.append("| Player fantasy | Be a tiny two-pole spark who can flip a room's relationships and repair a broken world | `FACT-USER` + `ASM` |")
L.append("| Player promise | Every puzzle is a readable relationship: switch polarity, watch pull become push, reconnect Ferrum with care | `ASM` |")
L.append("| Core action | Move/hop; switch Crimson `+`/Azure `−`; hold Magnet Grip on one eligible target; ride anchors; run one rule through chains and souls | `FACT-USER` + `DEC-004/005` |")
L.append("| Core rule | **Opposite polarities attract; matching polarities repel** for loose bodies, anchors, chains and soul Aura; Inert matter never reacts | `DEC-004`, `REQ-004` |")
L.append("| Session model / length | Level session; 15–25 min sessions (2–4 rooms), 3–8 min per room, 3–4 h full game | `ASM-007` |")
L.append("| Content structure | 4 chapters × 6 rooms = 24 levels; 24 Memory Echoes; 3 endings | `DEC-002`, `DEC-008/009` |")
L.append("| Dimension / camera | **2.5D**: 3D-rendered sprites on a 2D gameplay plane; layered sets; side-view, room-framed camera, 3 parallax layers + foreground | `DEC-003` |")
L.append("| Art style | Tactile, luminous, cozy-industrial, handcrafted, hopeful; 2.5D look system owned by `art-assets.md` §3 | `DEC-015` |")
L.append("| Interaction | Move, hop, polarity switch, held Grip, aim bias/cycle, Echo Sense, reset, pause, hint; keyboard+mouse and gamepad | `ASM-008` |")
L.append("| Narrative model | Character-led linear beats, skippable, environmental/repair storytelling, one final three-way choice | `DEC-009`, `DEC-014` |")
L.append("| Complexity | Layered: 6 core mechanics, 4 soul behaviours, 24 authored rooms | `ASM-006` |")
L.append("| Platform / input | Windows PC (Steam), Windows 10 22H2/11 64-bit, keyboard+mouse + gamepad | `ASM-002` |")
L.append("| Business model | Premium one-time purchase (target USD 19.99); no ads/IAP/subscriptions/live ops | `ASM-003`, `DEC-010` |")
L.append("| Production scale | Small team (4–8 roles), ~12 months, ~USD 420k | `ASM-005`, `ASM-022/023` |")
L.append("| Preset | **Standard** | `ASM-001`, `DEC-001` |")
L.append("| Audience | Family-friendly 9+, core 13–35; PEGI 3 / ESRB E target | `ASM-004` |")
L.append("| Needs served / not targeted | Competence, curiosity, relatedness (primary); autonomy, calm (secondary). Not targeted: competition, status, FOMO, grind, monetisation pressure | `profile.md` |")
L.append("")
L.append("**Experience Hypothesis (falsifiable):** \"For cozy puzzle-adventure players aged 13–35 (with younger players 9+ able to play alongside), Magnet Jam delivers the feeling of repairing a broken world by flipping magnetic relationships through Mags's polarity switch, held Magnet Grip, anchor rides, chain magnetism and passive Aura read by Magnet Souls, and succeeds if at least 4 of 5 target playtesters complete the three-room greybox prototype without help, at least 4 of 5 can explain 'opposite attracts, matching repels' unprompted, median enjoyment is at least 4/5, median fairness is at least 4/5, and at least 4 of 5 say yes to playing more after a 15-minute session.\" The outcome is measured in `TC-PT-001`; it is a hypothesis, not a claim.\n")
L.append("**The one thing that must be fun:** the **relationship flip**. **Largest design risk:** Grip targeting/aim ambiguity (`RSK-002`). **Largest technical risk:** deterministic solver/chain stability across devices (`RSK-003`). **Smallest prototype:** 3 greybox rooms (First Spark, condensed Hang-Time, condensed Two Who Repel) with placeholder art, 5 target testers, 15-minute moderated sessions (`test-notes.md` §6).\n")

L.append("## 3. Scope, module activation and reuse\n")
L.append("**Module activation:** 21 ACTIVE, 2 NOT APPLICABLE, 0 BLOCKED. Active: profile, mechanics, UI, player experience, prototype/validation, reuse, technical, art, QA, accessibility, level/content, narrative, progression/economy, simulation, AI/procedural, animation/audio, analytics/privacy, release/legal, ethics, game feel/reward, asset prompts. **N/A:** Monetization and live ops (premium, no ads/IAP/live ops); Retention (no daily/streak/events/notifications). Full report: `module-activation.md`.\n")
L.append("**Reuse audit (Gate 2):** no game-specific Unity code, art, audio or levels exist locally or in WaterWheelSite. All Magnet Jam runtime systems/assets are **NEW**; shared `unity-publishing-pipeline` is **CONFIGURE/COMPOSE** for Windows build/audit/compliance; `game-dev-unity-skills` and sibling docs are reference only; fonts are **REUSE** under OFL 1.1. Full 24-row audit: `reuse-register.csv`.\n")

L.append("## 4. Core mechanics and controls\n")
L.append("**Core loop:** read polarities/goal -> choose polarity -> hold Grip (pull opposite / push matching) or ride an anchor -> read tether, glyph, sound and motion -> body docks / chain shifts / soul trusts / gate wakes -> release and re-read -> repeat until all required goals are active and Mags safely enters the Resonance Gate.\n")
L.append("| Mechanic ID | Name | Rules summary | Introduced | Mastery arc |")
L.append("|---|---|---|---|---|")
L.append("| `MECH-001` | Move & Hop | Walk, variable hop (coyote 100 ms, buffer 120 ms); no combat | `LVL-01-01` | Move safely -> combine with tether/anchor release -> precise traversal |")
L.append("| `MECH-002` | Polarity Switch | Toggle Crimson `+` / Azure `−`; 150 ms lockout; flips all relationships; blocked in Null Field; switch mid-tether reverses force; switch while attached releases with 6.0 m/s hop | `LVL-01-01` | Pull -> reverse mid-tether -> plan switch order around souls/gates |")
L.append("| `MECH-003` | Magnet Grip | Hold one eligible target (6.0 m, 120° cone, LOS, deterministic tie-break); opposite pulls, matching pushes; 28 N·unit falloff; break grace 0.20 s; no auto-retarget | `LVL-01-01` | Pull crate -> push and reverse -> aim/cycle in busy rooms |")
L.append("| `MECH-004` | Magnet Ride | On anchors: opposite zips at 9.0 m/s and attaches; matching repels at 8.5 m/s once per press; attached traverse 3.0 m/s; switch-release 6.0 m/s; moving platforms carry Mags | `LVL-01-04` | Ride fixed anchor -> moving anchor/ceiling -> zip-repel chains across gaps |")
L.append("| `MECH-005` | Chain Magnetism | Grip any relay moves the linked chain (TrackChain scalar/cluster) with force/total mass, speed cap 3–4 m/s, clamps and socket latches; circuits gate eligibility | `LVL-01-06` | Slide 3-node chain -> dock bridge chain -> double-chain circuit dependency |")
L.append("| `MECH-006` | Magnet Souls & Aura | Souls read passive 3.0 m Aura, never Grip: Lark steady opposite attracts / switch within 3 m startles; Nim & Orla repel until seated; Sleeper wakes from 4 components; City Cores need two opposite pairs | `LVL-01-03` | Meet Lark -> seat Nim then Orla -> wake Sleeper/stabilize cores/finale |")
L.append("")
L.append("**Win condition:** all required goals active + gate awake + Mags safe at gate; win takes priority over same-tick fail. **Fail condition:** cross `killY` or touch active Frayed Arc -> rewind to last Resonance Lantern snapshot in ≤1.0 s; no lives, timers, damage or energy meter. **Optional mastery:** Resonance pips — 1 complete, 2 + Echo, 3 + Echo + counted actions ≤ par + 0 rewinds (par = canonical counted actions + 1; counted = switches + new Grip locks; hints do not affect pips). **Objects:** 19 gameplay objects `OBJ-001..019`; full table in `mechanics.md` §4. **Controls:** `CTRL-01..10`, remappable, keyboard+mouse and gamepad; Grip hold/toggle; aim assist; Echo Sense highlight. **Tutorial:** first 10 rooms, one idea per room, short prompts ≤40 chars, skippable/replayable, accessibility variants. **Hints:** free/unlimited, three tiers (Nudge / Next move / Show step) from validated `hintSolution`; quiet assist offer after 3 rewinds, never nagging, never purchasable.\n")

L.append("## 5. Simulation and AI summary\n")
L.append("**Simulation (owning file `simulation.md`):** custom **fixed-point 120 Hz kinematic solver** for all goal-critical motion (positions in 1/1024 m, integers only, deterministic ID order, no gameplay RNG). Modes: `TetherBody`, `RailBody`, `TrackChain`, `ClusterChain`; anchors are fixed/moving; Unity Physics2D is **cosmetic only** and cannot affect goals, souls, checkpoints or save. Force: `F(d) = 28 × (1 − d/6.0)` N, attraction toward Mags when opposite, away when matching, `a = F/mass`; speeds clamped; bodies collide with static geometry and each other via deterministic mass-weighted separation; settle <0.05 m/s for 0.25 s; dock tolerance 0.20 m (Sleeper 0.25 m). Checkpoint snapshots are compact and hashed; Echoes live outside snapshots. Required proof: 100 repeated runs on 2 PC classes with identical logical hash and ≤0.05 m presentation delta, plus 30/60/144 FPS frame-independence (`TC-SIM-006/007`). **Current status: HOLD — not yet run.**\n")
L.append("**AI (owning file `ai-procedural.md`):** deterministic authored FSMs, no generative AI or procedural content. **Lark (`AIB-001`):** Perch -> Curious (steady opposite polarity within 4 m) -> Startled (switch within 3.0 m, flies to farthest perch in 0.8 s, 2.0 s cooldown) -> Follow (after `LVL-02-03`). **Nim & Orla (`AIB-002`):** fixed Crimson/Azure tags; opposite Aura calls at 1.8 m/s, same gently moves away at 1.0 m/s; unseated pair repels below 3.5 m at 2.4 m/s; seats latch; both seated within 2.0 m -> Resonance. **Sleeper (`AIB-003`):** Dormant (0–3 components) -> Waking (2.0 s) -> Awake after all 4 components dock. **City Cores (`AIB-004`):** four nodes form two opposite pairs on matching seats -> Stable. Evaluation scenarios `AI-VS-01..10` and tests `TC-AI-001..006` are specified; build evidence HOLD.\n")

L.append("## 6. Level and content design\n")
L.append("**Launch structure:** 4 chapters × 6 rooms = 24 handcrafted levels; 9 full samples (within Standard's 5–10) cover every type: Tutorial, Easy, Medium, Hard, Expert, Relax, Story and Spectacle. **Tiers:** Tutorial 1, Easy 2, Medium 5, Hard 7, Expert 5, Relax 4. **Types:** Tutorial 1, Standard 12, Relax 4, Story 6, Spectacle 1. **Relief levels:** `LVL-01-05`, `LVL-02-05`, `LVL-03-03`, `LVL-04-04` (no fail, no Frayed Arcs, Cloud Cradle catches falls). **Collectibles:** 24 Echoes (`ECHO-01..24`, one per room); all 24 unlock the balanced third ending.\n")
L.append(demote(launch) + "\n")
L.append("**Full sample levels (§5 of `levels.md`):** `LVL-01-01` First Spark (Tutorial), `LVL-01-04` Hang-Time (Standard/Medium), `LVL-01-06` The Engine Wakes (Story/Medium), `LVL-02-04` Two Who Repel (Story/Hard), `LVL-02-05` Lantern Lift (Relax), `LVL-03-04` A Chain of Quiet Bridges (Standard/Hard), `LVL-03-06` The Archive's Bargain (Story/Expert), `LVL-04-02` The Sky We Stole (Spectacle/Hard), `LVL-04-06` The Last Polarity (Story/Expert). Machine-readable JSON: `data/levels/LVL-01-01.json`, `data/levels/LVL-04-06.json` (validated structurally and by logical solution proof: 1 counted action/par 2, and 8 counted actions/par 9, all required goals active).\n")
L.append("**Data format `magnet-level/1`:** schema, id, chapter/index, title/titleKey, tier/type, estimatedMinutes, parActions, startPolarity, bounds, killY, relax, geometry, polarityGates, zones, anchors, bodies, chains, souls, goals, echo, checkpoints, hintSolution, story slots, music, optionalEchoCount. Validation: unique IDs, bounds, enum values, reference resolution, acyclic circuits/goal dependencies, valid hint steps/counts, Echo/par reachability, relax constraints. **Pipeline:** ScriptableObject authoring -> JSON export -> package + Unity validators -> canonical solver replay -> blind play -> QA; rejection criteria and rate 1.2 polished levels/week (`ASM`) in `levels.md` §6. **Unity replay of all 24: HOLD** until a build exists.\n")

L.append("## 7. Narrative and world\n")
L.append("**Premise:** Ferrum is held together by **The Lattice**, a magnetic network linking metal, places, memories and identities. Mags wakes **The First Engine** in the Cinderworks, causing **The Unthreading**; districts drift apart. The **Latticewrights** split the network and built the Great Repulsion to keep **The Unison** (a buried magnetic consciousness that wakes if all force converges into one pole) asleep. Mags reconnects communities and Magnet Souls, learns why separation was chosen, and at the Last Polarity chooses One Pull, Many Repels or — with all 24 Echoes — A Lattice of Many Poles. **Tone:** warm, tactile, gently funny, no villain, no gore, no shame; Vey is an antagonist by position, not malice; The Unison is a natural pressure, not a monster.\n")
L.append(demote(cast) + "\n")
L.append("**Stories in numbers:** **32 skippable story beats** (`STB-001..032`, each exactly two quoted lines ≤72 English characters, mapped to levels in `narrative.md` §4), **3 endings** (`EPI-001..003`), **4 mystery boxes** planted/recalled/answered, **11 Journal cards** (`JRN-001..011`). World visibly changes at every milestone (lanterns, bridges, cogs, constellations, Sleeper lift, city alignment, ending overlays) — `narrative.md` §7.\n")
L.append(demote(endings) + "\n")
L.append(demote(mystery) + "\n")
L.append("**Ending fairness:** One Pull and Many Repels are always available; A Lattice of Many Poles requires all 24 free Echoes, shows exact `x/24` count and a Journal link when locked, has no purchase path, and Replay Final Choice reopens the choice from a saved pre-choice state (no redoing the room). No ending is labelled 'bad'; all are warm closures.\n")

L.append("## 8. Progression, economy and reward summary\n")
L.append("**Progression/economy (`economy.md`):** zero currencies, zero shop, zero upgrades, zero paid conveniences. Progression = chapter/level unlock by completion + 24 non-spendable Memory Echoes + optional Resonance pips + 3 ending cards + 11 Journal cards. All 24 levels, sources, unlock schedule (UL-01..UL-08), Day-1/7/30 journey, anti-exploit rules and free-completion proof are in `economy.md`; economy simulator `N/A — no currency/prices/drops/timers`. Requirements: `REQ-017`, `REQ-019`, `REQ-020`; tests `TC-PROG-001..004`.\n")
L.append("**Game feel and reward (`reward-map.md`):** six-step colour/pitch combo `C5–D5–E5–G5–A5–C6` (up to `C7`), every step paired with shape/icon/scale and haptic; feedback latency <100 ms; 150–300 ms quiet dips before payoffs/milestones; 24 reward rows `DM-001..024` covering every action, dock, chain, resonance, Echo, story, milestone, fail comfort, invalid target and ending. No reward tied to payment/chance; no intensity 4–6 stacked back-to-back; every row has a reduced-motion alternative.\n")
L.append(demote(reward_combo) + "\n")

L.append("## 9. UI and screens summary\n")
L.append("**18 screens/popups/overlays:** `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-PRE-01`, `SCR-GAME-01`, `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-RESULT-01`, `SCR-FAIL-01`, `SCR-CHOICE-01`, `SCR-END-01`, `SCR-JOURNAL-01`, `SCR-SETTINGS-01`, `SCR-HELP-01`, `SCR-CONSENT-01`, `SCR-CREDITS-01`, `SCR-ERROR-01`. Full per-screen tables (purpose, preconditions, layout, elements, states, actions, animations, sounds, back, edge cases, accessibility, analytics) are in `screens-and-ui.md` §2. **N/A:** Shop, Purchase/Restore, Ad offer, Daily Reward/Puzzle, Notification Settings, Rate prompt, Parent Gate, Language selector (`DEC-010`; consent is optional and never blocks play).\n")
L.append("**UI system:** 1920×1080 reference, 16:9/16:10/21:9 + 1280×720 minimum; 8 px spacing scale; 48×48 px minimum targets; two OFL fonts (Baloo 2 display, Atkinson Hyperlegible body); colour tokens with measured contrast (primary 17.67:1, secondary 11.13:1, ink on accents ≥6.19:1); 2.5D depth tokens E0–E3; components with idle/focus/press/release/disabled/toggle/tab states. **Reward combo** uses warm gold steps reserved for skilled play, never as resting background.\n")

L.append("## 10. Art, animation and audio summary\n")
L.append(f"**Art (`art-assets.md`):** 5 adjectives (tactile, luminous, cozy-industrial, handcrafted, hopeful); 6 reference images described in words; **2.5D look system**: fixed top-left 45° light, 4-layer sprites, bevel 10/8/6/12/14 px, soft shadows (+4/+8 blur 16 35% #050916), 5 px ink outline + 2 px inner contour, 3-stop gradients, 3 parallax layers (0.15/0.40/0.80) + foreground (1.20), UI elevation stack E0–E3. **Inventory:** {counts['bases']} base visual assets (Branding 4, UI 20 bases/77 outputs, Icons 35, Characters 8/29, Endings 3, Objects 19/55, Worlds 16, VFX 12/17) → {counts['visual']} visual outputs + {counts['fonts']} source-only fonts; complete contract in `data/asset-register.csv`, inventory in `art-assets.md` §5.3. Budgets: UI atlases ≤2048², world layers 2304×1080, texture memory ≤900 MB low-end, build ≤1.5 GB. Placeholder policy: `TEMP-ASSET-*` replaced before beta; zero in final prompts.\n")
L.append(f"**Animation & audio (`animation-audio.md`):** **{counts['anim']} animation sheets** (Mags 12, Souls 25, Objects 20, World layers 16, UI 35, Reward 14) — every one has trigger, duration, easing, loop, layers, interrupt, reduced-motion alternative, sound, haptic, priority and a prompt in `asset-engine.md`; **{len(SFX)} SFX bases → {counts['sfx']} variants**; **14 music cues → {counts['music']} adaptive stems** (menu, map, four chapters, relax, final choice, two ending cues, four stingers); **8 haptic patterns** (`HAP-001..008`). Mix: −16 LUFS integrated / peaks < −1 dBTP (`ASM-018`), max 24 voices, music ducking 6–8 dB, quiet dips, full sound-off caveats; every critical cue has visual/text substitute. Build measurements **HOLD**.\n")

L.append("## 11. Technical plan summary\n")
L.append("**Baseline:** Unity **6 LTS** (exact patch pinned at bootstrap, `OQ-002`), URP 2D Renderer, IL2CPP Windows x64, Input System, TextMeshPro/UGUI, Localization, Addressables, Test Framework, Newtonsoft JSON (MIT); no ad/IAP/notification SDK. **Layers:** Domain / Application / Infrastructure / Presentation / Content / EditorTools / Tests; Domain has no UnityEngine dependency. **Scenes:** persistent Boot + additive MainMenu, Map, Gameplay_Chapter, UIOverlay; Addressables groups Core, UIStories, CH01..CH04 with previous-chapter unload. **17 systems** (`SYS-01..17`) and **28 components** (`CMP-01..28`) with interfaces, offline/failure behaviour and test hooks. **Save:** `save_v1.json` + `.bak`, atomic temp+replace, SHA-256, migration chain, corrupt-main recovery, no PII, no mid-room state, clock has no effect. **Determinism:** fixed-point 120 Hz solver for goal outcomes, Unity Physics2D cosmetic-only, 100-run/2-PC proof required. **Performance budgets (`ASM`):** 60 FPS target / 30 FPS floor low-end, ≤1.8 GB memory, ≤1.5 GB build, load ≤2.5 s, restart ≤1.0 s, GC ≤0.2 KB/frame, 30-min soak. **CI:** package validator, EditMode/PlayMode tests, content/asset validation, IL2CPP build, P0 smoke, release symbol scan, rollback depot. **Debug/cheat menu:** F9 dev-only; listed cheats and release strip list; CI/manual proof required at build. **All build/test evidence HOLD.**\n")

L.append("## 12. Accessibility and localization summary\n")
L.append("**18 measurable requirements (`A11Y-01..18`)** covering contrast (normal ≥4.5:1, large/essential ≥3:1), colourblind shapes and palettes, +/− polarity glyphs on every charged object, sound-off full completion, reduced motion, 100/125/150% text, screen-reader labels/roles/announcer + optional TTS, keyboard/gamepad-only flows, ≥48×48 px targets, haptics toggle, high contrast, ≤3 flashes/s and no full-screen white flash, captions, accessible tutorial, pause/exit, assists, motion comfort and plain language. **Launch localization:** English (`en`) only, all strings keyed, pseudo-locale `en-XA` +40%, fonts OFL 1.1 with fallback, max lengths, future RTL plan (N/A at launch). Full table and test mapping in `accessibility-localization.md`; build measurements `HOLD`.\n")
L.append(demote(a11y_table) + "\n")

L.append("## 13. Analytics, privacy and ethics summary\n")
L.append("**Analytics (`analytics-privacy.md`):** **38 opt-in events `ANL-001..038`**, off by default, `Analytics`/`Technical`/`Necessary-local` categories, vendor-abstract `SYS-13`, queue cap 100, dedupe keys, no PII/free text, withdrawal stops capture and clears unsent queue, reject = accept, consent never blocks play. KPI table `KPI-01..20` with formulas and `ASM` targets, warning thresholds and decision rules (fix the design, never add pressure/ads). No ad/IAP funnels exist. Privacy policy/data inventory/licence/IP in `release-legal.md` §5; processor/regional review pending `OQ-010`.\n")
L.append(demote(ethics_summary) + "\n")

L.append("## 14. QA, playtest and release summary\n")
L.append(f"**QA (`test-notes.md`):** **{len(TESTS)} test cases** across 15 prefixes (MECH 15, UI 9, LVL 7, NAR 4, PROG 4, SIM 7, AI 6, AUD 6, A11Y 8, ANL 3, SAVE 5, PERF 4, ETH 3, PT 2, REL 3); every applicable area covered; N/A areas stated (ads/IAP/retention/WebGL/mobile). **Round 1 Gate 4:** 3-room greybox, 5 target testers, 15-min moderated sessions; thresholds ≥4/5 understand goal, ≥4/5 explain rule, median enjoyment ≥4, fairness ≥4, ≥4/5 want more, 0 crashes/P0. **Round 2:** 5–8 testers incl. ≥2 accessibility/low-skill, 45–60 min. Current Gate 4: **HOLD — awaiting prototype test results**. Current Gate 6: **HOLD — verification pending**.\n")
L.append("**Release/legal/production (`release-legal.md`):** policy register `POL-001..016` (live verification pending), MVP + cut list, RACI, budget USD 420k (`ASM`), store copy/screenshot plan/trailer storyboard, 2–4 week closed-beta/soft-launch gates, 90-day post-launch plan with rollback, privacy/data inventory, licence register, IP clearance plan (trademark search **HOLD**), age rating target PEGI 3 / ESRB E (pending), support/incident process. Full milestone table:\n")
L.append(demote(milestones) + "\n")

L.append("## 15. Asset prompt pack summary\n")
L.append(f"**`asset-engine.md`:** **{counts['total_generated']} generated outputs** — {counts['visual']} visual variants, {counts['anim']} animation sheets, {counts['sfx']} SFX variants, {counts['music']} music stems, {counts['store']} store assets — plus **{counts['fonts']} source-only fonts**. Every row has a standalone prompt with full style anchor, palette hexes, composition, exact dimensions/frame layout, negative prompt and acceptance check; every audio prompt states duration, BPM/key, loop points, variants, mix/loudness target and avoids. Batches 1–7; coverage audit **PASS — zero missing prompts**, prompt check failures 0, duplicate outputs 0; no `TEMP-ASSET` in prompts. Coverage result: PASS — zero missing prompts. `STORE-06..11` are composition guides replaced by real build captures; `STORE-12/13` carry the approved tagline.\n")

L.append("## 16. Register snapshots\n")
L.append("| Register | Count | File | Snapshot below |")
L.append("|---|---:|---|---|")
L.append(f"| Requirements | {len(req_rows)} (`REQ-001..036`) | `registers/requirements.md` | Priorities and statements |")
L.append(f"| Assumptions | {len(asm_rows)} (`ASM-001..024`) | `registers/assumptions.md` | All 24 values/status Open |")
L.append(f"| Decisions | {len(dec_rows)} (`DEC-001..018`) | `registers/decision-log.md` | All 18 decisions |")
L.append(f"| Open questions | {len(oq_rows)} (`OQ-001..012`) | `registers/open-questions.md` | All 12 questions |")
L.append(f"| Risks | {len(rsk_rows)} active (`RSK-001..018`) | `registers/risk-register.md` | All 18 active risks |")
L.append(f"| Policy | {len(pol_rows)} (`POL-001..016`) | `registers/policy-register.md` | Platform/rule/conservative value |")
L.append(f"| Ethics | {len(table_rows(ETH, 'ETH-'))} (`ETH-001..111`) | `ethics-audit.md` | 111 PASS at design, 0 open FIX |")
L.append(f"| Traceability | {len(trace)} links, {trace_reqs}/36 REQs | `registers/traceability.csv` | Entity families: " + ", ".join(f"{k} {v}" for k, v in sorted(trace_types.items())) + " |")
L.append(f"| ID registry | 870 IDs, 31 types | `registers/id-registry.md` | Full list in file |")
L.append("")
L.append("### 16.1 Requirements snapshot\n")
L.append("| REQ | Priority | Statement |")
L.append("|---|---|---|")
for r in req_rows:
    if len(r) >= 4:
        L.append(f"| `{r[0]}` | {clean_md(r[3])} | {clean_md(r[1])} |")
L.append("")
L.append("### 16.2 Decisions snapshot\n")
L.append("| DEC | Decision |")
L.append("|---|---|")
for r in dec_rows:
    if len(r) >= 3:
        L.append(f"| `{r[0]}` | {clean_md(r[2])} |")
L.append("")
L.append("### 16.3 Assumptions snapshot\n")
L.append("| ASM | Assumption / value | Status |")
L.append("|---|---|---|")
for r in asm_rows:
    if len(r) >= 7:
        L.append(f"| `{r[0]}` | {clean_md(r[1])} | {clean_md(r[6])} |")
L.append("")
L.append("### 16.4 Open questions snapshot\n")
L.append("| OQ | Question | Needed by | Status |")
L.append("|---|---|---|---|")
for r in oq_rows:
    if len(r) >= 7:
        L.append(f"| `{r[0]}` | {clean_md(r[1])} | {clean_md(r[5])} | {clean_md(r[6])} |")
L.append("")
L.append("### 16.5 Risk snapshot\n")
L.append("| RSK | Risk | Likelihood | Impact | Owner | Status |")
L.append("|---|---|---|---|---|---|")
for r in rsk_rows:
    if len(r) >= 9:
        L.append(f"| `{r[0]}` | {clean_md(r[1])} | {r[3]} | {r[4]} | {clean_md(r[7])} | {clean_md(r[8])} |")
L.append("")
L.append("### 16.6 Policy snapshot\n")
L.append("| POL | Platform | Rule | Conservative value used | Next review |")
L.append("|---|---|---|---|---|")
for r in pol_rows:
    if len(r) >= 8:
        L.append(f"| `{r[0]}` | {clean_md(r[1])} | {clean_md(r[2])} | {clean_md(r[5])} | {clean_md(r[7])} |")
L.append("")

L.append("## 17. Traceability summary\n")
L.append(f"`registers/traceability.csv` contains **{len(trace)} links**; **all {trace_reqs}/36 requirements** are covered; every `test_id` resolves in `test-notes.md`; every referenced requirement/system/component/asset/test field is non-empty. Entity families: " + ", ".join(f"`{k}` {v}" for k, v in sorted(trace_types.items())) + ". Requirement links cover design, system, component, data/asset and test; entity-family rows cover every screen (18), level (24), Echo (24), story beat (32), ending (3), animation (122), SFX base (68), music cue (14), haptic (8), analytics event (38), accessibility requirement (18), reward moment (24), mechanic, object, character, unlock, AI behaviour, resource and policy. Depth exceeds Standard core-requirement traceability. Validation: `tools/validate_package.py` resolves all links at design stage.\n")

L.append("## 18. Deliverable manifest summary\n")
L.append(f"**{sum(man_counts.values())} manifest rows**: " + ", ".join(f"{k} {v}" for k, v in sorted(man_counts.items())) + ". `monetization.md` and `retention.md` are `N/A — reason`; no empty placeholder files were created. Full table in `deliverable-manifest.md`. **Asset pack:** {counts['total_generated']} generated prompts + {counts['fonts']} fonts, missing 0. **Package validation:** `tools/validate_package.py` result recorded in `PROGRESS.md` after final run.\n")

L.append("## 19. Final self-check\n")
L.append("| Check | Status | Evidence / note |")
L.append("|---|---|---|")
L.append("| Output root and repo layout | PASS | `.docs/gameplan/` in `magnet-jam/` repo; existing Laser Escape package untouched; WaterWheelSite repo `WaterWheelSite/magnet-jam` (private) |")
L.append("| Gate 1 — Understand | PASS (design) | `profile.md`, `module-activation.md`, all 7 registers, manifest, master; hypothesis falsifiable |")
L.append("| Gate 2 — Reuse audit | PASS | `reuse-register.csv` 24 rows; workspace + WaterWheelSite inspected; no reuse claimed without evidence |")
L.append("| Gate 3 — Design | PASS (design) | All 21 active modules delivered; 2 N/A with reasons; 18 screens, 24 levels, 9 full samples, 32 story beats, 3 endings, 111 ethics rows PASS, 86 tests, 629 trace links |")
L.append("| Gate 4 — Prototype result | **HOLD — awaiting prototype test results** | No greybox build/playtest executed; protocol/thresholds in `test-notes.md` §6; `OQ-004` |")
L.append("| Gate 5 — Production plan & traceability | PASS (design) | `release-legal.md` §2 (MVP, cut list, RACI, milestones, budget), 629 links, 36/36 REQs; validator |")
L.append("| Gate 6 — Release readiness | **HOLD — verification pending** | Build, tests, determinism, performance/soak, accessibility, save fault injection, ethics re-audit, legal/trademark/rating/store captures pending (`OQ-012`) |")
L.append(f"| Every deliverable Written or N/A — reason | PASS | `deliverable-manifest.md` ({sum(man_counts.values())} DEL rows: {man_counts.get('Written', 0)} Written, {man_counts.get('N/A — reason', 0)} N/A modules; build evidence HOLD separated) |")
L.append("| Every active module has owning file + acceptance checklist | PASS | `mechanics.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `economy.md`, `simulation.md`, `ai-procedural.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `analytics-privacy.md`, `test-notes.md`, `release-legal.md`, `reward-map.md`, `ethics-audit.md` |")
L.append(f"| Asset prompt coverage | PASS — zero missing prompts | {counts['total_generated']} generated outputs + {counts['fonts']} source-only fonts; prompt check failures 0; duplicates 0; no TEMP-ASSET in prompts |")
L.append("| Traceability Standard level met | PASS (design) | 629 links; 36/36 requirements; all test IDs resolve; entity families resolved |")
L.append("| Registers current | PASS | Requirements 36, ASM 24 Open, DEC 18, OQ 12 (OQ-005 Deferred), RSK 18, POL 16 (live verification pending), ETH 111, ID registry 870 |")
L.append("| Honest claims / no fabrication | PASS | No build/test/MEASURED result claimed; Gate 4/6 HOLD; policy rows say verify current; licence/license checks pending where not verified |")
L.append("| One-go checkpoints | PASS | Checkpoints 1–3 completed internally without continue prompts, as user authorized |")
L.append("")
L.append("### 19.1 Open HOLD items and exact next actions\n")
L.append("| # | Action | Owner | Needed by | Related items |")
L.append("|---|---|---|---|---|")
L.append("| 1 | Review package; confirm/revise `ASM-001..ASM-024` (preset, Windows PC, premium price, scope, audience, team/budget, tuning constants, analytics opt-in, art pipeline, language). | Product owner / user | Design review / M0 | `ASM-*`, `OQ-006`, `OQ-008` |")
L.append("| 2 | Resolve title/trademark/IP search and legal/privacy/licence review; confirm age-rating path, AI disclosure, price/demo and English-only scope. | Producer + legal reviewer | M0–M5 | `OQ-001/003/007/008/009/010/011`, `POL-*` |")
L.append("| 3 | Bootstrap Unity 6 LTS project; pin exact patch/packages; configure Windows profile in `unity-publishing-pipeline`; add `BUILD.md` and ThirdPartyNotices. | Tech lead | M1 start | `OQ-002`, `DEC-017`, `REQ-027/029` |")
L.append("| 4 | Build the 3-room greybox prototype (`test-notes.md` §6) and run Round 1 with 5 target testers; record Gate 4 outcome; fix/retest if needed. | Game designer + QA | Before content scale | `OQ-004`, `TC-PT-001`, `RSK-001/002/004` |")
L.append("| 5 | Implement production Unity systems per `technical-plan.md`/`simulation.md`/`ai-procedural.md`; run EditMode/PlayMode tests, 100-run determinism on 2 PC classes, save fault injection. | Gameplay/tools devs | M2–M4 | `TC-SIM-006/007`, `TC-SAVE-001..005`, `REQ-012/027` |")
L.append("| 6 | Produce/commission assets in `asset-engine.md` batch order; replace all `TEMP-ASSET-*`; review 2.5D consistency, accessibility and licences/AI disclosure. | Art director + audio designer | M3 content freeze | `asset-engine.md`, `TC-AUD-001..006`, `OQ-009` |")
L.append("| 7 | Run Round 2 with 5–8 testers incl. ≥2 accessibility testers; execute full test suite, 5-resolution/150% text/pseudo-locale, muted and reduced-motion passes, 30-min soak. | QA lead | M4 exit | `TC-PT-002`, `TC-A11Y-001..008`, `TC-PERF-001..004` |")
L.append("| 8 | Complete store captures/copy/trailer/rating/privacy policy/licences/IP check; re-run Ethics Audit; legal/privacy sign-off; release candidate + CI artifact + review. | Producer + legal + QA | M5–M6 | `OQ-011/012`, `TC-REL-001..003`, `POL-*` |")
L.append("")
L.append("**Final handoff statement:** The design and implementation plan is complete at Standard depth. Nothing in this package claims a Unity build, test run, playtest result, store approval or legal sign-off exists; Gate 4 is `HOLD — awaiting prototype test results` and Gate 6 is `HOLD — verification pending`. Start with the greybox prototype (action 4) after confirming assumptions and bootstrapping the Unity project.\n")

OUT = DOCS / "GAME-DESIGN.md"
OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({OUT.stat().st_size} bytes, {len(L)} lines) | generated outputs {counts['total_generated']} | tests {len(TESTS)} | trace {len(trace)} | manifest {dict(man_counts)}")

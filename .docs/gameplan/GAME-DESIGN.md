# Magnet Jam — The Invisible Kingdom — Master Game Design and Implementation Plan

> *An invisible force connects everything in the world. Sometimes the things you push away are exactly what you need to bring back.*

## Document control

| Field | Value |
|---|---|
| Game / slug | **Magnet Jam — The Invisible Kingdom** / `magnet-jam` |
| Output root | `.docs/gameplan/` (absolute: `C:\Work\Game-dev\magnet-jam\.docs\gameplan\`) |
| Repository | `WaterWheelSite/magnet-jam` (private; created and pushed from this package) |
| Preset | **Standard** (`ASM-001`, `DEC-001`) — 9 full level samples (within 5–10), full ethics audit, core traceability, mandatory asset prompts |
| Mode | **One-go** — Checkpoints 1–3 completed in one run without waiting for `continue` (user explicitly requested no approvals and the complete design + implementation plan in one go) |
| Package date | 2026-12-24 |
| Status | **Design package complete (design-level gates pass); prototype and release gates `HOLD`** — no Unity project, build, playtest or legal sign-off exists yet |
| Start here | This file; `PROGRESS.md` for next actions; `deliverable-manifest.md` for every deliverable; `asset-engine.md` for prompts |
| Source of truth | Owning files under `.docs/gameplan/`; this master is rebuilt from them by `tools/build_master.py` |

## 1. Executive summary

**Magnet Jam — The Invisible Kingdom** is a family-friendly **2.5D story-driven magnetic puzzle adventure** for Windows PC (Steam, premium one-time purchase, keyboard+mouse and gamepad, English-only launch). The player is **Mags**, a tiny two-pole magnetic creature who wakes in the abandoned Cinderworks foundry and accidentally starts **The Unthreading** by waking **The First Engine**. Across **4 chapters × 6 handcrafted rooms = 24 levels**, Mags uses one simple rule — **opposite polarities attract, matching polarities repel** — to pull and push loose bodies, ride magnetic anchors, move linked chains and care for **Magnet Souls**, while learning that the world's magnetic Lattice was deliberately separated to keep **The Unison** asleep. At the Last Polarity, the player chooses **One Pull** (reconnect everything), **Many Repels** (preserve separation) or — with all 24 optional Memory Echoes — **A Lattice of Many Poles** (a balanced third way).

**What is in this package:** Standard-preset design and implementation plan with **484 generated asset prompts + 2 source-only fonts**, **86 test cases**, **36 requirements**, **24 levels** (9 fully specified, 2 machine-readable JSON), **32 story beats + 3 endings**, **18 screens**, **122 animation sheets**, **85 SFX variants**, **28 music stems**, **13 store assets**, **111 ethics-audit rows**, **629 traceability links** and **18 active risks**. No ad, IAP, subscription, notification, retention or live-ops system exists (`DEC-010`).

**Design identity in one line:** the core verb is not moving boxes; it is **flipping the relationship** — switching Mags's polarity to reverse what pulls and what pushes, then watching bodies, anchors, chains and creatures answer.

**Next hard step:** review/confirm assumptions, build the 3-room greybox and run the 5-player Gate 4 playtest (`test-notes.md` §6, `OQ-004`); Gate 4 and Gate 6 are `HOLD`, not passed.

## 2. Game profile and classification

| Axis / field | Decision | Label |
|---|---|---|
| Working title | Magnet Jam — The Invisible Kingdom | `FACT-USER` |
| Primary genre / experience | Puzzle adventure; cozy tactile toy-box physics | `ASM` |
| Secondary influences | Gentle side-view platforming, character-led story, systemic Magnet Souls | `ASM` |
| Player fantasy | Be a tiny two-pole spark who can flip a room's relationships and repair a broken world | `FACT-USER` + `ASM` |
| Player promise | Every puzzle is a readable relationship: switch polarity, watch pull become push, reconnect Ferrum with care | `ASM` |
| Core action | Move/hop; switch Crimson `+`/Azure `−`; hold Magnet Grip on one eligible target; ride anchors; run one rule through chains and souls | `FACT-USER` + `DEC-004/005` |
| Core rule | **Opposite polarities attract; matching polarities repel** for loose bodies, anchors, chains and soul Aura; Inert matter never reacts | `DEC-004`, `REQ-004` |
| Session model / length | Level session; 15–25 min sessions (2–4 rooms), 3–8 min per room, 3–4 h full game | `ASM-007` |
| Content structure | 4 chapters × 6 rooms = 24 levels; 24 Memory Echoes; 3 endings | `DEC-002`, `DEC-008/009` |
| Dimension / camera | **2.5D**: 3D-rendered sprites on a 2D gameplay plane; layered sets; side-view, room-framed camera, 3 parallax layers + foreground | `DEC-003` |
| Art style | Tactile, luminous, cozy-industrial, handcrafted, hopeful; 2.5D look system owned by `art-assets.md` §3 | `DEC-015` |
| Interaction | Move, hop, polarity switch, held Grip, aim bias/cycle, Echo Sense, reset, pause, hint; keyboard+mouse and gamepad | `ASM-008` |
| Narrative model | Character-led linear beats, skippable, environmental/repair storytelling, one final three-way choice | `DEC-009`, `DEC-014` |
| Complexity | Layered: 6 core mechanics, 4 soul behaviours, 24 authored rooms | `ASM-006` |
| Platform / input | Windows PC (Steam), Windows 10 22H2/11 64-bit, keyboard+mouse + gamepad | `ASM-002` |
| Business model | Premium one-time purchase (target USD 19.99); no ads/IAP/subscriptions/live ops | `ASM-003`, `DEC-010` |
| Production scale | Small team (4–8 roles), ~12 months, ~USD 420k | `ASM-005`, `ASM-022/023` |
| Preset | **Standard** | `ASM-001`, `DEC-001` |
| Audience | Family-friendly 9+, core 13–35; PEGI 3 / ESRB E target | `ASM-004` |
| Needs served / not targeted | Competence, curiosity, relatedness (primary); autonomy, calm (secondary). Not targeted: competition, status, FOMO, grind, monetisation pressure | `profile.md` |

**Experience Hypothesis (falsifiable):** "For cozy puzzle-adventure players aged 13–35 (with younger players 9+ able to play alongside), Magnet Jam delivers the feeling of repairing a broken world by flipping magnetic relationships through Mags's polarity switch, held Magnet Grip, anchor rides, chain magnetism and passive Aura read by Magnet Souls, and succeeds if at least 4 of 5 target playtesters complete the three-room greybox prototype without help, at least 4 of 5 can explain 'opposite attracts, matching repels' unprompted, median enjoyment is at least 4/5, median fairness is at least 4/5, and at least 4 of 5 say yes to playing more after a 15-minute session." The outcome is measured in `TC-PT-001`; it is a hypothesis, not a claim.

**The one thing that must be fun:** the **relationship flip**. **Largest design risk:** Grip targeting/aim ambiguity (`RSK-002`). **Largest technical risk:** deterministic solver/chain stability across devices (`RSK-003`). **Smallest prototype:** 3 greybox rooms (First Spark, condensed Hang-Time, condensed Two Who Repel) with placeholder art, 5 target testers, 15-minute moderated sessions (`test-notes.md` §6).

## 3. Scope, module activation and reuse

**Module activation:** 21 ACTIVE, 2 NOT APPLICABLE, 0 BLOCKED. Active: profile, mechanics, UI, player experience, prototype/validation, reuse, technical, art, QA, accessibility, level/content, narrative, progression/economy, simulation, AI/procedural, animation/audio, analytics/privacy, release/legal, ethics, game feel/reward, asset prompts. **N/A:** Monetization and live ops (premium, no ads/IAP/live ops); Retention (no daily/streak/events/notifications). Full report: `module-activation.md`.

**Reuse audit (Gate 2):** no game-specific Unity code, art, audio or levels exist locally or in WaterWheelSite. All Magnet Jam runtime systems/assets are **NEW**; shared `unity-publishing-pipeline` is **CONFIGURE/COMPOSE** for Windows build/audit/compliance; `game-dev-unity-skills` and sibling docs are reference only; fonts are **REUSE** under OFL 1.1. Full 24-row audit: `reuse-register.csv`.

## 4. Core mechanics and controls

**Core loop:** read polarities/goal -> choose polarity -> hold Grip (pull opposite / push matching) or ride an anchor -> read tether, glyph, sound and motion -> body docks / chain shifts / soul trusts / gate wakes -> release and re-read -> repeat until all required goals are active and Mags safely enters the Resonance Gate.

| Mechanic ID | Name | Rules summary | Introduced | Mastery arc |
|---|---|---|---|---|
| `MECH-001` | Move & Hop | Walk, variable hop (coyote 100 ms, buffer 120 ms); no combat | `LVL-01-01` | Move safely -> combine with tether/anchor release -> precise traversal |
| `MECH-002` | Polarity Switch | Toggle Crimson `+` / Azure `−`; 150 ms lockout; flips all relationships; blocked in Null Field; switch mid-tether reverses force; switch while attached releases with 6.0 m/s hop | `LVL-01-01` | Pull -> reverse mid-tether -> plan switch order around souls/gates |
| `MECH-003` | Magnet Grip | Hold one eligible target (6.0 m, 120° cone, LOS, deterministic tie-break); opposite pulls, matching pushes; 28 N·unit falloff; break grace 0.20 s; no auto-retarget | `LVL-01-01` | Pull crate -> push and reverse -> aim/cycle in busy rooms |
| `MECH-004` | Magnet Ride | On anchors: opposite zips at 9.0 m/s and attaches; matching repels at 8.5 m/s once per press; attached traverse 3.0 m/s; switch-release 6.0 m/s; moving platforms carry Mags | `LVL-01-04` | Ride fixed anchor -> moving anchor/ceiling -> zip-repel chains across gaps |
| `MECH-005` | Chain Magnetism | Grip any relay moves the linked chain (TrackChain scalar/cluster) with force/total mass, speed cap 3–4 m/s, clamps and socket latches; circuits gate eligibility | `LVL-01-06` | Slide 3-node chain -> dock bridge chain -> double-chain circuit dependency |
| `MECH-006` | Magnet Souls & Aura | Souls read passive 3.0 m Aura, never Grip: Lark steady opposite attracts / switch within 3 m startles; Nim & Orla repel until seated; Sleeper wakes from 4 components; City Cores need two opposite pairs | `LVL-01-03` | Meet Lark -> seat Nim then Orla -> wake Sleeper/stabilize cores/finale |

**Win condition:** all required goals active + gate awake + Mags safe at gate; win takes priority over same-tick fail. **Fail condition:** cross `killY` or touch active Frayed Arc -> rewind to last Resonance Lantern snapshot in ≤1.0 s; no lives, timers, damage or energy meter. **Optional mastery:** Resonance pips — 1 complete, 2 + Echo, 3 + Echo + counted actions ≤ par + 0 rewinds (par = canonical counted actions + 1; counted = switches + new Grip locks; hints do not affect pips). **Objects:** 19 gameplay objects `OBJ-001..019`; full table in `mechanics.md` §4. **Controls:** `CTRL-01..10`, remappable, keyboard+mouse and gamepad; Grip hold/toggle; aim assist; Echo Sense highlight. **Tutorial:** first 10 rooms, one idea per room, short prompts ≤40 chars, skippable/replayable, accessibility variants. **Hints:** free/unlimited, three tiers (Nudge / Next move / Show step) from validated `hintSolution`; quiet assist offer after 3 rewinds, never nagging, never purchasable.

## 5. Simulation and AI summary

**Simulation (owning file `simulation.md`):** custom **fixed-point 120 Hz kinematic solver** for all goal-critical motion (positions in 1/1024 m, integers only, deterministic ID order, no gameplay RNG). Modes: `TetherBody`, `RailBody`, `TrackChain`, `ClusterChain`; anchors are fixed/moving; Unity Physics2D is **cosmetic only** and cannot affect goals, souls, checkpoints or save. Force: `F(d) = 28 × (1 − d/6.0)` N, attraction toward Mags when opposite, away when matching, `a = F/mass`; speeds clamped; bodies collide with static geometry and each other via deterministic mass-weighted separation; settle <0.05 m/s for 0.25 s; dock tolerance 0.20 m (Sleeper 0.25 m). Checkpoint snapshots are compact and hashed; Echoes live outside snapshots. Required proof: 100 repeated runs on 2 PC classes with identical logical hash and ≤0.05 m presentation delta, plus 30/60/144 FPS frame-independence (`TC-SIM-006/007`). **Current status: HOLD — not yet run.**

**AI (owning file `ai-procedural.md`):** deterministic authored FSMs, no generative AI or procedural content. **Lark (`AIB-001`):** Perch -> Curious (steady opposite polarity within 4 m) -> Startled (switch within 3.0 m, flies to farthest perch in 0.8 s, 2.0 s cooldown) -> Follow (after `LVL-02-03`). **Nim & Orla (`AIB-002`):** fixed Crimson/Azure tags; opposite Aura calls at 1.8 m/s, same gently moves away at 1.0 m/s; unseated pair repels below 3.5 m at 2.4 m/s; seats latch; both seated within 2.0 m -> Resonance. **Sleeper (`AIB-003`):** Dormant (0–3 components) -> Waking (2.0 s) -> Awake after all 4 components dock. **City Cores (`AIB-004`):** four nodes form two opposite pairs on matching seats -> Stable. Evaluation scenarios `AI-VS-01..10` and tests `TC-AI-001..006` are specified; build evidence HOLD.

## 6. Level and content design

**Launch structure:** 4 chapters × 6 rooms = 24 handcrafted levels; 9 full samples (within Standard's 5–10) cover every type: Tutorial, Easy, Medium, Hard, Expert, Relax, Story and Spectacle. **Tiers:** Tutorial 1, Easy 2, Medium 5, Hard 7, Expert 5, Relax 4. **Types:** Tutorial 1, Standard 12, Relax 4, Story 6, Spectacle 1. **Relief levels:** `LVL-01-05`, `LVL-02-05`, `LVL-03-03`, `LVL-04-04` (no fail, no Frayed Arcs, Cloud Cradle catches falls). **Collectibles:** 24 Echoes (`ECHO-01..24`, one per room); all 24 unlock the balanced third ending.

`Canonical` = counted actions in the validated solution (par = canonical + 1). `Echo` shows the Echo ID and its hiding idea. `Story` lists beats placed at start/mid/after (full text in `narrative.md`).

| Level | Ch | Title | Tier | Type | New element | Required goal & canonical solution summary | Par | Echo | Est. min | Story | Music |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | CH-01 | First Spark | Tutorial | Tutorial | Move, hop, switch, Grip attraction | Dock one Crimson crate in `SOCK-01`, then enter `GATE-01`. Start Azure; walk right of crate, hold Grip (1) -> dock; walk to gate. | 2 | `ECHO-01` — jump onto low foundry ledge | 3 | STB-001 / — / STB-002 | MUS-003 |
| `LVL-01-02` | CH-01 | Opposites, Gently | Easy | Standard | Repulsion + switch mid-tether | Push an Azure crate into `SOCK-01` with matching Azure; dock bridge latch. Start Crimson: switch (1), push (2); optional reverse-pull to clear a blocker. | 3 | `ECHO-02` — behind the grate opened by the dock | 4 | — | MUS-003 |
| `LVL-01-03` | CH-01 | The Shy Bolt-Bird | Easy | Standard | Lark / Aura steadiness | Keep Azure steady near Lark; lead it to the `PerchSwitch`; do not switch within 3 m. Start Crimson: switch once before approaching (1); Grip a counterweight (2) to raise the second perch; guide Lark onto the goal perch. | 3 | `ECHO-03` — upper perch side ledge; collect without switching near Lark | 4 | STB-003 / — / — | MUS-003 |
| `LVL-01-04` | CH-01 | Hang-Time | Medium | Standard | Magnet Ride / attach / repel release | Ride three anchors across vertical shaft; dock Azure counterweight; reach gate. Canonical: Grip ANC-01 (1), switch Crimson (2), Grip ANC-02 (3), switch Azure (4), Grip ANC-03 (5), Grip BODY-01 (6) -> dock; drop to gate. | 7 | `ECHO-04` — ledge above ANC-03 | 5 | STB-004 / — / — | MUS-003 |
| `LVL-01-05` | CH-01 | Cogline Stroll | Relax | Relax | Consolidation; no fail | Restore cog bridge (chain) and two latches, exit gate. No hazards; Cloud Cradle catches falls. | 8 | `ECHO-05` — side alcove after the first cog bridge | 4 | STB-005 / — / — | MUS-007 |
| `LVL-01-06` | CH-01 | The Engine Wakes | Medium | Story | Chain Magnetism | Grip a relay to slide chain to socket, dock two bodies, wake engine lever, pass final gate. Engine overdraws and starts The Unthreading. | 8 | `ECHO-06` — under the rising engine catwalk | 6 | STB-006 / STB-007 / STB-008 | MUS-003 |
| `LVL-02-01` | CH-02 | First Drift | Medium | Standard | Loose bridge composition | Use two crates and a chain segment to reconnect a floating market bridge; latch both sockets and enter gate. | 6 | `ECHO-07` — floating lantern roof | 5 | STB-009 / — / — | MUS-004 |
| `LVL-02-02` | CH-02 | Market of Small Attractions | Medium | Standard | Opposite pairing on pedestals | Place a Crimson and an Azure crate on neighbouring pedestals (2.0 m apart), each matching its seat; restore two lantern pairs. | 7 | `ECHO-08` — between hanging awnings | 5 | STB-010 / — / — | MUS-004 |
| `LVL-02-03` | CH-02 | The Bird Who Leaves | Medium | Standard | Lark advanced: follow + crates | Keep Azure steady while pushing/pulling Crimson bodies along the market lane; lead Lark to the top perch. Switching near Lark startles it and resets the route. | 6 | `ECHO-09` — top-perch beam | 5 | STB-011 / — / — | MUS-004 |
| `LVL-02-04` | CH-02 | Two Who Repel | Hard | Story | Nim & Orla / Harmony Seats | Dock paths for Nim and Orla, then alternate polarity to seat Nim (Azure) and Orla (Crimson); push the bridge chain and enter gate. Canonical: Grip BODY-A (1) Azure pull; switch Crimson (2); Grip BODY-B (3) push; Grip CHN-01 (4) push/stretch bridge. | 5 | `ECHO-10` — under the reunion arch | 7 | STB-012 / STB-013 / STB-014 | MUS-004 |
| `LVL-02-05` | CH-02 | Lantern Lift | Relax | Relax | Moving platforms / vertical calm | Ride moving magnetic platforms and anchors up the lantern tower; light three plate latches; no fail, Cloud Cradle. | 8 | `ECHO-11` — side balcony two platforms up | 4 | STB-015 / — / — | MUS-007 |
| `LVL-02-06` | CH-02 | City of Cores | Hard | Story | City Cores / alternating core pairs | Move four core nodes (2 Crimson, 2 Azure) into two opposite-polarity core pairs on floating seats; stabilize Driftmarket; Vey arrives. | 10 | `ECHO-12` — upper bell tower after first pair | 7 | STB-016 / STB-017 / STB-018 | MUS-004 |
| `LVL-03-01` | CH-03 | The Long Repulsion | Hard | Standard | Long-gap repel leaps | Cross three wide gaps with matching-polarity repel leaps and opposite zip anchors; dock a counterweight at the far side; reach gate. | 8 | `ECHO-13` — outside the second anchor rail | 6 | STB-019 / — / — | MUS-005 |
| `LVL-03-02` | CH-03 | Bridges That Remember | Hard | Standard | Bridge TrackChain + mid-tether switch | Slide a 5-node bridge chain to dock both ends; switch mid-tether to move it back/forth around a blocker; cross and exit. | 8 | `ECHO-14` — under the folded bridge | 6 | — / — / STB-021 | MUS-005 |
| `LVL-03-03` | CH-03 | Quiet Archive | Relax | Relax | Lore/memory shelves; no fail | Arrange four gentle shelf chains to reveal archive memory plates; read optional Echo lore; exit lift. | 9 | `ECHO-15` — third shelf alcove | 4 | STB-020 / — / — | MUS-007 |
| `LVL-03-04` | CH-03 | A Chain of Quiet Bridges | Hard | Standard | Circuit-dependent double chain | Slide chain A to its socket to charge chain B; ride an anchor to chain B's relay; slide the heavy bridge chain to latch; dock two bodies; cross gate. Canonical 8 actions. | 9 | `ECHO-16` — ledge above bridge B | 7 | — | MUS-005 |
| `LVL-03-05` | CH-03 | The Sleeping Machine | Hard | Story | Sleeper: four components to sockets | Bring `CMP-A..D` to the Sleeper's four matching sockets using pull/push and one chain; machine wakes and unfolds the path. | 11 | `ECHO-17` — inside the Sleeper's left shoulder | 7 | STB-022 / STB-023 / — | MUS-005 |
| `LVL-03-06` | CH-03 | The Archive's Bargain | Expert | Story | Null Field + Tuning Dais + two-phase finale | Cross Null Field via Tuning Dais, ride broken shelves, dock two counterweights, align archive lift. Vey reveals the Latticewrights' choice. Canonical 12 actions. | 13 | `ECHO-18` — behind the archive telescope | 8 | STB-024 / STB-025 / STB-026 | MUS-005 |
| `LVL-04-01` | CH-04 | Undercore Gates | Expert | Standard | Polarity Lock Gates | Navigate alternating `+`/`−` gates, dock two counterweights, slide one chain, exit lift. Gates pass only matching Mags polarity. | 11 | `ECHO-19` — side shaft behind second gate | 6 | — | MUS-006 |
| `LVL-04-02` | CH-04 | The Sky We Stole | Hard | Spectacle | Colossal flashback set-piece | Memory trial: slide the mountain chain, hold three latch clamps, repel the mountain mass from the Unison well; optional story spectacle. No new rule. | 11 | `ECHO-20` — floating memory fragment above well | 7 | STB-027 / — / — | MUS-006 |
| `LVL-04-03` | CH-04 | Everything Pulls | Expert | Standard | All-verb remix | A compact remix: Lark perch + Nim/Orla seats + two chains + three polarity gates + core pair; no single dominant order. | 13 | `ECHO-21` — under the third gate platform | 8 | — | MUS-006 |
| `LVL-04-04` | CH-04 | The Quiet Before | Relax | Relax | Character closure; no fail | Restore five lanterns around the First Engine with gentle crates/chains; Rivet apologizes; friends gather. Cloud Cradle; no hazards. | 6 | `ECHO-22` — behind the last lantern | 4 | STB-028 / STB-029 / — | MUS-007 |
| `LVL-04-05` | CH-04 | The Last Engine | Expert | Standard | Six-node engine alignment | Align three ring chains and three core pairs around the First Engine; latch them with alternating polarities; open the Choice chamber. Canonical 13 actions. | 14 | `ECHO-23` — upper gantry above ring B | 8 | — | MUS-006 |
| `LVL-04-06` | CH-04 | The Last Polarity | Expert | Story | Final choice + balanced synthesis | Slide regulator chain, dock three cores past alternating polarity gates, align engine, choose One Pull / Many Repels / A Lattice of Many Poles, enter gate. Canonical 8 actions (see JSON). | 9 | `ECHO-24` — gantry before the Choice Dais; all 24 unlock the third ending | 8 | STB-030 / STB-031 / STB-032 | MUS-006 |

**Counts check:** levels 24; Echoes 24 (`ECHO-01..24`, one per level); par range 2–14; est. minutes 3–8; music `MUS-003` (Ch1), `MUS-004` (Ch2), `MUS-005` (Ch3), `MUS-006` (Ch4), `MUS-007` (Relax); Story beats mapped exactly to 32 in `narrative.md`.

**Full sample levels (§5 of `levels.md`):** `LVL-01-01` First Spark (Tutorial), `LVL-01-04` Hang-Time (Standard/Medium), `LVL-01-06` The Engine Wakes (Story/Medium), `LVL-02-04` Two Who Repel (Story/Hard), `LVL-02-05` Lantern Lift (Relax), `LVL-03-04` A Chain of Quiet Bridges (Standard/Hard), `LVL-03-06` The Archive's Bargain (Story/Expert), `LVL-04-02` The Sky We Stole (Spectacle/Hard), `LVL-04-06` The Last Polarity (Story/Expert). Machine-readable JSON: `data/levels/LVL-01-01.json`, `data/levels/LVL-04-06.json` (validated structurally and by logical solution proof: 1 counted action/par 2, and 8 counted actions/par 9, all required goals active).

**Data format `magnet-level/1`:** schema, id, chapter/index, title/titleKey, tier/type, estimatedMinutes, parActions, startPolarity, bounds, killY, relax, geometry, polarityGates, zones, anchors, bodies, chains, souls, goals, echo, checkpoints, hintSolution, story slots, music, optionalEchoCount. Validation: unique IDs, bounds, enum values, reference resolution, acyclic circuits/goal dependencies, valid hint steps/counts, Echo/par reachability, relax constraints. **Pipeline:** ScriptableObject authoring -> JSON export -> package + Unity validators -> canonical solver replay -> blind play -> QA; rejection criteria and rate 1.2 polished levels/week (`ASM`) in `levels.md` §6. **Unity replay of all 24: HOLD** until a build exists.

## 7. Narrative and world

**Premise:** Ferrum is held together by **The Lattice**, a magnetic network linking metal, places, memories and identities. Mags wakes **The First Engine** in the Cinderworks, causing **The Unthreading**; districts drift apart. The **Latticewrights** split the network and built the Great Repulsion to keep **The Unison** (a buried magnetic consciousness that wakes if all force converges into one pole) asleep. Mags reconnects communities and Magnet Souls, learns why separation was chosen, and at the Last Polarity chooses One Pull, Many Repels or — with all 24 Echoes — A Lattice of Many Poles. **Tone:** warm, tactile, gently funny, no villain, no gore, no shame; Vey is an antagonist by position, not malice; The Unison is a natural pressure, not a monster.

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Mags** | Player character; tiny two-pole spark | Wants to mend what he broke but acts before thinking; flaw: assumes closeness is always the answer; change: learns that healthy distance is also care and chooses a lattice of many poles. | Earnest, curious, tactile, a little impulsive; speaks in short, wondering lines. | Palm-sized round creature, half Crimson `#FF5A4E` and half Azure `#35C8FF` enamelled body split by a curved brass seam, two bright eye-lights, stubby magnetic hands/feet, small spring antenna; 48 px-at-1080p readable silhouette, 5 px outline. | Hums when near charged metal; taps his seam before switching; bounces on his heels when a Mechanism wakes. | `SFX-MAG-004` (switch Crimson), `SFX-MAG-005` (switch Azure), `SFX-MAG-013` (happy), `SFX-MAG-014` (soft rewind) |
| `CH-02` | **Rivet** | Guide and caretaker of the Cinderworks; old foundry keeper | Wants to keep Mags safe by hiding the engine's history; flaw: overprotects and withholds truth; change: apologizes and trusts Mags with the whole story. | Dry, warm, practical, fond of small routines; calls Mags "little spark". | Bent brass dragonfly-like caretaker robot, one lantern eye, riveted apron, one slightly drooping wing, toolbox satchel; warm amber glow `#FFD166`. | Wipes his lens, taps a loose rivet when nervous, gives directions with a gentle wave. | `SFX-SOUL-001-v1..v3` (talk), `SFX-SOUL-002` (acknowledge) |
| `CH-03` | **Lark** | Shy metallic bird; Magnet Soul and recurring companion | Wants a safe flock and a steady friend; flaw: bolts whenever Mags switches too fast; change: learns to follow through changes and trusts Mags's steadiness. | Shy, observant, curious, playful once calm. | Small brass-and-enamel bird, round body, blue glass chest `#35C8FF`, hinged tail feathers, tiny magnet feet, a small red `+`/blue `−` wing-tip pattern. | Perches, tilts head, hops toward steady opposite polarity, fans tail when calm, hides face with wing when startled. | `SFX-SOUL-003-v1..v3` (chirp), `SFX-SOUL-004` (startle), `SFX-SOUL-005` (happy) |
| `CH-04` | **Nim & Orla** | Opposite magnetic duo; reunion puzzle and recurring friends | **Nim** wants closeness and excitement but pushes too hard; flaw: treats distance as rejection; change: learns to sit beside someone. **Orla** wants calm and space but withdraws completely; flaw: treats closeness as danger; change: learns that a seat nearby is not a merge. | Nim: excitable, chatty, affectionate. Orla: reserved, wry, protective. They speak as a pair, finishing each other's lines. | Nim: round brass-orange `#FF8A5B` body, Crimson `+` diamond crest, bouncy spring feet. Orla: taller blue-steel `#4A7BD0` body, Azure `−` bar crest, smooth slate feet. Both have small glowing seams and distinct silhouettes. | Nim bounces and leans in; Orla folds arms and leans back; seated together their hums alternate into a chord. | `SFX-SOUL-006-v1..v2` (Nim hum), `SFX-SOUL-007` (Nim joy), `SFX-SOUL-008-v1..v2` (Orla hum), `SFX-SOUL-009` (Orla joy) |
| `CH-05` | **Archivist Vey** | Keeper of the Far Reaches and last Latticewright custodian; not a villain | Wants to keep The Unison asleep at any cost; flaw: chose separation over trust and hid the truth; change: guides Mags to find a better way and accepts being proven incomplete. | Measured, tired, precise, dryly kind; speaks in archive metaphors. | Tall thin clockwork archivist in a slate-blue coat, four small brass lens-eyes on a rotating collar, long ribbon-like arms, a lantern-key staff; cool blue-grey with brass accents. | Turns a lens to inspect Mags; taps staff twice before revealing a memory; softens her collar lenses when moved. | `SFX-SOUL-010-v1..v3` (talk), `SFX-SOUL-011` (acknowledge) |
| — | **The Unison** | Buried force, not a speaking character | Wants to pull every memory into one. It has no dialogue and is never shown as a monster; it is a slow pulse and a pressure in the world. | N/A — natural force. | A vast sleeping eye-like pressure in deep amber/indigo layers beneath the Undercore; appears only as an ending illustration and distant pulse. | A slow 12-second breathing pulse in the world background as the engine aligns. | `SFX-SOUL-012` (Sleeper rumble), `SFX-SOUL-013` (Unison pulse) |

**Cast rules check:** every speaking character has a want, a flaw and a change; no character begs, scolds or makes the player feel guilty. Characters appear in animation and sound tables (`animation-audio.md`).

**Stories in numbers:** **32 skippable story beats** (`STB-001..032`, each exactly two quoted lines ≤72 English characters, mapped to levels in `narrative.md` §4), **3 endings** (`EPI-001..003`), **4 mystery boxes** planted/recalled/answered, **11 Journal cards** (`JRN-001..011`). World visibly changes at every milestone (lanterns, bridges, cogs, constellations, Sleeper lift, city alignment, ending overlays) — `narrative.md` §7.

| Epilogue ID | Ending name | Unlock condition | Closing lines (two short lines) | What the world looks like | Thank You note |
|---|---|---|---|---|---|
| `EPI-001` | **One Pull — Reconnect Everything** | Choose One Pull at `SCR-CHOICE-01` (always available) | "Every island returns to one bright center." / "Ferrum is whole. Beneath it, a single eye opens." | All Lattice threads converge into one warm white-gold hub; islands crowd into a single glowing continent; lanterns blaze; in the deep, one huge eye opens slowly and the world holds its breath. | "You chose closeness. The world is whole and changed; the next chapter belongs to everyone." |
| `EPI-002` | **Many Repels — Preserve Separation** | Choose Many Repels at `SCR-CHOICE-01` (always available) | "The islands keep their distance, and their songs." / "Mags keeps travelling, a small bridge between them." | The Lattice stays split into gentle blue and red arcs; islands orbit apart but every lantern is lit; Mags walks a small bridge with Lark, Rivet, Nim and Orla waving from different islands. | "You chose protection. Nothing is lost; the world is safe and still learning how to visit." |
| `EPI-003` | **A Lattice of Many Poles — The Balanced Chord** | Choose A Lattice of Many Poles, enabled only when `echoCount == 24` at `SCR-CHOICE-01` | "Every island keeps its note, and all of them are heard." / "The Unison sleeps. Ferrum has learned a new chord." | The Lattice becomes a braided pattern of alternating Crimson/Azure threads linking every island in paired chords; communities can travel and return; the Unison's eye stays closed and calm beneath a woven gold-and-blue seal. | "You listened to every memory. Ferrum is connected without being consumed; there is room for every note." |

**Ending rules:** none is labelled "bad" or "wrong"; two are bittersweet and one is hopeful synthesis. `One Pull` and `Many Repels` are always available. `A Lattice of Many Poles` requires all 24 Memory Echoes (`ECHO-01..24`), never a purchase, and the locked text states the exact count and points to the Memory Journal. After any ending, `SCR-END-01` offers `Replay Final Choice` (restores pre-choice save snapshot), `Memory Journal`, `Return to Map` (post-game Echo cleanup) and `Main Menu`. There is no epilogue ad, purchase prompt, rating prompt or notification.

| Chapter / world | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| CH-01 Cinderworks | "What is the First Engine for, and why does the Lattice hum?" | `LVL-01-01` (hum, bright door); `LVL-01-05` ("hold hands") | `LVL-01-06` (engine wakes, Unthreading) | `LVL-03-05` (Sleeper: "weight of the world"), `LVL-03-06` (Vey's explanation) |
| CH-02 Driftmarket | "Why do the floating districts drift apart, and what do the lanterns remember?" | `LVL-02-01` (used to be one street); `LVL-02-02` (lanterns hum) | `LVL-02-04` ("two notes share a chord"), `LVL-02-06` (Vey's invitation) | `STB-024`–`STB-026`, `LVL-04-06` |
| CH-03 Far Reaches | "Who built the Great Repulsion, and what is it holding down?" | `LVL-03-01` ("very good at keeping secrets"); `LVL-03-03` (archive memory plates) | `LVL-03-05` (Sleeper's line), `LVL-03-06` mid | `LVL-04-02` (Latticewright flashback) and `LVL-04-06` endings |
| CH-04 Undercore | "Can a world stay connected without collapsing into one pole?" | `LVL-04-01` (alternating gates), `LVL-04-02` ("held breath") | `LVL-04-04` ("not merged, beside"), `LVL-04-06` pre-choice | `LVL-04-06` ending choice and epilogue (`EPI-001..003`) |

**Ending fairness:** One Pull and Many Repels are always available; A Lattice of Many Poles requires all 24 free Echoes, shows exact `x/24` count and a Journal link when locked, has no purchase path, and Replay Final Choice reopens the choice from a saved pre-choice state (no redoing the room). No ending is labelled 'bad'; all are warm closures.

## 8. Progression, economy and reward summary

**Progression/economy (`economy.md`):** zero currencies, zero shop, zero upgrades, zero paid conveniences. Progression = chapter/level unlock by completion + 24 non-spendable Memory Echoes + optional Resonance pips + 3 ending cards + 11 Journal cards. All 24 levels, sources, unlock schedule (UL-01..UL-08), Day-1/7/30 journey, anti-exploit rules and free-completion proof are in `economy.md`; economy simulator `N/A — no currency/prices/drops/timers`. Requirements: `REQ-017`, `REQ-019`, `REQ-020`; tests `TC-PROG-001..004`.

**Game feel and reward (`reward-map.md`):** six-step colour/pitch combo `C5–D5–E5–G5–A5–C6` (up to `C7`), every step paired with shape/icon/scale and haptic; feedback latency <100 ms; 150–300 ms quiet dips before payoffs/milestones; 24 reward rows `DM-001..024` covering every action, dock, chain, resonance, Echo, story, milestone, fail comfort, invalid target and ending. No reward tied to payment/chance; no intensity 4–6 stacked back-to-back; every row has a reduced-motion alternative.

Base palette tokens live in `screens-and-ui.md`; polarity gameplay colours are Crimson `#FF5A4E` (`+` diamond) and Azure `#35C8FF` (`−` hexagonal bar). Combo steps escalate toward warm gold so reward hits stand out from the calm base. Notes climb the **C-major pentatonic scale** `C5–D5–E5–G5–A5–C6` (extendable up to `C7`, two octaves across extended chains, then reset). Steps reset when a combo ends, on rewind, or after 45 s without an eligible event. Every step pairs with shape/icon/scale and haptic so colour is never the only signal.

| Step | Trigger | Base hex | Glow / flash hex | Particle / sprite | Scale or screen impulse | Duration (ms) | Sound pitch note | Haptic | Reward map row | Shape / pattern backup | Reduced-motion alternative |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | First tug / small success (grip lock or object begins moving) | `#35C8FF` Azure (or `#FF5A4E` Crimson for red-pole objects) | `#9BE8FF` | 4 soft dot sparks fading out, no screen flash | 1.03× on target; 0 px camera shake | 120 | `C5` | `HAP-001` light tick | `DM-002` | Single ring outline pulses once around target | Static 2 px ring outline for 200 ms; no scale, no particles |
| 2 | Dock / latch / attach / repel launch | `#E7B24A` Brass | `#FFE7A3` | 10 brass wedge sparks, small latch icon pop | 1.06× on target; 1 px impulse | 220 | `D5` | `HAP-002` light bump | `DM-003`, `DM-023` | Latch/horseshoe icon draws in 180 ms | Static latch icon + gold outline; no particles |
| 3 | Link / discovery / Echo found | `#FF8A5B` Warm coral-brass | `#FFD08A` | 16 spark wedges + two-ring link glyph | 1.08× on target; 0 px shake | 280 | `E5` | `HAP-003` medium pulse (`DM-010` uses `HAP-007`) | `DM-004`, `DM-010` | Two linked rings glyph draws; Echo tri-ring icon fills | Static linked-ring icon + 1.5 s colour card |
| 4 | Chain / series complete (≥2 docks/links within 45 s) | `#FFB84D` Gold-orange | `#FFE9B0` | 24 wedges + three-node chain glyph, tether brightens | 1.10× on chain; 2 px shake (reduced: none) | 360 | `G5` | `HAP-003` medium pulse | `DM-005` | Three-node chain glyph fills node by node | Static brightened chain glyph + text `"Chain complete"` |
| 5 | Resonance (pair seated, all goals half-done, or payoff) | `#FFD166` Warm gold | `#FFF4D6` | 32 soft star wedges + concentric rings rising from solved object | 1.12×; 6 px shadow spread, no screen flash | 480 | `A5` | `HAP-004` medium double | `DM-006`, `DM-008`, `DM-012`, `DM-020` | Concentric ring glyph (1–3 arcs) | Static warm-gold card + concentric ring icon for 800 ms |
| 6 | Full Bloom (goal set complete / perfect chain / milestone peak) | `#FFE9A8` Pale gold | `#FFF7E0` | 48 wedges + 3-orbit bloom, held glow for 200 ms (never a white full-screen flash) | 1.16× on hero/target; 4 px shake; 0 full-screen white flash | 650 | `C6` | `HAP-004` / `HAP-005` strong swell on milestones | `DM-007`, `DM-009`, `DM-013`, `DM-014`, `DM-015`, `DM-018`, `DM-019` | Three-orbit bloom + star count glyph | Static gold card + orbit icon + text label; no particles/shake/scale |

**Rules check:** each step is stronger than the previous (count, pitch, haptic, scale); after a step-6 peak, the next event resets to step 1 or lower and no step 5/6 plays for at least 1.5 s unless it is the result sequence's own staged pip reveal. Flashes stay below 3 per second and no step uses a full-screen white flash; the brightest gold is never the resting background. The combo is a **feedback chain only**: it changes no physics, rewards, pips, Echo odds or unlock state.

## 9. UI and screens summary

**18 screens/popups/overlays:** `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-PRE-01`, `SCR-GAME-01`, `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-RESULT-01`, `SCR-FAIL-01`, `SCR-CHOICE-01`, `SCR-END-01`, `SCR-JOURNAL-01`, `SCR-SETTINGS-01`, `SCR-HELP-01`, `SCR-CONSENT-01`, `SCR-CREDITS-01`, `SCR-ERROR-01`. Full per-screen tables (purpose, preconditions, layout, elements, states, actions, animations, sounds, back, edge cases, accessibility, analytics) are in `screens-and-ui.md` §2. **N/A:** Shop, Purchase/Restore, Ad offer, Daily Reward/Puzzle, Notification Settings, Rate prompt, Parent Gate, Language selector (`DEC-010`; consent is optional and never blocks play).

**UI system:** 1920×1080 reference, 16:9/16:10/21:9 + 1280×720 minimum; 8 px spacing scale; 48×48 px minimum targets; two OFL fonts (Baloo 2 display, Atkinson Hyperlegible body); colour tokens with measured contrast (primary 17.67:1, secondary 11.13:1, ink on accents ≥6.19:1); 2.5D depth tokens E0–E3; components with idle/focus/press/release/disabled/toggle/tab states. **Reward combo** uses warm gold steps reserved for skilled play, never as resting background.

## 10. Art, animation and audio summary

**Art (`art-assets.md`):** 5 adjectives (tactile, luminous, cozy-industrial, handcrafted, hopeful); 6 reference images described in words; **2.5D look system**: fixed top-left 45° light, 4-layer sprites, bevel 10/8/6/12/14 px, soft shadows (+4/+8 blur 16 35% #050916), 5 px ink outline + 2 px inner contour, 3-stop gradients, 3 parallax layers (0.15/0.40/0.80) + foreground (1.20), UI elevation stack E0–E3. **Inventory:** 117 base visual assets (Branding 4, UI 20 bases/77 outputs, Icons 35, Characters 8/29, Endings 3, Objects 19/55, Worlds 16, VFX 12/17) → 236 visual outputs + 2 source-only fonts; complete contract in `data/asset-register.csv`, inventory in `art-assets.md` §5.3. Budgets: UI atlases ≤2048², world layers 2304×1080, texture memory ≤900 MB low-end, build ≤1.5 GB. Placeholder policy: `TEMP-ASSET-*` replaced before beta; zero in final prompts.

**Animation & audio (`animation-audio.md`):** **122 animation sheets** (Mags 12, Souls 25, Objects 20, World layers 16, UI 35, Reward 14) — every one has trigger, duration, easing, loop, layers, interrupt, reduced-motion alternative, sound, haptic, priority and a prompt in `asset-engine.md`; **68 SFX bases → 85 variants**; **14 music cues → 28 adaptive stems** (menu, map, four chapters, relax, final choice, two ending cues, four stingers); **8 haptic patterns** (`HAP-001..008`). Mix: −16 LUFS integrated / peaks < −1 dBTP (`ASM-018`), max 24 voices, music ducking 6–8 dB, quiet dips, full sound-off caveats; every critical cue has visual/text substitute. Build measurements **HOLD**.

## 11. Technical plan summary

**Baseline:** Unity **6 LTS** (exact patch pinned at bootstrap, `OQ-002`), URP 2D Renderer, IL2CPP Windows x64, Input System, TextMeshPro/UGUI, Localization, Addressables, Test Framework, Newtonsoft JSON (MIT); no ad/IAP/notification SDK. **Layers:** Domain / Application / Infrastructure / Presentation / Content / EditorTools / Tests; Domain has no UnityEngine dependency. **Scenes:** persistent Boot + additive MainMenu, Map, Gameplay_Chapter, UIOverlay; Addressables groups Core, UIStories, CH01..CH04 with previous-chapter unload. **17 systems** (`SYS-01..17`) and **28 components** (`CMP-01..28`) with interfaces, offline/failure behaviour and test hooks. **Save:** `save_v1.json` + `.bak`, atomic temp+replace, SHA-256, migration chain, corrupt-main recovery, no PII, no mid-room state, clock has no effect. **Determinism:** fixed-point 120 Hz solver for goal outcomes, Unity Physics2D cosmetic-only, 100-run/2-PC proof required. **Performance budgets (`ASM`):** 60 FPS target / 30 FPS floor low-end, ≤1.8 GB memory, ≤1.5 GB build, load ≤2.5 s, restart ≤1.0 s, GC ≤0.2 KB/frame, 30-min soak. **CI:** package validator, EditMode/PlayMode tests, content/asset validation, IL2CPP build, P0 smoke, release symbol scan, rollback depot. **Debug/cheat menu:** F9 dev-only; listed cheats and release strip list; CI/manual proof required at build. **All build/test evidence HOLD.**

## 12. Accessibility and localization summary

**18 measurable requirements (`A11Y-01..18`)** covering contrast (normal ≥4.5:1, large/essential ≥3:1), colourblind shapes and palettes, +/− polarity glyphs on every charged object, sound-off full completion, reduced motion, 100/125/150% text, screen-reader labels/roles/announcer + optional TTS, keyboard/gamepad-only flows, ≥48×48 px targets, haptics toggle, high contrast, ≤3 flashes/s and no full-screen white flash, captions, accessible tutorial, pause/exit, assists, motion comfort and plain language. **Launch localization:** English (`en`) only, all strings keyed, pseudo-locale `en-XA` +40%, fonts OFL 1.1 with fallback, max lengths, future RTL plan (N/A at launch). Full table and test mapping in `accessibility-localization.md`; build measurements `HOLD`.

| ID | Area | Requirement | Measurement / acceptance criterion | Test IDs |
|---|---|---|---|---|
| `A11Y-01` | Colour and contrast | Normal text ≥ **4.5:1**; large text (≥24 px bold or ≥32 px) and essential UI/icons/gameplay boundaries ≥ **3:1**; colour is never the only signal. | Token contrast script passes every text/background and essential component pair; manual low-light/bright-light check. Ratios in `screens-and-ui.md` §5 (primary 17.67:1, secondary 11.13:1, ink on accents ≥6.19:1; muted only on deep/sky 6.07/5.12:1). | `TC-A11Y-001` |
| `A11Y-02` | Colourblind modes | Standard + colourblind-safe palette; every colour-coded gameplay element has shape/icon/pattern backup. | Protanopia, deuteranopia and tritanopia simulation: polarity still readable via `+` diamond vs `−` bar/hex; Echo tri-ring; latch horseshoe; lock padlock; check; warning triangle; chain rings. | `TC-A11Y-001` |
| `A11Y-03` | Polarity readability | Every charged entity displays an embossed `+` diamond or `−` bar (Mags body halves, crates, anchors, chain caps, gates, UI icons). | Screenshot review of all 24 levels + UI; 0 polarity entities relying on red/blue alone; greyscale test passes. | `TC-A11Y-001`, `TC-AUD-001` |
| `A11Y-04` | Sound-off play | Whole game completable with all audio muted; every critical audio cue has a visual, text or haptic substitute. | Full playthrough of 3 rooms + final choice muted; compare SFX list (`animation-audio.md` §4) for substitutes; no information lost. | `TC-A11Y-003` |
| `A11Y-05` | Reduced motion | Independent Settings toggle removes screen shake, zoom, flash, rapid motion, particle travel/trails, parallax/ambient drift, button bounce, typewriter text; replaces with static outline/icon/colour card/text. | Compare all 122 `ANM` rows and `DM` rows with mode on; no disallowed motion; timings and information preserved (`animation-audio.md` §2.5). | `TC-A11Y-004` |
| `A11Y-06` | Text size | Settings option for **100% / 125% / 150%**; at 150%, no clipping, overlap or lost actions. | Layout matrix at 1280×720 and 1920×1080 with 150% text on every screen + story + hints; all buttons reachable; scroll appears when needed. | `TC-UI-006`, `TC-A11Y-002` |
| `A11Y-07` | Screen reader and semantics | Every interactive element has a programmatic label and role; state changes are announced; all meaningful images/art have text alternatives (portraits via speaker name, ending art via title/closing lines, Echo art via title/lore). | `AccessibleLabel` component + `AccessibilityAnnouncer` live region on every control; optional OS TTS adapter reads same strings; pass on Main Menu, Settings, Hint, Consent, Result, Choice, Ending, Story. | `TC-A11Y-007` |
| `A11Y-08` | Keyboard and PC navigation | Complete play and navigation by keyboard only (mouse optional) and by gamepad; visible focus, logical tab order, no focus trap outside modals. | Full menu, tutorial, one room, Settings/Consent, Result and Choice by keyboard only and gamepad only; focus ring visible at 4 px `#FFE27A` + 2 px ink; focus returns to opener on popup close. | `TC-A11Y-005` |
| `A11Y-09` | Touch targets / pointer targets | Minimum **48×48 px at 1080p** equivalent for all interactive targets (64×64 preferred for icon buttons; 80 px primary buttons); ≥8 px spacing. | Measure every interactive bound in layout captures; fail any target below 48×48 px or overlapping hit areas. Touch/one-hand `N/A — Windows PC only`. | `TC-A11Y-002` |
| `A11Y-10` | Haptics toggle | Independent On/Off in Settings > Audio; haptics never the only feedback; default off if controller lacks rumble. | Toggle test with all 8 `HAP` patterns; verify visual/text/SFX substitutes remain. | `TC-AUD-006` |
| `A11Y-11` | High contrast | Optional High Contrast mode adds 3 px `#FFE27A`/`#F4F7FF` outlines to interactables, hazards, tether and goals, strengthens panel borders, dims background layers 15%. | Visual check in low-light and bright-light; gameplay readability with all polarity shapes; no reward/world info lost. | `TC-A11Y-001` |
| `A11Y-12` | Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; no rapid full-screen luminance shifts; respect WCAG 2.2 guidance. | Frame-by-frame review of all `ANM-RWD-*`, combo steps, milestones, story/ending; flash counter ≤3/s; step 6 uses particles/cards, not white screen. | `TC-A11Y-004` |
| `A11Y-13` | Captions and text alternatives | Story text is displayed in full; speaker name shown; critical sound cues have text/icon (e.g., `Rewinding...`, `Lark is startled`, `No magnet target`, `Chain complete`); no meaning only by sound. | Caption/key pairing audit across all SFX/MUS; story overlay text equal to audio intent; subtitles cannot be disabled for story (they are the dialogue). | `TC-A11Y-003`, `TC-AUD-005` |
| `A11Y-14` | Accessible tutorial | Tutorial follows `mechanics.md` §6, with standard, sound-off, reduced-motion and larger-text variants; skippable/replayable. | Test first 10 rooms' prompts in each mode; skip and replay; no prompt clipped at 150%. | `TC-MECH-012`, `TC-A11Y-002` |
| `A11Y-15` | Pause and exit | Pause/leave safely without losing major progress; focus loss auto-pauses; confirm before leaving mid-room. | Every screen reachable back to Pause/Map/Menu; alt-tab test; progress preserved; no focus trap. | `TC-UI-008`, `TC-MECH-011` |
| `A11Y-16` | Gameplay assists | Remappable keys/gamepad, Grip hold/toggle, aim assist Standard/Strong/Cycle-only, rewind hold 0.5 s/0.2 s, Echo Sense toggle/hold, no rapid repeated presses required, no timer. | All assists present in Settings > Gameplay/Controls; assist use never reduces pips/Echoes or triggers purchase prompt. | `TC-A11Y-005`, `TC-UI-006` |
| `A11Y-17` | Motion comfort | Camera look-ahead smoothed, no forced camera rotation, optional attach zoom disabled in reduced motion, no head-bob, no motion-only puzzle solution. | Play 3 rooms with reduced motion; compare camera; no puzzle requires seeing motion only (Echo Sense + static outlines reveal). | `TC-A11Y-004` |
| `A11Y-18` | Reading and plain language | Story lines ≤72 English chars and two lines; UI copy plain, short, non-blaming; hint text reading age ~10; no abbreviations without expansion. | Editorial pass + readability review; no banned shame phrases; string max lengths per key. | `TC-NAR-001`, `TC-UI-006` |

## 13. Analytics, privacy and ethics summary

**Analytics (`analytics-privacy.md`):** **38 opt-in events `ANL-001..038`**, off by default, `Analytics`/`Technical`/`Necessary-local` categories, vendor-abstract `SYS-13`, queue cap 100, dedupe keys, no PII/free text, withdrawal stops capture and clears unsent queue, reject = accept, consent never blocks play. KPI table `KPI-01..20` with formulas and `ASM` targets, warning thresholds and decision rules (fix the design, never add pressure/ads). No ad/IAP funnels exist. Privacy policy/data inventory/licence/IP in `release-legal.md` §5; processor/regional review pending `OQ-010`.

- Rows: **111** (`ETH-001..ETH-111`).
- Questions covered: **EQ-01..EQ-21** (all present; coverage asserted by `tools/build_ethics.py`).
- Open FIX rows: **0**. Design-stage PASS is not a release claim; build verification and release-candidate re-audit remain `HOLD` (`OQ-004`, `OQ-012`).
- Hard rules check: no paid randomness, gambling look-alike, fake urgency, pay-to-win, paywall, guilt/shame, away-punishment, trap session, deceptive near-miss, purchase prompt during play/tutorial/fail, ads, child pressure, colour-only signal, forced consent or guaranteed-revenue claim exists in this design.
- Thank You Test sentence: *Would the player be glad tomorrow that they played and that they spent what they spent?* **Design answer: Yes** — they receive a complete, calm, generous 3–4 hour game with a free third path earned by attention, no ads, no purchases after the initial price, no timers and no guilt. Validate in playtest.

## 14. QA, playtest and release summary

**QA (`test-notes.md`):** **86 test cases** across 15 prefixes (MECH 15, UI 9, LVL 7, NAR 4, PROG 4, SIM 7, AI 6, AUD 6, A11Y 8, ANL 3, SAVE 5, PERF 4, ETH 3, PT 2, REL 3); every applicable area covered; N/A areas stated (ads/IAP/retention/WebGL/mobile). **Round 1 Gate 4:** 3-room greybox, 5 target testers, 15-min moderated sessions; thresholds ≥4/5 understand goal, ≥4/5 explain rule, median enjoyment ≥4, fairness ≥4, ≥4/5 want more, 0 crashes/P0. **Round 2:** 5–8 testers incl. ≥2 accessibility/low-skill, 45–60 min. Current Gate 4: **HOLD — awaiting prototype test results**. Current Gate 6: **HOLD — verification pending**.

**Release/legal/production (`release-legal.md`):** policy register `POL-001..016` (live verification pending), MVP + cut list, RACI, budget USD 420k (`ASM`), store copy/screenshot plan/trailer storyboard, 2–4 week closed-beta/soft-launch gates, 90-day post-launch plan with rollback, privacy/data inventory, licence register, IP clearance plan (trademark search **HOLD**), age rating target PEGI 3 / ESRB E (pending), support/incident process. Full milestone table:

##### 2.4 Milestones, durations and exit criteria (`ASM-022`; durations in working weeks unless noted)

| Milestone | Target timing | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| **M0 — Design baseline sign-off** | Week 0–1 | Standard design package (this repo), registers, asset prompt pack, prototype plan | Product/design/tech/art/QA/legal reviewers sign or log exceptions; scope locked; prototype pass criteria agreed | This package; `OQ-001/006/007` initial decisions |
| **M1 — Greybox prototype & Gate 4** | Week 1–3 (2-day build + 1-week playtest/analysis) | Windows greybox of 3 prototype rooms, placeholder assets, input/solver/rewind/save stub, 5-tester Round 1 notes | Gate 4 PASS (`TC-PT-001`) or REVISE with fix and retest; no P0 crashes; design update logged | Unity 6 LTS bootstrap, input map, fixed-point solver core, `OQ-004` |
| **M2 — Vertical slice** | Week 4–11 (8 weeks) | 6 polished rooms across CH-01/CH-02 incl. one Relax and one soul room; 18 screens shell; final-look art for 1 world; audio/SFX sample; save/load; content tool | Slice playable end-to-end; content validator + solver green; Round 2 testers recruited; performance within 20% of budgets; design/tech risk list shrunk | M1 pass; art/audio pipeline; SaveService; UI router; `OQ-002` pinned versions |
| **M3 — Content production** | Week 12–31 (20 weeks) | All 24 rooms, 4 world layer sets, 8 characters/endings, 122 animation sheets, 85 SFX variants, 28 music stems, 18 screens, story/strings | 24/24 levels validated and blind-played; all assets replace TEMP; all prompts generated/reviewed; localization pseudo-locale pass; P0/P1 bug count trending to 0 | M2 exit; content templates; asset batch pipeline; stable tools |
| **M4 — Beta & Round 2 playtest** | Week 32–39 (8 weeks) | Feature-complete beta; Round 2 playtest (5–8 incl. accessibility testers); tuning pass; full test suite, save/migration, 100-run determinism, 30-min soak, 5-resolution/150% text captures | Round 1/2 thresholds pass or fix/retest with ≥3 testers; 0 open P0/P1 defects; accessibility checks pass; performance/conformance evidence stored; content locked | M3 complete; QA matrix; test devices; `OQ-004`/`OQ-010` |
| **M5 — Release candidate & submission** | Week 40–43 (4 weeks) | Release candidate build; store page, capsules, 6 real screenshots, 25-s preview, copy, privacy policy, EULA/terms if required, age questionnaire, licence/third-party notices, IP check | Store assets ready; policy register re-verified; age rating submitted/approved; legal/privacy sign-off; ethics audit re-run all PASS; `TC-REL-001..003` pass; `OQ-003/011` closed | M4 complete; final art/audio; `OQ-001/008/009/011` |
| **M6 — Launch** | Week 44 | Public Windows PC release on Steam; launch-day build checks; support/FAQ ready | Launch build matches RC + hotfix only; crash/save monitoring ready; rollback depot ready; launch checklist complete | M5 approval; platform review complete |
| **M7 — Post-launch 90 days** | Weeks 45–56 | Hotfixes, tuning from evidence, optional updates 1–3 per §4, satisfaction/ethics review | No open P0/P1; rollback ready for each update; decisions logged; review response cadence met | Launch; analytics consent cohort or playtest/reviews; `OQ-005/007/008` |

Total plan ≈ 44 weeks to launch + 12 weeks post-launch, within the 12-month assumption (`ASM-022`). **No milestone has been completed at the time of this package.**

## 15. Asset prompt pack summary

**`asset-engine.md`:** **484 generated outputs** — 236 visual variants, 122 animation sheets, 85 SFX variants, 28 music stems, 13 store assets — plus **2 source-only fonts**. Every row has a standalone prompt with full style anchor, palette hexes, composition, exact dimensions/frame layout, negative prompt and acceptance check; every audio prompt states duration, BPM/key, loop points, variants, mix/loudness target and avoids. Batches 1–7; coverage audit **PASS — zero missing prompts**, prompt check failures 0, duplicate outputs 0; no `TEMP-ASSET` in prompts. Coverage result: PASS — zero missing prompts. `STORE-06..11` are composition guides replaced by real build captures; `STORE-12/13` carry the approved tagline.

## 16. Register snapshots

| Register | Count | File | Snapshot below |
|---|---:|---|---|
| Requirements | 36 (`REQ-001..036`) | `registers/requirements.md` | Priorities and statements |
| Assumptions | 24 (`ASM-001..024`) | `registers/assumptions.md` | All 24 values/status Open |
| Decisions | 18 (`DEC-001..018`) | `registers/decision-log.md` | All 18 decisions |
| Open questions | 12 (`OQ-001..012`) | `registers/open-questions.md` | All 12 questions |
| Risks | 18 active (`RSK-001..018`) | `registers/risk-register.md` | All 18 active risks |
| Policy | 16 (`POL-001..016`) | `registers/policy-register.md` | Platform/rule/conservative value |
| Ethics | 111 (`ETH-001..111`) | `ethics-audit.md` | 111 PASS at design, 0 open FIX |
| Traceability | 629 links, 36/36 REQs | `registers/traceability.csv` | Entity families: accessibility_req 25, ai_behaviour 4, analytics_event 38, animation 122, character 5, echo 48, ending 3, haptic 8, level 48, mechanic 6, music 14, object 19, requirement 107, reward 24, screen 18, sfx 68, story 64, unlock 8 |
| ID registry | 870 IDs, 31 types | `registers/id-registry.md` | Full list in file |

### 16.1 Requirements snapshot

| REQ | Priority | Statement |
|---|---|---|
| `REQ-001` | P0 | The three-room greybox prototype shall demonstrate the core loop: read polarities -> switch -> grip pull/push -> dock/reward -> reach gate. |
| `REQ-002` | P1 | Every launch level's required solution shall depend on at least one polarity-dependent magnetic relationship; no level shall be solvable by walking/jumping alone. |
| `REQ-003` | P0 | All gameplay actions shall be available on keyboard+mouse and gamepad, remappable, and displayed in Controls & How to Play. |
| `REQ-004` | P0 | Opposite polarity shall attract and matching polarity shall repel for every loose body, anchor, chain and soul Aura interaction, with no exceptions. |
| `REQ-005` | P0 | Holding Magnet Grip shall lock one eligible target within 6.0 m and 120° aim cone with line of sight, show a ≤100 ms tether/glyph response, and break safely when eligibility is lost. |
| `REQ-006` | P0 | Magnet Ride shall pull Mags to an opposite-polarity anchor, attach/traverse, and release with a repel impulse when polarity is switched; matching polarity shall repel Mags away. |
| `REQ-007` | P1 | Tethering any relay of a charged chain shall move the whole chain group by the authored scalar/path or rigid-cluster rule, with force divided by total mass and clamps honored. |
| `REQ-008` | P1 | Magnet Souls shall follow deterministic authored behaviours: Lark (Perch/Curious/Startled/Follow), Nim & Orla (Idle/Repel/Seated/Resonance), Sleeper (Dormant/Waking/Awake), City Cores (Alternating pair check). |
| `REQ-009` | P0 | A level shall resolve as a win only when all required goals are active and Mags safely enters the awakened Resonance Gate; win shall take priority over a same-step void crossing. |
| `REQ-010` | P0 | Falling below killY or touching a Frayed Arc shall rewind to the last Resonance Lantern snapshot in under 1.0 s without losing collected Echoes or story unlocks. |
| `REQ-011` | P0 | Pause shall freeze simulation, and focus loss/background/minimise shall auto-pause, duck or mute audio, and resume from the exact pre-pause state without progress loss. |
| `REQ-012` | P0 | Goal-critical magnetic motion shall use a fixed-point 120 Hz kinematic solver; Unity Physics2D shall never affect win, fail, docking or creature state. |
| `REQ-013` | P0 | Tutorial prompts shall teach one idea per room, be skippable and replayable, and free hints shall be sourced only from each level's validated solution. |
| `REQ-014` | P1 | Echo Sense shall highlight interactable charged bodies, polarity glyphs, anchors, Echoes and the next hint target without requiring colour or audio. |
| `REQ-015` | P0 | Launch content shall contain 4 chapters × 6 handcrafted levels (24 total), following the sawtooth difficulty curve and all declared content types. |
| `REQ-016` | P0 | Every launch level shall have a unique ID, valid data, intended solution, reachable Echo and reachable par, with no soft-lock or unsolvable state. |
| `REQ-017` | P1 | There shall be exactly 24 optional Memory Echoes (one per level); collecting all 24 shall unlock the third ending option at SCR-CHOICE-01, and no purchase shall be required. |
| `REQ-018` | P1 | Story shall deliver 32 short skippable beats plus 3 endings, with every character having want/flaw/change, and chapter mystery boxes planted/recalled/answered. |
| `REQ-019` | P1 | Progression shall be linear chapter/level unlock with zero currency, zero shop and zero upgrade grind; no soft-lock or negative balance state shall exist. |
| `REQ-020` | P1 | Echo collection and chapter unlocks shall persist across save/load, pause, rewind and app restart, and unlock state shall never regress. |
| `REQ-021` | P0 | The game shall provide all 18 specified screens/popups with working forward, back, pause, focus and rapid-input rules; omitted commerce/retention screens are N/A. |
| `REQ-022` | P1 | UI shall use the 2.5D depth tokens, specified palette/typography and a 1920×1080 reference layout that remains unclipped at 16:9, 16:10 and 21:9 and at 150% text. |
| `REQ-023` | P1 | The final choice screen shall present all three endings truthfully, show the Echo requirement for the balanced option without pressure, and never preselect or punish either choice. |
| `REQ-024` | P1 | Art shall apply the 2.5D look system (top-left 45° light, bevels, 4-layer sprites, soft shadows, outlines, 3 parallax layers + foreground per world) to every world/character/UI asset. |
| `REQ-025` | P1 | Every required state/character/object/world/UI/reward moment shall have animation IDs with timing, interrupt rules, reduced-motion alternatives and deterministic end states. |
| `REQ-026` | P1 | Audio shall provide specified SFX/music coverage, pitch/variant rules, adaptive music layers, loudness target −16 LUFS / −1 dBTP (ASM), sound-off substitutes and a haptics map with off switch. |
| `REQ-027` | P0 | Unity architecture shall separate domain/application/presentation/infrastructure/content, load validated data-driven levels, and save atomically with backup, versioning and migration. |
| `REQ-028` | P1 | The Windows build shall meet the stated performance budgets: 60 FPS target / 30 FPS floor, memory, load, restart, GC and 30-minute soak on low/mid/high PC classes. |
| `REQ-029` | P1 | Builds shall be reproducible through CI (compile, tests, content validation, asset validation, player build, size check) and debug/cheat menus shall be absent from release builds. |
| `REQ-030` | P0 | Accessibility shall meet measurable rules: contrast, colourblind alternatives, sound-off completion, reduced motion, 150% text, full keyboard/gamepad navigation, 48 dp-equivalent targets, high contrast, ≤3 flashes/s and captions. |
| `REQ-031` | P2 | Launch localization shall be English (en) with keyed strings, OFL fonts, ≥40% text-expansion tolerance, pseudo-localization pass and 150% user text scale. |
| `REQ-032` | P1 | Analytics shall be opt-in, consent-gated, vendor-abstract, PII-free and fully optional; declining consent shall not block any feature. |
| `REQ-033` | P1 | Release package shall include policy register, store checklist and copy, age-rating/privacy/data inventory, licence register, IP clearance plan, production plan and ≥10-risk register. |
| `REQ-034` | P1 | Production shall be planned in vertical slices with MVP/cut list, roles, milestones, budget assumptions, definition of done and a 90-day post-launch plan with rollback/kill switches. |
| `REQ-035` | P1 | QA shall specify at least 84 concrete test cases across all applicable areas, two playtest rounds, device/resolution matrices and a 10-case P0 regression smoke list. |
| `REQ-036` | P1 | asset-engine.md shall contain a standalone prompt for every AST variant, ANM sheet, SFX variant, MUS stem and store asset, with 2 source-only fonts and zero missing or duplicate outputs. |

### 16.2 Decisions snapshot

| DEC | Decision |
|---|---|
| `DEC-001` | Use **Standard** preset, delivered in one-go mode with Checkpoints 1–3 completed without waiting for "continue". |
| `DEC-002` | Scope is **4 chapters × 6 handcrafted levels = 24**, sampled in **9 full level specifications** (within Standard's 5–10). |
| `DEC-003` | Dimension is **2.5D side-view with 3D-rendered sprites on a 2D gameplay plane** and layered 2D sets. |
| `DEC-004` | Single magnetic rule: **opposite poles attract, matching poles repel**, for loose bodies, anchors, chains and soul Aura. Polarity labels Crimson + and Azure −. |
| `DEC-005` | Magnet Grip is a **held, single-target** action (no energy meter) with 6.0 m range, 120° aim cone, LOS, deterministic tie-breaks; switching polarity mid-tether keeps the tether and reverses force. |
| `DEC-006` | Fail is **rewind to last Resonance Lantern** (no lives/timers). Lose conditions are only killY void and Frayed Arc; optional pips never gate progress. |
| `DEC-007` | Goal-critical magnetic/chain motion uses a **fixed-point 120 Hz kinematic solver** with authored modes (TetherBody, RailBody, TrackChain, ClusterChain); Unity Physics2D is cosmetic only. |
| `DEC-008` | There are **24 Memory Echoes**, one per level; all 24 unlock the third ending option. Hints do not affect Echoes or pips. |
| `DEC-009` | Three endings at the Last Polarity: **One Pull (reconnect all)**, **Many Repels (preserve separation)** and **A Lattice of Many Poles (balance, requires all 24 Echoes)**. No ending is labelled "bad"; two are bittersweet, third is hopeful. |
| `DEC-010` | Commercial model is **premium one-time Windows PC purchase**, with no ads, IAP, subscription, notifications, events or live operations. Monetization and Retention modules are NOT APPLICABLE. |
| `DEC-011` | Activate **21 modules**; mark Monetization/Live Ops and Retention NOT APPLICABLE; no BLOCKED modules. |
| `DEC-012` | Launch **English only**, keyed strings, no voice-over; fonts Baloo 2 + Atkinson Hyperlegible (OFL 1.1); analytics opt-in and PII-free. |
| `DEC-013` | Levels are authored in a Unity editor tool using ScriptableObjects, exported to schema-versioned magnet-level/1 JSON for validation, solver proof, hint generation and tests; runtime loads validated data. |
| `DEC-014` | World/lore names: Ferrum, The Lattice, The Unthreading, The First Engine, The Unison, Latticewrights, Cinderworks, Driftmarket, Far Reaches, Undercore; cast Mags, Rivet, Lark, Nim & Orla, Archivist Vey. |
| `DEC-015` | Apply the **2.5D look system** with fixed top-left 45° light, 10 px button bevel / 8 px panel / 6 px card / 12 px popup, 5 px outlines, 4-layer sprites, soft shadows, 3 parallax layers + foreground, UI elevation 0–3. |
| `DEC-016` | Asset prompts are generated from structured specs (spec_assets.py, spec_anim.py, spec_audio.py) so coverage is auditable; every output gets one row and zero TEMP-ASSET placeholders remain in the final prompt pack. |
| `DEC-017` | Reuse decision: **no existing game-specific runtime code, art or audio**; all Magnet Jam systems/assets are NEW. Shared unity-publishing-pipeline is CONFIGURE/COMPOSE for build/audit/compliance; game-dev-unity-skills is reference only. |
| `DEC-018` | Standard sample count is **9 full level specs** (within 5–10) to cover Tutorial, Easy, Medium, Hard, Expert, Relax, Story and Spectacle types. |

### 16.3 Assumptions snapshot

| ASM | Assumption / value | Status |
|---|---|---|

### 16.4 Open questions snapshot

| OQ | Question | Needed by | Status |
|---|---|---|---|
| `OQ-001` | Is "Magnet Jam — The Invisible Kingdom" clear for trademark/store similarity, and is "Magnet Jam" already used by a notable game? | Before store page / M1 | Open |
| `OQ-002` | Which exact Unity 6 LTS patch and package versions (URP, Input System, Localization, Addressables, Test Framework, TextMeshPro) will be pinned? | M1 start | Open |
| `OQ-003` | What age rating will PEGI/ESRB/IARC actually assign (target PEGI 3 / ESRB E)? | Before store submission | Open |
| `OQ-004` | What are the Gate 4 prototype results with 5 target players? | Before content scale (M2) | Open |
| `OQ-005` | Should Steam Deck, macOS, consoles or mobile follow after v1.0? | After launch / M6 | Deferred |
| `OQ-006` | Can the owner confirm the 6-role team, 12-month timeline and USD 420k budget? | Design review / M1 | Open |
| `OQ-007` | Confirm English-only launch and no voice-over; is any second language required at launch? | M1 | Open |
| `OQ-008` | Confirm price tier and promotional plan (target USD 19.99; no demo in MVP; no paid DLC in year 1). | M3 / before store page | Open |
| `OQ-009` | If any concept art, sprites, SFX or music is produced with generative AI tools, what disclosure and licensing position applies? | Before asset kickoff / M2 | Open |
| `OQ-010` | Which privacy/analytics processor and retention period will be used if opt-in analytics launch, and which regional frameworks apply (GDPR/UK GDPR/CCPA/COPPA)? | M4 / before analytics integration | Open |
| `OQ-011` | Who signs legal/trademark, licence and store-asset review, and what is the sign-off date? | M5 / beta | Open |
| `OQ-012` | Has the Windows release build passed save/fault-injection, 100-run determinism, 30-minute soak, accessibility, ethics re-audit and age-rating checks? | Release candidate | Open |

### 16.5 Risk snapshot

| RSK | Risk | Likelihood | Impact | Owner | Status |
|---|---|---|---|---|---|
| `RSK-001` | Core "relationship flip" is not fun or feels like generic box-pushing. | Med | High | Game designer | Active |
| `RSK-002` | Magnet Grip targeting is ambiguous in busy rooms; players pull the wrong body. | High | High | Game designer / UX | Active |
| `RSK-003` | Kinematic magnetic simulator and chains diverge across devices or create soft-locks. | Med | High | Tech lead | Active |
| `RSK-004` | Tutorial overloads the player with six verbs and fails comprehension. | Med | High | Game designer | Active |
| `RSK-005` | Difficulty spikes in Chapter 3–4 or third pip par values feel unfair. | Med | Med | Level designer | Active |
| `RSK-006` | Magnet Soul behaviours feel random or unpredictable, especially Lark and Nim/Orla. | Med | Med | Game designer / AI dev | Active |
| `RSK-007` | 24 handcrafted rooms + 9 detailed samples take longer than planned. | High | High | Producer | Active |
| `RSK-008` | 2.5D art volume (4 worlds × 4 layers + 5 characters + 113 base assets) slips or looks inconsistent. | High | High | Art director | Active |
| `RSK-009` | Overall scope exceeds small team/budget. | Med | High | Producer / owner | Active |
| `RSK-010` | Save corruption or data loss loses chapter progress/Echoes. | Low | High | Tech lead | Active |
| `RSK-011` | Low-end PC performance drops below 30 FPS or memory exceeds budget. | Med | Med | Tech lead / VFX | Active |
| `RSK-012` | Colour-only polarity or motion/flash causes accessibility failure. | Med | High | Accessibility lead | Active |
| `RSK-013` | Opt-in analytics bug fires before consent or leaks PII. | Low | High | Tech lead / privacy reviewer | Active |
| `RSK-014` | Title/logo conflicts with an existing game or trademark. | Med | Med | Producer / legal | Active |
| `RSK-015` | Generated/commissioned art, SFX or fonts have unclear licence or missing AI disclosure. | Med | Med | Art director / legal | Active |
| `RSK-016` | Platform policy, store asset requirements or age rating change before submission. | Med | Med | Producer | Active |
| `RSK-017` | Third ending feels missable or punitive when one Echo is missing. | Med | Med | Game designer / narrative | Active |
| `RSK-018` | A room is unsolvable, soft-locked or relies on frame-perfect input. | Med | High | Level designer / QA | Active |

### 16.6 Policy snapshot

| POL | Platform | Rule | Conservative value used | Next review |
|---|---|---|---|---|
| `POL-001` | Windows PC / Steam | Supported OS baseline and 64-bit build requirement | Windows 10 22H2 or Windows 11, 64-bit only; DirectX 11-capable GPU; verify current platform policy at build. | 2027-01-15 |
| `POL-002` | Steam store | Capsule/header/library art dimensions and safe areas | Main capsule 616×353; header 460×215; small capsule 231×87; library hero 3840×1240; library logo 1280×720; verify current sizes before export. | 2027-02-01 |
| `POL-003` | Steam store | Screenshot count, format and truthful gameplay requirement | At least 5 real gameplay captures, 1920×1080 PNG/JPG, no misleading UI or fake features; verify current minimum. | 2027-02-01 |
| `POL-004` | Steam store | Trailer/preview video format and content rules | 25-second 1920×1080 30 fps trailer, hook in first 3 seconds, real gameplay + short title cards, no fake urgency; verify whether a trailer is required at submission. | 2027-02-01 |
| `POL-005` | Rating boards | Age-rating questionnaire and descriptors | Target PEGI 3 / ESRB E; no violence, gambling, ads, IAP, UGC or online interaction; submit honest questionnaire; verify current board/portal process. | 2027-02-15 |
| `POL-006` | Steam / privacy | Privacy disclosure, consent and data minimization | No account, no ads, no IAP; analytics opt-in only, PII-free, reject as easy as accept; publish privacy policy URL before store page; verify Steam data disclosure fields. | 2027-01-15 |
| `POL-007` | Steam | Refund policy and honest store copy | No dark patterns; support requests answered honestly; store copy states content and length without guarantees; verify current refund wording. | 2027-02-01 |
| `POL-008` | All storefronts | No guaranteed retention, revenue, addiction or "cure" claims | All copy uses descriptive, non-guaranteed language; no medical/therapeutic claims; review every locale before publishing. | 2027-02-01 |
| `POL-009` | Product accessibility | WCAG 2.2 AA target for UI and web-like information | Contrast ≥4.5:1 normal text, ≥3:1 large/essential; keyboard/gamepad reachable; reduced motion; no flash >3/s; captions; verify latest WCAG 2.2 errata. | 2027-01-15 |
| `POL-010` | Unity | Unity 6 LTS baseline and editor patch currency | Pin one Unity 6 LTS patch at bootstrap; no floating "latest"; record exact patch and packages in BUILD.md; verify LTS support window. | 2027-01-15 |
| `POL-011` | Steam | Steam Cloud optional save sync | Cloud sync behind an interface; local save is source of truth; conflict chooses newer valid save with backup; verify current quota/API before integration. | 2027-01-15 |
| `POL-012` | Children's privacy | COPPA / GDPR-K / family policy considerations | No ads, no IAP, no social features, no personal data collected from any player; analytics off by default; if a child uses analytics, no behavioural targeting; verify regional rules with legal review. | 2027-01-15 |
| `POL-013` | Steam | Accessibility feature disclosures on store page | Only advertise accessibility features that pass tests: remapping, text scale, colourblind shapes, reduced motion, captions, sound-off cues; verify current Steam accessibility fields. | 2027-02-01 |
| `POL-014` | Steam / platform | Generative-AI content disclosure and review | Default to commissioned/human-reviewed assets; if generative tools are used, disclose pre-generated/live-generated content truthfully and complete IP/licence review (OQ-009); verify current Steam AI disclosure policy. | 2027-01-15 |
| `POL-015` | Fonts / open licences | SIL Open Font License 1.1 obligations | Baloo 2 and Atkinson Hyperlegible under OFL 1.1; do not sell fonts alone; include copyright/licence notice; store proofs; verify licence files with downloaded font packages. | 2027-01-15 |
| `POL-016` | EU/UK privacy | GDPR/UK GDPR lawful basis and data-subject rights for opt-in analytics | Consent is the only basis for optional analytics; withdrawal in Settings; no analytics if declined; retention ≤90 days for raw events if enabled; verify with legal before enabling any processor. | 2027-01-15 |

## 17. Traceability summary

`registers/traceability.csv` contains **629 links**; **all 36/36 requirements** are covered; every `test_id` resolves in `test-notes.md`; every referenced requirement/system/component/asset/test field is non-empty. Entity families: `accessibility_req` 25, `ai_behaviour` 4, `analytics_event` 38, `animation` 122, `character` 5, `echo` 48, `ending` 3, `haptic` 8, `level` 48, `mechanic` 6, `music` 14, `object` 19, `requirement` 107, `reward` 24, `screen` 18, `sfx` 68, `story` 64, `unlock` 8. Requirement links cover design, system, component, data/asset and test; entity-family rows cover every screen (18), level (24), Echo (24), story beat (32), ending (3), animation (122), SFX base (68), music cue (14), haptic (8), analytics event (38), accessibility requirement (18), reward moment (24), mechanic, object, character, unlock, AI behaviour, resource and policy. Depth exceeds Standard core-requirement traceability. Validation: `tools/validate_package.py` resolves all links at design stage.

## 18. Deliverable manifest summary

**47 manifest rows**: N/A — reason 2, Written 45. `monetization.md` and `retention.md` are `N/A — reason`; no empty placeholder files were created. Full table in `deliverable-manifest.md`. **Asset pack:** {counts['total_generated']} generated prompts + {counts['fonts']} fonts, missing 0. **Package validation:** `tools/validate_package.py` result recorded in `PROGRESS.md` after final run.

## 19. Final self-check

| Check | Status | Evidence / note |
|---|---|---|
| Output root and repo layout | PASS | `.docs/gameplan/` in `magnet-jam/` repo; existing Laser Escape package untouched; WaterWheelSite repo `WaterWheelSite/magnet-jam` (private) |
| Gate 1 — Understand | PASS (design) | `profile.md`, `module-activation.md`, all 7 registers, manifest, master; hypothesis falsifiable |
| Gate 2 — Reuse audit | PASS | `reuse-register.csv` 24 rows; workspace + WaterWheelSite inspected; no reuse claimed without evidence |
| Gate 3 — Design | PASS (design) | All 21 active modules delivered; 2 N/A with reasons; 18 screens, 24 levels, 9 full samples, 32 story beats, 3 endings, 111 ethics rows PASS, 86 tests, 629 trace links |
| Gate 4 — Prototype result | **HOLD — awaiting prototype test results** | No greybox build/playtest executed; protocol/thresholds in `test-notes.md` §6; `OQ-004` |
| Gate 5 — Production plan & traceability | PASS (design) | `release-legal.md` §2 (MVP, cut list, RACI, milestones, budget), 629 links, 36/36 REQs; validator |
| Gate 6 — Release readiness | **HOLD — verification pending** | Build, tests, determinism, performance/soak, accessibility, save fault injection, ethics re-audit, legal/trademark/rating/store captures pending (`OQ-012`) |
| Every deliverable Written or N/A — reason | PASS | `deliverable-manifest.md` (47 DEL rows: 45 Written, 2 N/A modules; build evidence HOLD separated) |
| Every active module has owning file + acceptance checklist | PASS | `mechanics.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `economy.md`, `simulation.md`, `ai-procedural.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `analytics-privacy.md`, `test-notes.md`, `release-legal.md`, `reward-map.md`, `ethics-audit.md` |
| Asset prompt coverage | PASS — zero missing prompts | 484 generated outputs + 2 source-only fonts; prompt check failures 0; duplicates 0; no TEMP-ASSET in prompts |
| Traceability Standard level met | PASS (design) | 629 links; 36/36 requirements; all test IDs resolve; entity families resolved |
| Registers current | PASS | Requirements 36, ASM 24 Open, DEC 18, OQ 12 (OQ-005 Deferred), RSK 18, POL 16 (live verification pending), ETH 111, ID registry 870 |
| Honest claims / no fabrication | PASS | No build/test/MEASURED result claimed; Gate 4/6 HOLD; policy rows say verify current; licence/license checks pending where not verified |
| One-go checkpoints | PASS | Checkpoints 1–3 completed internally without continue prompts, as user authorized |

### 19.1 Open HOLD items and exact next actions

| # | Action | Owner | Needed by | Related items |
|---|---|---|---|---|
| 1 | Review package; confirm/revise `ASM-001..ASM-024` (preset, Windows PC, premium price, scope, audience, team/budget, tuning constants, analytics opt-in, art pipeline, language). | Product owner / user | Design review / M0 | `ASM-*`, `OQ-006`, `OQ-008` |
| 2 | Resolve title/trademark/IP search and legal/privacy/licence review; confirm age-rating path, AI disclosure, price/demo and English-only scope. | Producer + legal reviewer | M0–M5 | `OQ-001/003/007/008/009/010/011`, `POL-*` |
| 3 | Bootstrap Unity 6 LTS project; pin exact patch/packages; configure Windows profile in `unity-publishing-pipeline`; add `BUILD.md` and ThirdPartyNotices. | Tech lead | M1 start | `OQ-002`, `DEC-017`, `REQ-027/029` |
| 4 | Build the 3-room greybox prototype (`test-notes.md` §6) and run Round 1 with 5 target testers; record Gate 4 outcome; fix/retest if needed. | Game designer + QA | Before content scale | `OQ-004`, `TC-PT-001`, `RSK-001/002/004` |
| 5 | Implement production Unity systems per `technical-plan.md`/`simulation.md`/`ai-procedural.md`; run EditMode/PlayMode tests, 100-run determinism on 2 PC classes, save fault injection. | Gameplay/tools devs | M2–M4 | `TC-SIM-006/007`, `TC-SAVE-001..005`, `REQ-012/027` |
| 6 | Produce/commission assets in `asset-engine.md` batch order; replace all `TEMP-ASSET-*`; review 2.5D consistency, accessibility and licences/AI disclosure. | Art director + audio designer | M3 content freeze | `asset-engine.md`, `TC-AUD-001..006`, `OQ-009` |
| 7 | Run Round 2 with 5–8 testers incl. ≥2 accessibility testers; execute full test suite, 5-resolution/150% text/pseudo-locale, muted and reduced-motion passes, 30-min soak. | QA lead | M4 exit | `TC-PT-002`, `TC-A11Y-001..008`, `TC-PERF-001..004` |
| 8 | Complete store captures/copy/trailer/rating/privacy policy/licences/IP check; re-run Ethics Audit; legal/privacy sign-off; release candidate + CI artifact + review. | Producer + legal + QA | M5–M6 | `OQ-011/012`, `TC-REL-001..003`, `POL-*` |

**Final handoff statement:** The design and implementation plan is complete at Standard depth. Nothing in this package claims a Unity build, test run, playtest result, store approval or legal sign-off exists; Gate 4 is `HOLD — awaiting prototype test results` and Gate 6 is `HOLD — verification pending`. Start with the greybox prototype (action 4) after confirming assumptions and bootstrapping the Unity project.


# Game Profile — Magnet Jam: The Invisible Kingdom

Schema reference: `game-profile.schema.json` (Gameplay Skill v3). Profile version: 1.0. Status: **in design, one-go Standard package** (2026-12-24).

## Identity
- Working title: **Magnet Jam — The Invisible Kingdom**
- Game slug: `magnet-jam`
- One-line concept: A tiny two-pole magnetic creature crosses a shattered floating world, using attraction and repulsion to reconnect places, machines and Magnet Souls — then decides how much closeness is safe.
- Source material: User brief dated 2026-12-24 (`FACT-USER`), expanded by `ASM`/`DEC` design decisions in this package.
- Core theme (`FACT-USER`): "An invisible force connects everything in the world. Sometimes the things you push away are exactly what you need to bring back."
- Profile version: 1.0
- Status: in design

## Experience
- **Player fantasy:** Be Mags, a palm-sized magnetic spark whose two opposite poles can flip a room's relationships in an instant; every machine, bridge and shy creature is part of one invisible web you can learn to tune.
- **Player promise:** Every puzzle is a readable relationship rather than a pile of boxes: switch polarity, watch pull become push, and repair a broken world one honest connection at a time.
- **Core action:** Move and hop through a side-view magnetic room; switch Mags's polarity (Crimson `+` / Azure `−`); hold **Magnet Grip** on one eligible charged body or anchor to pull it closer (opposite poles) or push it away (matching poles), and let the same rule move Mags himself when the target is an anchor.
- **Core rule:** **Opposite polarities attract; matching polarities repel.** Mags's polarity switch flips his relationship to every charged entity at once (loose bodies, anchors, chains, and the passive aura read by Magnet Souls). Inert matter never reacts.
- **Core loop:** Read the room's polarities -> choose a polarity state -> hold Grip to pull/push a body or ride an anchor -> read tether, glyph, sound and motion feedback -> the body docks, the chain shifts, a soul trusts or a gate wakes -> release, re-read the changed relationship, decide the next pull or push -> reach the Resonance Gate.
- **Win condition:** Every required `Goal` in the level is active **and** Mags safely enters the awakened Resonance Gate.
- **Fail condition:** Mags crosses the level's `killY` void boundary or touches a Frayed Arc. There are no lives, timers, damage numbers or score penalties; the level rewinds to the last Resonance Lantern snapshot.
- **Partial success:** Optional Memory Echo collection and the third Resonance pip (par actions, zero rewinds) are tracked separately and never gate completion.
- **Session length (target):** 15–25 minutes (2–4 levels); single level 3–8 minutes (`ASM`); chapter 35–50 minutes (`ASM`); full game 3–4 hours (`ASM`).
- **Intended emotional experience:** Curiosity -> tactile mastery -> "aha" relationship flips -> warmth and relatedness with Magnet Souls -> gentle awe at scale -> a reflective final choice with no villain and no "wrong" ending.
- **Natural stopping point:** Every level ends with a calm Resonance Result screen, autosave and a single Next action; chapter ends return to the Lattice Map with a story card and a clear Continue later. The ending screen offers Replay Final Choice, Memory Journal and Main Menu.

## Classification (axes kept separate)
| Axis | Decision | Label |
|---|---|---|
| Primary experience / genre | Puzzle: relationship-driven physics puzzle adventure | `ASM` (from `FACT-USER`) |
| Secondary genre influences | Narrative adventure, gentle platforming, toy-box physics | `ASM` |
| Session model | Level session | `DEC-002` |
| Content structure | 4 chapters × 6 handcrafted levels = 24 levels; 3 endings | `DEC-002` |
| Dimension | **2.5D**: 3D-rendered sprites on a 2D gameplay plane; layered 2D sets with 3 parallax layers + foreground | `DEC-003` |
| Camera | Side-view, orthographic-style layered perspective with room framing, look-ahead and optional hold-to-frame; no free camera | `DEC-003` |
| Art style and representation | Stylised 3D-rendered sprites + layered 2D hybrid; cozy-industrial, tactile, luminous, handcrafted, hopeful | `DEC-015` |
| Interaction model | Move, hop, polarity switch, held magnet grip, anchor ride, chain manipulation, contextual dialogue/story advance | `ASM` |
| Narrative model | Character-led linear beats with environmental storytelling and one final three-way choice | `ASM` |
| Complexity | Layered: 6 core mechanics, 4 creature behaviours, 24 authored rooms | `ASM` |
| Platform and input | Windows PC (Steam); keyboard + mouse and gamepad; remappable | `ASM-002` |
| Business model | Premium one-time purchase; no ads, IAP, subscriptions or live ops | `ASM-003`, `DEC-010` |
| Production scale | Small team (4–8 people), 12-month target | `ASM-005` |
| Preset | **Standard** | `ASM-001`, `DEC-001` |

Independent axes confirm that 2.5D does not imply 3D gameplay, that side-view does not imply linear story, and that a premium model is a separate choice from the puzzle genre.

## Audience and constraints
- **Intended audience / age band:** Family-friendly, intended **9+**, core target **13–35** cozy-puzzle and narrative-adventure players (`ASM-004`). Reading level: short sentences, max two short lines per story beat; all story is skippable and replayable in the Memory Journal.
- **Age / safety considerations:** No violence, gore, combat, gambling, ads, IAP, chat or user-generated content. Gentle peril only (falling into a cloud-sea void, soft electrical arc rewind). Target PEGI 3 / ESRB E, final rating to verify (`OQ-003`). Children's data minimized: analytics off by default, no behavioural advertising, no external links.
- **Accessibility needs:** Colourblind-safe polarity encoding (Crimson `+` diamond vs Azure `−` bar/hex, plus pattern/icon), reduced-motion mode, 150% text scale, remappable keyboard/gamepad, hold/toggle options for Grip, aim assist, no time pressure, full sound-off visual cues, captions for story and critical cues, high-contrast option, photosensitivity limits.
- **Team / skills (`ASM-005`):** Game designer/product owner, 2 Unity developers (gameplay + tools), 1 art director/2D artist plus contract sprite artist, 1 animator/VFX contributor, part-time audio designer, part-time QA, producer/business owner, legal/privacy reviewer.
- **Time / budget constraints (`ASM-005`, `ASM-023`):** 12 months from prototype to launch, target budget USD 420,000 (salaries, art/audio contracting, QA devices, tools, store fees, legal; verify with vendors). One-go design package produced 2026-12-24; no build or spend authorised by this document alone.
- **Technical constraints:** Windows 10/11 64-bit, Unity 6 LTS + URP 2D renderer, fixed-point deterministic kinematic solver for goal-critical magnetic motion, offline-first, save corruption recovery, no runtime network dependency.
- **Reuse opportunities:** No game-specific Unity code, art, audio or levels exist locally or in WaterWheelSite. Shared `unity-publishing-pipeline` can be `CONFIGURE`/`COMPOSE` for build, contamination audit and compliance gates; `game-dev-unity-skills` is reference-only. All Magnet Jam runtime systems and assets are `NEW` (see `reuse-register.csv`).

## Experience Hypothesis (falsifiable)
> **For** cozy puzzle-adventure players aged 13–35 who enjoy tactile toy-box mechanics and gentle character stories (with younger players 9+ able to play alongside), **Magnet Jam** delivers the feeling of repairing a broken world by flipping magnetic relationships **through** Mags's polarity switch, held Magnet Grip, anchor rides, chain magnetism and passive Aura read by Magnet Souls, **and succeeds if** at least **4 of 5** target playtesters complete the three-room greybox prototype without help, at least **4 of 5** can explain "opposite attracts, matching repels" unprompted, median enjoyment is at least **4/5**, median fairness is at least **4/5**, and at least **4 of 5** say yes to playing more after a 15-minute session.

The outcome is observable in the Gate 4 protocol in `test-notes.md` §6 (5 target players; metrics recorded without personal data). It is an `ASM` hypothesis, not a claim.

## Needs served and rationale (summary; full psych rationale lives in owning modules)
- **Competence (primary):** each level teaches one relationship and gives a legible cause -> effect -> mastery arc. Self-determination / flow (Research/Heuristic).
- **Curiosity (primary):** polarity flips reveal hidden linkages; the Lattice mystery is planted and recalled across chapters. Information-gap and narrative transportation (Limited/Heuristic).
- **Relatedness (primary):** Magnet Souls depend on Mags's steady presence, not on being yanked; reunions are spatial puzzles. Self-determination relatedness (Research) with story warmth (Limited).
- **Autonomy (secondary):** the final choice is real; the third way is earned by optional exploration, never purchased. Self-determination autonomy (Research).
- **Calm (secondary):** no timers, ads, lives or fail pressure; rewind is respectful and quick.
- **Needs intentionally not targeted:** competition, social status, fear of missing out, monetisation pressure, grind, variable-reward compulsion.
- **Why players choose it:** a tactile "flip the whole room" puzzle hook plus a warm cast and a world that visibly re-threads as they play.
- **Thank You Test sentence:** "I am glad I played: the puzzles made me feel clever rather than rushed, the characters were kind without being sugary, and I can stop at any level without feeling I owe the game more time or money."

## Risks and unknowns
- **The one thing that must be fun:** the **relationship flip** — switching polarity and watching pull become push (or push become pull) in a readable, satisfying, solving way. If that is not fun, no amount of story or art rescues the game.
- **Largest design risk:** Magnet Grip targeting and polarity state may feel fiddly or out of the player's control when many bodies share a screen (`RSK-001`, `RSK-002`).
- **Largest technical risk:** stable, deterministic goal-critical physics and chain movement across devices while keeping the motion feeling fluid and magnetic (`RSK-003`).
- **Largest production risks:** 24 handcrafted rooms plus 4 world layer sets and full creature animation are a lot for a small team (`RSK-007`, `RSK-008`, `RSK-009`).
- **Assumptions (`ASM`):** 24 open assumptions in `registers/assumptions.md` (preset, platform, premium model, scope, tuning constants, audience, team, language, analytics, art pipeline, budgets).
- **Open questions (`OQ`):** 12 in `registers/open-questions.md`; none blocks design completion, several block build/submission (trademark, exact Unity patch, age rating, prototype evidence, legal/privacy review).

## Smallest prototype
- **What it tests:** the relationship flip, Grip targeting clarity, one anchor ride, one 3-node chain, one paired-soul room, win/rewind/pause/save, and placeholder readability. It is a greybox Windows PC build with `TEMP-ASSET` coloured blocks and polarity glyphs.
- **Prototype content:** 3 rooms — `LVL-01-01` (move/switch/pull), a condensed `LVL-01-04` (anchor ride + repel leap), and a condensed `LVL-02-04` (Nim & Orla pair + two-step polarity care); full core verbs are present except Sleeper and city-core content, which are vertical-slice scope.
- **Success criteria:** the Gate 4 pass test in `references/quality-gates-and-validation.md`: 5 target players; ≥4/5 understand the goal unaided; ≥4/5 want to play more; median enjoyment ≥4/5; median perceived fairness ≥4/5; zero crashes and zero P0 blockers; plus an internal target that ≥4/5 can state the polarity rule unprompted.
- **Test method:** moderated 15-minute one-player sessions, think-aloud, observation notes without personal data, recorded build hash and date; 2-day build window; if a threshold fails, record a design fix and retest with 3 new/returning testers (`test-notes.md` §6). No prototype has been built or run at the time of this design package — Gate 4 is `HOLD`.

## Feasibility and scope statement
The concept is feasible for a small team if scope is protected: 4 chapters × 6 rooms, six core mechanics, four soul behaviours and one final choice with three endings. The package deliberately excludes combat, multiplayer, procedural levels, voice-over, ads, IAP, live events, mobile/console and post-launch seasons from v1.0. A scope change requires a Decision Log entry and a re-check of affected requirements, tests and asset counts.

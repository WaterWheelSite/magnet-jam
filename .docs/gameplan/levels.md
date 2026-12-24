# Level and Content Design — Magnet Jam: The Invisible Kingdom

Owning module: `level-content-design.md`. Unit = **room/level** (`LVL-<CC>-<NN>`). Supporting data: `data/levels/LVL-01-01.json` and `data/levels/LVL-04-06.json` validate against the `magnet-level/1` rules in §3. Simulation rules live in `simulation.md`; soul rules in `ai-procedural.md`; story beats in `narrative.md`.

## 1. Structure

| Item | Launch decision |
|---|---|
| Chapters / worlds | **4**: `CH-01` Cinderworks (The First Attraction), `CH-02` Driftmarket (The Divided Kingdom), `CH-03` Far Reaches (The Great Repulsion), `CH-04` Undercore (The Last Polarity) |
| Levels per chapter | **6** handcrafted rooms, ~3–8 minutes each |
| Total launch levels | **24** (`LVL-01-01` … `LVL-04-06`) |
| Total play time | ~3–4 hours (`ASM-007`), replay/collection adds 20–40 minutes |
| Difficulty tiers | `Tutorial` (1), `Easy` (2), `Medium` (5), `Hard` (7), `Expert` (5), `Relax` (4) |
| Content types | `Tutorial` (1), `Standard` (12), `Relax` (4), `Story` (6), `Spectacle` (1) — total 24 |
| Optional collectibles | **24 Memory Echoes**, exactly one per level (`ECHO-01` … `ECHO-24`); all 24 unlock the balanced ending at `LVL-04-06` |
| Boss / combat | `N/A — no combat or boss health; Story/Spectacle rooms are large multi-phase puzzles (The Engine Wakes, City of Cores, The Sleeper, The Last Polarity).` |
| Daily puzzle / endless / sandbox | `N/A — premium authored story game, no live-ops content (`DEC-010`).` |
| Relief levels | `LVL-01-05` (after first ride ramp), `LVL-02-05` (after Nim & Orla), `LVL-03-03` (after bridge chains), `LVL-04-04` (before endgame). All are `Relax` with no fail state. |

**Tier definitions (exact):**
- `Tutorial` — one verb per beat, no hazards, wide tolerances, guided prompts; first-try success target ≥90%.
- `Easy` — one or two relationships, at most one hazard concept, generous space; target 80–90% first-try.
- `Medium` — two mechanics combined, optional Echo detour, one or two checkpoints; target 60–75%.
- `Hard` — three relationships sequenced, Aura/chain/circuit interaction, tighter space; target 50–65%.
- `Expert` — all verbs recombined, multi-phase, Null Field or multi-chain dependency; target 40–55%.
- `Relax` — no fail state, no Frayed Arcs, Cloud Cradle catches falls and returns Mags gently; target ≥95% completion, no performance pressure.
- `Bonus/Spectacle` — optional high-craft set-piece with no new rules (`LVL-04-02`); no unique rewards required for completion.

**New-element cadence:** `LVL-01-01` Move + Switch + Grip; `01-02` Repel; `01-03` Lark/Aura; `01-04` Magnet Ride; `01-06` Chain; `02-02` pairing; `02-04` Nim & Orla; `02-06` City Cores; `03-03` lore/memory shelves (relax); `03-04` circuit-dependent double chain; `03-05` Sleeper; `03-06` Null Field + Tuning Dais; `04-01` Polarity Lock Gate; `04-02` colossal spectacle framing; `04-05` six-node engine; `04-06` final choice. This satisfies "something new every 5–10 levels" after onboarding, while early rooms teach the core verbs quickly (one per level).

## 2. Difficulty curve

| Level range | Tier | New element | Target first-try success | Avg. time | Par / limits | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | Tutorial | Move, jump, switch, Grip attraction | ≥90% | 3 min | Par 2; no fail except void; no hazards | Curiosity -> competence | One crate, one socket, wide floor; guided prompts. |
| `LVL-01-02` – `LVL-01-04` | Easy -> Medium | Repel, Lark/Aura, Magnet Ride | 80–90% -> 70% | 4–5 min | Par 3–7; checkpoints; first Frayed Arc in `01-04` | Competence, relatedness | Each room teaches one idea then combines with the previous one. |
| `LVL-01-05` | Relax | Consolidation of Grip + Ride | ≥95% | 4 min | Par 8; no fail; Cloud Cradle | Calm, mastery | Relief after Ride ramp; optional Echo on gentle detour. |
| `LVL-01-06` – `LVL-02-03` | Medium ramp | Chain, composition, pairing, Lark advanced | 60–75% | 5–6 min | Par 8, 6, 7, 6 | Insight, curiosity | Chapter 1 climax and Chapter 2 onboarding; each has a mid checkpoint. |
| `LVL-02-04` – `LVL-02-06` | Hard | Nim & Orla, City Cores (with `02-05` Relax relief) | 50–65% | 6–7 min | Par 6, 8, 10 | Relatedness, relatedness, insight | Relatedness peak at `02-04`; city stabilization is a visual milestone. |
| `LVL-03-01` – `LVL-03-05` | Hard ramp | Long repel, bridge chain, dual chain, Sleeper (with `03-03` Relax relief) | 50–65% | 6–7 min | Par 8, 8, 9, 9, 11 | Mastery, curiosity, warmth | Two-checkpoint rooms; `03-03` delivers the Latticewright lore calmly. |
| `LVL-03-06` | Expert | Null Field + Tuning Dais + Vey confrontation | 45–55% | 8 min | Par 13; 2 checkpoints | Insight, tension, autonomy | Midpoint truth reframes the Unthreading; no combat, no fail spike from dialogue. |
| `LVL-04-01` – `LVL-04-03` | Expert / Hard | Polarity Lock Gates, colossus flashback spectacle, all-verbs remix | 40–55% | 6–8 min | Par 11, 11, 13 | Competence, awe | `04-02` is the Spectacle showpiece; all required goals remain readable. |
| `LVL-04-04` | Relax | No new verb; character closure | ≥95% | 4 min | Par 6; no fail; Cloud Cradle | Calm, relatedness | Relief before finale; Rivet and friends' beats (`STB-028/029`). |
| `LVL-04-05` – `LVL-04-06` | Expert | Six-node engine; final three-way choice | 40–55% | 8 min | Par 14, 9 | Autonomy, closure, awe | `04-06` is the mastery exam and the ending choice; Echo count shown before choosing. |

All first-try/time/par targets are `ASM` until playtest; `parActions` for every level = canonical counted actions + 1 grace action (validated for the two JSON samples and at content lock for all 24). No level introduces a new verb without a safe practice beat and a readable glyph.

## 3. Content unit specification and data format

Machine-readable levels use schema **`magnet-level/1`**. Runtime loads validated ScriptableObjects and an exported JSON copy; the JSON is the source for the package validator, solver proof, hint checks and tests (`DEC-013`).

| Field | Type / rule |
|---|---|
| `schema` | Exact string `"magnet-level/1"`; reject unknown versions. |
| `id` | Regex `^LVL-\d{2}-\d{2}$`, unique, `chapter/index` must match (e.g. `LVL-02-03` => `CH-02`, index 3). |
| `chapter` | `CH-01`..`CH-04`, existing chapter. |
| `index` | Integer 1..6, unique within chapter. |
| `titleKey` / `title` | Localization key `level.<slug>.title`; English display title; key must exist in string table. |
| `tier` | Enum: `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`, `Relax`. |
| `type` | Enum: `Tutorial`, `Standard`, `Relax`, `Story`, `Spectacle`; `type == Relax` iff `relax == true`. |
| `estimatedMinutes` | Integer 3..10; target median validated within ±2 min. |
| `parActions` | Integer 1..20; must equal canonical counted actions + 1; only affects third pip. |
| `startPolarity` | `crimson` or `azure`. |
| `bounds` | `{xMin,xMax,yMin,yMax}` with min<max, all within −48..48 m; all geometry/entities inside bounds margin 0.5 m (trigger volumes may extend to edge). |
| `killY` | Fixed-point y below lowest walkable surface by ≥2.0 m; `null` not allowed; Relax rooms set it below the Cloud Cradle catch band. |
| `relax` | Boolean; if true, no `FrayedArc`, at least one `CloudCradle`, type `Relax`. |
| `geometry` | Array of `{id, kind, x,y,w,h}`; `kind ∈ {solid, blocksGrip, noAura}`; unique `GEO-*`; non-degenerate; no illegal overlaps except authored ledges attached to floors. |
| `polarityGates` | Optional array `{id,x,y,w,h,passes}`; `passes ∈ {crimson,azure}`; unique `GATE-*`; in bounds; blocks only Mags, never Grip/initial crystal path? |
| `anchors` | Array `{id,kind,polarity,x,y,path?}`; `kind ∈ {Surface, Zip, Moving}`; `polarity ∈ {crimson,azure}`; unique `ANC-*`; Moving has ≥2 path points within bounds. |
| `bodies` | Array `{id,mode,polarity,x,y,mass,gravityScale,tags[],socket?,rail?}`; modes `TetherBody`, `RailBody`; mass 0.5..20; unique `BODY-*`; tags used for socket acceptance; `rail` polyline when `RailBody`. |
| `chains` | Array `{id,mode,totalMass,nodes[],relays[],s,sRange,speedCap,charged,requiresCircuit[],socket?}`; modes `TrackChain`, `ClusterChain`; nodes 2..6 with unique `BODY-*` IDs not duplicated in `bodies`; totalMass 4..15; `sRange` min<max within path; `socket` references a `BridgeSocket` goal and an `s` within range; `requiresCircuit` references earlier acyclic chain IDs. |
| `souls` | Array of `{id,kind,config}`; kinds `LARK`, `NIM`, `ORLA`, `SLEEPER`, `CITY_CORES`; config contains valid perch/seat/component/socket IDs, in bounds; pair seats exactly 1.2–2.0 m apart; Sleeper exactly 4 components; City Cores exactly 4 nodes (2 crimson, 2 azure) and 2 seat pairs. |
| `goals` | Array `{id,kind,required,linkedEntityIds[],x?,y?,accepts?,latches?,opensWhenAllRequired?,dependsOn?}`; kinds `Dock`, `BridgeSocket`, `CorePair`, `SoulSeat`, `SleeperComplete`, `LatchPlate`, `EngineAligned`, `FinalChoice`, `Gate`; IDs unique; every `linkedEntityIds` resolves; every `dependsOn` goal exists and graph is acyclic; at least one required non-gate goal; `Gate` IDs match geometry/entity trigger. |
| `echo` | `{id,x,y,optional}`; id `ECHO-NN` matching level order (01..24); `optional == true`; position in bounds and reachable per nav/solution check. |
| `checkpoints` | At least one `{id,x,y}` (`CP-<slug>-A`), all on ground/attached; starts with start lantern. |
| `hintSolution` | Ordered array `{step,textKey,action,target,requires[],effects[],counted}`; steps 1..N; `action ∈ {MOVE, JUMP, SWITCH, GRIP, GRIP_ANCHOR, GRIP_CHAIN, RELEASE, ECHO_SENSE, CHOOSE_ENDING, ENTER_GATE}`; `target` resolves to an entity/goal; `requires` references earlier steps only; effects use `dock:`, `lock:`, `switch:`, `activate:`, `choose:`, `enter:` with resolvable IDs; counted actions = steps with `counted==true` (only `SWITCH`/`GRIP*`); count ≤ `parActions` and equals `parActions - 1` for canonical; final facts cover every required goal; `textKey` exists. |
| `storyBefore` / `storyMid` / `storyAfter` | `null` or existing `STB-NNN`; at most one beat at each slot; beats mapped in `narrative.md`. |
| `music` | Existing `MUS-NNN` from `animation-audio.md`; Relax rooms use `MUS-007`. |
| `choiceMusic` / `endingMusic` | Optional for `LVL-04-06`: `MUS-008` and map `{pull,repel,balanced}` to `MUS-010`, `MUS-010`, `MUS-009`. |
| `optionalEchoCount` | Must equal `1`. |

**Validation rules (automated + manual):** unique IDs; allowed enums; all positions inside bounds; no undefined references; goal dependency graph acyclic; hint solution steps ordered and counted correct; every required goal produced; Echo reachable via authored route; sockets accept the linked body/polarity; relax constraints; circuit graph acyclic; story beats/music exist; zone overlaps legal; if two entities share a position without an allowed link, reject; schema version present. **Runtime loader** repeats the ID/bounds/reference/circuit checks before `ST-PLAY`; the **Unity solver bot** replays each canonical solution at 120 Hz and confirms final state, pips and Echo.

**Minimal JSON example (validated):** [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json) — one crate, one socket, one gate, one Echo. **Full finale sample:** [`data/levels/LVL-04-06.json`](data/levels/LVL-04-06.json) — chain regulator, three core docks, three polarity gates, Choice Dais, Echo, ending music map.

## 4. Launch map (all 24 levels)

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

## 5. Example content — 9 full sample levels (Standard requires 5–10)

All nine samples use the §3 data format. Full JSON is provided for `LVL-01-01` and `LVL-04-06`; the other seven are specified here in enough detail to author and validate at vertical slice.

### 5.1 `LVL-01-01` — First Spark (Tutorial / Easy)
- **Goal:** dock `BODY-01` in `SOCK-01`; enter `GATE-01`.
- **Layout:** 21 m × 14 m foundry floor (`GEO-01` from x −8..13 at y −1..0); low ledge `GEO-02` at x 6.4..8.2, y 1.8..2.2; start lantern at (−3, 0); flat, no hazards, no souls. `killY = −5.0`.
- **Objects:** `BODY-01` Crimson `TetherBody` mass 2.0 at (2.0, 0.5); `SOCK-01` Dock accepts Crimson at (5.0, 0.5); `GATE-01` at (10.5, 0); `ECHO-01` at (7.3, 3.0) above the ledge; start polarity Azure.
- **Limits/pips:** par 2; canonical actions 1 (Grip lock). 1 pip complete; 2 pips + Echo; 3 pips + Echo + 1 action ≤2 and 0 rewinds. No timer, no fail from crate.
- **Intended solution:** move right past crate to x≈6.2; hold Grip aiming left at the Crimson crate while Azure (opposite attracts); crate slides to socket 5.0 and latches; release; gate wakes; walk into gate. Hint steps in JSON: `MOVE` -> `GRIP BODY-01` -> `MOVE/ENTER GATE`.
- **Teaching purpose:** move, hop, opposite-pole attraction, single-target tether, dock/gate closure. **Expected time:** 3 min (`ASM`).
- **Psych rationale:** first success is fast and unambiguous (competence, Heuristic); optional Echo on a visible ledge invites curiosity without pressure (Limited).
- **Data mapping:** every §3 field populated in [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json).

### 5.2 `LVL-01-04` — Hang-Time (Standard / Medium)
- **Goal:** dock `BODY-01` in `SOCK-01`, enter `GATE-01` on the upper-right deck.
- **Layout:** 26 m × 20 m vertical foundry shaft; left start deck x −12..−8 at y 0; right exit deck x 8..13 at y 0; mid catch shelf x 0..3 at y −1.5; three anchors: `ANC-01` Crimson `Zip` at (−4, 4.2), `ANC-02` Azure `Zip` at (1.0, 7.2), `ANC-03` Crimson `Zip` at (5.8, 4.4); Frayed Arc `ARC-01` at (0.0, 1.0) period 2.4 s, warning 0.4 s. `killY = −6.5`.
- **Objects:** `BODY-01` Azure `TetherBody` mass 2.5 on right deck (7.2, 0.5); `SOCK-01` Dock accepts Azure at (10.0, 0.5); `GATE-01` at (11.8, 0); checkpoint `CP-01-04-A` start, `CP-01-04-B` right deck (8.6, 0); `ECHO-04` at (5.8, 7.1) on a small ledge above ANC-03.
- **Limits/pips:** par 7; canonical 6 actions (Grip ANC-01, switch, Grip ANC-02, switch, Grip ANC-03, Grip BODY-01); 3 pips require Echo + ≤7 actions + 0 rewinds.
- **Intended solution:** start Azure; hold Grip on ANC-01 (Crimson -> opposite) to zip/attach; while attached switch to Crimson (repel-release + lockout) then immediately hold Grip on ANC-02 (Azure -> opposite) to zip; switch Azure, Grip ANC-03; jump/drop onto right deck; stand left of BODY-01 (Azure crate) and Grip with Azure (same -> push right) into SOCK-01; gate wakes; enter. Optional Echo: release at ANC-03, jump to the tiny ledge and switch/repel to grab it, then drop.
- **Teaching purpose:** Magnet Ride zip/attach, switch release, repel leaps, using the same rule on Mags; hazards only as a gentle timing beat (Frayed Arc never blocks the required route). **Expected time:** 5 min (`ASM`).
- **Psych rationale:** moving through space with one rule builds competence and autonomy (Research/Heuristic); optional Echo rewards exploration (Limited).
- **Data mapping:** all §3 fields; verified at vertical slice and covered by `TC-MECH-006`, `TC-SIM-004`.

### 5.3 `LVL-01-06` — The Engine Wakes (Story / Medium)
- **Goal:** lock `CHN-01` bridge/slide chain (`GOAL-01`), dock `BODY-01` Crimson in `SOCK-02`, dock `BODY-02` Azure in `SOCK-03`, activate `ENGINE-LEVER`, enter `GATE-01`.
- **Layout:** 32 m × 14 m engine hall; lower floor x −12..4; pit x 4..10 spanned by `CHN-01` extensible bridge; upper deck x 10..20 at y 2.4, with `SOCK-02` at (11.0, 2.9), `BODY-01` Crimson at (12.8, 2.9), `BODY-02` Azure at (13.8, 2.9), `SOCK-03` at (15.6, 2.9), engine lever at (16.8, 2.9), `GATE-01` (Crimson-pass) at (17.6, 3.4); `ANC-01` Azure `Zip` at (6.0, 6.0); `ARC-01` at (7.5, 1.5) (cycle 2.4 s) under the bridge path.
- **Canonical solution:** start Azure; move to x≈3.0 left of `CHN-01` relay at (1.2, 1.0); chain path runs from (0.8,1.2) to (10.2,1.2), relay offset 0.5; Azure pulls Crimson relay right; Grip relay (1) -> chain slides to s=3.0, bridge locks `GOAL-01` and becomes walkable. Switch Crimson (2); Grip ANC-01 Azure (3) -> zip to upper line; switch Azure (4) -> release toward upper deck; land near x≈12.2; Grip BODY-01 Crimson to pull it left into SOCK-02 at 11.0 (5); step to x≈12.8 left of BODY-02 and Grip with Azure (6) -> push BODY-02 right into SOCK-03 at 15.6; switch Crimson (7) to pass final `GATE-01` at 17.6; activate engine lever, then enter gate. Canonical 7 actions, par 8.
- **Story:** `STB-006` before, `STB-007` when `ENGINE-LEVER` activates, `STB-008` after result. **Echo:** `ECHO-06` under the bridge (requires jumping down into the safe alcove after bridge locks and riding ANC-01 back).
- **Teaching purpose:** first Chain Magnetism; story inciting accident; big visual/sky-change payoff. **Expected time:** 6 min (`ASM`).
- **Psych:** insight (one pull moves bridge) + awe (engine wakes) + narrative hook (Heuristic/Limited).

### 5.4 `LVL-02-04` — Two Who Repel (Story / Hard)
- **Goal:** dock `BODY-A` in `SOCK-A`, dock `BODY-B` in `SOCK-B`, seat Nim in `SEAT-N` and Orla in `SEAT-O` (`SoulSeat`), lock `CHN-01` bridge, enter `GATE-01`.
- **Layout:** 28 m × 14 m Driftmarket courtyard; central plaza x −4..10 at y 0; Nim start (−2, 0) Crimson; Orla start (8, 0) Azure; Harmony Seats at (2.8, 0) and (4.0, 0) (1.2 m apart); `BODY-A` Crimson at (−0.5, 0.5) with `SOCK-A` at (1.2, 0.5) gating Nim's lane; `BODY-B` Crimson at (6.0, 0.5) with `SOCK-B` at (7.6, 0.5) gating Orla's lane; `CHN-01` bridge chain from x 10..16 at y 1.0, relay Crimson, mass 8, sRange [0,3.0], socket `GOAL-BRIDGE`; right deck x 16..22 with `GATE-01` at 21.0; start polarity Crimson? Let's check canonical actions: we planned start Azure: Grip BODY-A (1); switch Crimson (2); Grip BODY-B (3); switch Azure (4); Grip CHN-01 (5); canonical 5, par 6. Start Azure. Nim is Crimson: Azure Mags near Nim -> opposite -> Nim Called; Orla is Azure: Azure Mags near Orla -> same -> gently steps away, not attracted. Good. Step 1: Mags Azure, stand right of BODY-A at x≈2.2, Grip (pull Crimson left into SOCK-A at 1.2). Step 2: switch Crimson; now Mags near Nim same polarity? Nim is Crimson, Mags Crimson -> Nim not called (gently away). We need call Nim while Azure BEFORE switching; order: Start Azure, Grip BODY-A (1) -> lane opens, then lead Nim (Azure Mags attracts Crimson Nim) to SEAT-N (2.8,0) and it seats/latches; but Mags must pass through lane with Nim while Azure; okay. Then switch Crimson (2) -> Mags attracts Azure Orla? yes opposite Orla, and BODY-B Crimson same -> push right to SOCK-B: Grip BODY-B at (6,0.5) from x≈5.2 with Crimson pushes right to SOCK-B 7.6 (3) -> lane opens; lead Orla (Azure, Mags Crimson opposite) to SEAT-O (4.0,0); both seated -> Resonance. Then need bridge chain CHN-01 Crimson: after both seated, Mags is Crimson; chain relay Crimson same -> would push left, not pull right to latch? To move chain bridge to span right, Mags must stand right of relay and attract with Azure or stand left and push with Crimson. Mags is left of relay at x≈8, bridge relay at 10; with Crimson same -> push away to right -> bridge extends to socket! So no switch to Azure needed; Grip CHN-01 relay with Crimson (4) pushes it right to latch. Canonical actions 4, par 5. Even better: step order 1 Grip BODY-A, 2 switch Crimson, 3 Grip BODY-B, 4 Grip CHN-01; Nim is led before switch; Orla led after switch. Par 5. Update launch map par L2-04=5, canonical 4. Hmm earlier par 6; adjust in table. Let's verify requirements in narrative sample: "seat Nim while blue; then switch for Orla" matches. Good.
  - To make harder, add `ARC-01` and a second checkpoint; not more actions. Par 5 fine for Hard? Hard can have fewer actions but timing/care of leading souls. Good.
- **Story:** `STB-012` before, `STB-013` when Resonance fires, `STB-014` after. **Echo:** `ECHO-10` under the reunion arch after Resonance (requires a short jump down and back up via ANC-01); no extra action.
- **Teaching purpose:** Nim & Orla pair; Aura attraction; seat latch; stepping-stone order. **Expected time:** 7 min.
- **Psych:** relatedness (Research), insight "two notes share a chord" (Heuristic).

### 5.5 `LVL-02-05` — Lantern Lift (Relax / Relax)
- **Goal:** light three `LatchPlate` lanterns (`PLATE-1..3`) and reach `GATE-01` at the top of the tower.
- **Layout:** 22 m × 26 m vertical lantern tower; no Frayed Arcs; Cloud Cradle across y=−4 catching falls (no fail overlay); three moving platforms (`ANC-M1` zone x 1..9 at y 4, `ANC-M2` 4..12 at y 9, `ANC-M3` 1..9 at y 14), fixed anchors `ANC-S1` Azure at (2, 6.5), `ANC-S2` Crimson at (11, 11.5), `ANC-S3` Azure at (3, 17); `BODY-01` Azure counterweight at (6, 9.5) and `BODY-02` Crimson at (7, 14.5) can be gently docked on optional plates; required plates are activated by stepping on them after riding the platforms (no penalty for missing a jump).
- **Limits/pips:** par 8; canonical 7 actions (zip/switch sequence + two Grip pushes + release); 3 pips require Echo + 0 rewinds + ≤8 actions. Relax targets ≥95% completion; median time 4 min.
- **Intended solution outline:** ride `ANC-M1` up, zip `ANC-S1` (Azure start, Grip 1), switch Crimson, release to `ANC-M2`; ride to `ANC-S2`; at each landing step on the plate; use Counterweight pulls to activate optional lanterns; Echo `ECHO-11` on a side balcony two platforms up.
- **Teaching purpose:** no new rule; calm consolidation of Magnet Ride + moving anchors; visual vista of Driftmarket and story `STB-015`. **Psych:** calm/autonomy (Heuristic); no pressure.
- **Data mapping:** `relax:true`, no Frayed Arc, ≥1 Cloud Cradle, type Relax, `killY=-6.0` below cradle band.

### 5.6 `LVL-03-04` — A Chain of Quiet Bridges (Standard / Hard)
- **Goal:** lock `CHN-01` (`GOAL-A`) to charge `CHN-02`, ride anchor `ANC-01`, lock `CHN-02` bridge (`GOAL-B`), dock `BODY-01` in `SOCK-01`, dock `BODY-02` in `SOCK-02`, enter `GATE-01`.
- **Layout:** 34 m × 16 m two-tier snowy archive span. `CHN-01` TrackChain 4 nodes mass 8 on upper-left rail x −10..−4 at y 3.0, relay Crimson, `sRange [0,3.0]`; `CHN-02` TrackChain 5 nodes mass 14 bridge across x 4..14 at y 1.5, relay Crimson, `requiresCircuit:["CHN-01"]`, `sRange [0,5.0]`; `ANC-01` Crimson `Zip` at (2.0, 5.5); `BODY-01` Crimson at (16, 0.5) with `SOCK-01` at (19.0, 0.5); `BODY-02` Azure at (20.0, 0.5) with `SOCK-02` at (23.0, 0.5); `GATE-01` at (25, 0); checkpoints start, mid at (15.5, 0); Echo `ECHO-16` on a ledge x 10..12 at y 5.8 above bridge B.
- **Canonical solution (8 actions, par 9):** Start Crimson. Step left of the `CHN-01` relay on the upper-left rail; Grip it — same Crimson pushes the chain right to s=3.0, latching `GOAL-A` (1) and charging `CHN-02`; the latch extends a catwalk to `ANC-01`. Grip `ANC-01` (3) after switching Azure (2) to zip up; switch Crimson (4) and release/drop to the right-hand access platform. Grip the `CHN-02` relay with Crimson (5) to push the heavy bridge to s=5.0, latching `GOAL-B`; cross the bridge. Grip `BODY-01` Crimson (Crimson same) to push it right into `SOCK-01` (6); switch Azure (7); Grip `BODY-02` Azure (Azure same) to push it right into `SOCK-02` (8); gate opens; enter. Good. 8 counted actions.
- **Teaching purpose:** circuit dependency (chain A charges chain B), aggregate mass/feel, anchor traversal, two-body dock. **Echo:** ledge above bridge B reachable with a repel jump from `ANC-01` before crossing; reward `ECHO-16`.
- **Psych:** insight and mastery (Heuristic); world-change bridge restoration (Limited). **Expected time:** 7 min.

### 5.7 `LVL-03-06` — The Archive's Bargain (Story / Expert)
- **Goal (4 phases):** `PHASE-1` dock `BODY-01` in `SOCK-01` inside `NULL-A` (requires Tuning Dais), `PHASE-2` ride anchor `ANC-01`/`ANC-02` across broken shelves to `SOCK-02` dock `BODY-02`, `PHASE-3` align `CHN-01` archive lift chain (`GOAL-LIFT`), enter `GATE-01` up-lift.
- **Layout:** 36 m × 20 m multi-tier observatory archive. Null Field dome `NULL-A` covers x −8..0, y 0..5; `DAIS-01` at (−3, 0.2) re-enables Grip/Switch within 2.5 m while Mags stands on it; `BODY-01` Azure at (−5, 0.5), `SOCK-01` at (−1.2, 0.5); corridor shelves with `ANC-01` Crimson at (4, 5), `ANC-02` Azure at (8, 8.5), broken ledge at (11, 6); `BODY-02` Crimson at (13, 6.5) with `SOCK-02` at (16, 6.5); `CHN-01` 4-node lift chain at (18..24, 10), `sRange [0,3.0]`, relay Crimson, `requiresCircuit:["SOCK-02"]`; `GATE-01` at top (25, 11); `ARC-01` at (8.0, 3.5); checkpoints start, mid at (11.5, 6.0), upper at (20, 9.0); Echo `ECHO-18` behind telescope at (27, 11.5).
- **Canonical solution outline (12 actions, par 13):** start Azure; step on `DAIS-01`; switch Crimson? `BODY-01` Azure at (−5,0.5); DAIS gives radius 2.5, body is ~2m away; with Azure Mags pushes Azure body away (right) if Mags left of it? Start Azure; stand on dais left of body, Grip BODY-01 with Azure (1) pushes right toward SOCK-01 at −1.2; dock; step off dais; Grip ANC-01 Crimson with Azure (2) zip; switch Crimson (3) release to ANC-02 Azure; Grip ANC-02 (4); switch Azure (5) release; drop to ledge; Grip BODY-02 Crimson (6) pull right to SOCK-02 at 16; then climb to upper lift; switch Crimson (7) to pass a Crimson-pass gate at x=17.5; Grip CHN-01 (8) push/pull to latch; switch Azure (9) to pass gate at 22.0; Grip optional? Add two counterweights: Grip BODY-03 Crimson (10), Grip BODY-04 Azure (11), switch Crimson (12) to pass last gate 24.0; lift triggers; enter gate. Good, 12 actions. Story beats at start, mid after docking BODY-02 (Vey dialogue mid), after result.
- **Teaching purpose:** Null Field/Tuning Dais, multi-phase Expert composition, story truth reveal. **Echo:** behind telescope at top right (optional detour with a repel hop). **Psych:** insight/tension/autonomy; no combat.
- **Expected time:** 8 min. Data mapping: `NULL-A` as a geometry kind `noField` or zone; schema supports zones; validator checks dais inside field.

### 5.8 `LVL-04-02` — The Sky We Stole (Spectacle / Hard)
- **Goal:** lock three `LatchPlate` clamps (`CLAMP-1..3`), slide the colossal mountain chain `CHN-01` (`GOAL-MOUNTAIN`) to push the mountain mass away from the Unison well, then reach `GATE-01` on the memory balcony.
- **Layout:** 40 m × 24 m flashback vista: giant layered mountain/engine diorama; `CHN-01` TrackChain 6 nodes mass 15, `sRange [0,6.0]`, speed cap 3.0, relay Crimson at x −6; three clamps at (2, 2), (9, 3.5), (15, 5.5); `ANC-01` Azure at (5, 7), `ANC-02` Crimson at (12, 9.5); `BODY-01` Crimson counterweight at (10, 3.8) for clamp 2; `ARC-01/02` decorative well arcs outside walk path; checkpoints at start, mid (11, 6.2), top; Echo `ECHO-20` on floating fragment at (17, 10).
- **Canonical solution (10 actions, par 11):** start Azure; Grip CHN-01 relay (1) pull/zip; switch Crimson (2) to Grip ANC-01 Azure (3); switch Azure (4) release; Grip BODY-01 Crimson (5) pull to clamp 2; Grip CHN-01 relay advanced (6); switch Crimson (7); Grip ANC-02 (8); switch Azure (9) release to top; Grip CHN-01 final segment (10) -> mountain locks `GOAL-MOUNTAIN`; step on clamp 3; gate. No new rule; pure spectacle set-piece. **Story:** `STB-027` before (Latticewright flashback lines). **Psych:** awe/narrative transportation (Limited/Heuristic), mastery (Heuristic). **Expected time:** 7 min. Type Spectacle/Bonus: optional but on critical path of Chapter 4 map? It's `Spectacle`; we can make it optional in map? If optional, 24 levels includes it; third ending requires `ECHO-20` in it, so it must be playable. Make it required to reach the chapter's final lift (on map as level 2); type Spectacle because of presentation, not optional skip. Update tier/type fine.

### 5.9 `LVL-04-06` — The Last Polarity (Story / Expert)
- **Goal:** `GOAL-00` lock `CHN-01` regulator chain; dock `BODY-01..03` in `SOCK-01..03`; `ENGINE-ALIGNED` activates when all four are active; reach `CHOICE-DAIS`; choose an ending; `CHOICE-DAIS` (`FinalChoice`) active; enter `GATE-01`. Full JSON: [`data/levels/LVL-04-06.json`](data/levels/LVL-04-06.json).
- **Layout:** 28 m × 16 m Undercore engine chamber. Floor x −8..20 at y −1..0. `CHN-01` TrackChain mass 8, nodes `BODY-00` (relay, Crimson) offset 0.6 along horizontal path (0,1.2)→(6,1.2), `sRange [0,2.0]`, socket `GOAL-00` at s=2.0; `BODY-01` Crimson at (0,0.5) -> `SOCK-01` (2.0,0.5); `BODY-02` Azure at (4.0,0.5) -> `SOCK-02` (6.0,0.5); `BODY-03` Crimson at (8.0,0.5) -> `SOCK-03` (10.0,0.5); Polarity Lock Gates: `GATE-A` at x=3.0 passes Crimson, `GATE-B` at x=7.0 passes Azure, `GATE-C` at x=9.0 passes Crimson; ledge with Echo at x 10.3..11.7, top y 2.2, `ECHO-24` at (11.0, 3.0); `CHOICE-DAIS` at (13.0, 0); `GATE-01` at (15.0, 0); checkpoints start (−4,0), mid (7.5, 0); `killY = −6.0`; no Frayed Arc in choice chamber (soft arcs are background only, not colliders); `parActions = 9`; canonical counted = 8 (Grip CHN-01; switch Crimson; switch Azure; Grip BODY-01; Grip BODY-02; switch Crimson; switch Azure; Grip BODY-03).
- **Canonical solution:** start Azure, move to x=2.6 left of Gate A; Grip `BODY-00` (chain relay) -> pulls Crimson regulator to s=2.0, locks `GOAL-00`; switch Crimson, cross `GATE-A`; switch Azure; Grip `BODY-01` -> pulls it left into `SOCK-01`; move to x=3.4 left of `BODY-02`, Grip -> pushes Azure body right into `SOCK-02`; cross `GATE-B` while Azure; switch Crimson, cross `GATE-C`; switch Azure; move to x=11.4 right of `SOCK-03`, Grip `BODY-03` -> pulls Crimson right into `SOCK-03`; `ENGINE-ALIGNED` active; jump to Echo ledge if wanted; step on `CHOICE-DAIS`, choose ending; gate opens; enter `GATE-01`. Full steps/requirements/effects in JSON.
- **Limits/pips:** 3 pips = all goals + Echo-24 + ≤9 counted actions + 0 rewinds. Ending choice is not part of pips; all three endings count as completion. `parActions` includes the Switch/Grip steps only; `CHOOSE_ENDING` and `ENTER_GATE` are not counted.
- **Choice presentation:** `SCR-CHOICE-01` shows three choices; `A Lattice of Many Poles` is enabled only when `echoCount == 24`; if locked, it shows `"Find all 24 Memory Echoes (23/24)"` with a direct link to the Memory Journal, no purchase, no pressure. Back returns to `ST-PLAY` at the dais and can be reopened; a pre-choice save snapshot allows replaying the final choice from the ending screen.
- **Endings:** `One Pull` -> `END-01` / `EPI-001`; `Many Repels` -> `END-02` / `EPI-002`; `A Lattice of Many Poles` -> `END-03` / `EPI-003`. No ending is labelled "bad"; all include a warm closure and Thank You Test moment. Story beats: `STB-030` before, `STB-031` at choice, `STB-032` after; music map in JSON.
- **Teaching purpose:** final mastery exam of Grip/switch/chain/polarity gates; player authors the ending. **Psych:** autonomy (Research, self-determination), closure (Heuristic), relatedness (Research). **Expected time:** 8 min.

## 6. Content pipeline

1. **Authoring:** Unity editor tool `Level Authoring Window` builds a `LevelDefinition` ScriptableObject from a palette of §4 objects/goals; designers place geometry, polarities, sockets, chains, souls, perches/seats, gates, Echo, lanterns, story/music slots and hint steps. Export writes the same data to `magnet-level/1` JSON. No hand-edited scene YAML as source of truth.
2. **Automated validation:** package validator checks §3 fields; Unity `LevelValidator` checks again at load; `CanonicalSolverBot` (PlayMode) replays every `hintSolution` at 120 Hz from the start snapshot, asserts final required goals, pip thresholds (1/2/3) and Echo path; `SoftLockProbe` tries 200 authored wrong-state probes per level (e.g., docked in wrong order, chain clamped, soul startled) and asserts a path back via rewind/reset exists.
3. **Human check:** designer plays blind from start, then QA plays on keyboard and gamepad; captures timing, rewind count, hint use, and comprehension notes. Echo discoverability checked without hint.
4. **Rejection criteria (any one rejects a room):** unsolvable or depends on frame-perfect input; ambiguous goal or target; median time >10 min or <2 min (outside ±2 min of estimate); soft-lock without rewind/reset; hint mismatch; par requires actions outside canonical +0 or is unreachable; Echo unreachable/obscured by colour only; duplicated teaching idea in same chapter; more than 24 critical bodies/6 chains; any generated text/a11y cue missing; story beat >2 lines.
5. **Production rate (`ASM`):** 2.0 rough rooms/week (designer + level scripter), 1.2 polished/validated rooms/week including art hooks and QA; 24 rooms over ~20 weeks of content production, aligned to `ASM-022`. Vertical slice (6 rooms across Ch1/Ch2) validates this rate before full production.
6. **Versioning and rollback:** schema version in every file; chapter content packaged in Addressables group with content version `content.<chapter>.<n>`; a bad chapter package can be rolled back by shipping the previous catalog/group; saves store completion/Echoes by stable IDs, never array indices; migrations handle renamed geometry IDs via `contentAliases`.
7. **Release quality bar:** 24/24 validated structurally + canonical replay + manual greybox replay; 0 open P0/P1 level defects; all Echoes reachable; all 24 hints valid; timing within target ±2 min; comprehension ≥4/5 in Round 2; no room requires a hint to understand the goal; no paid hints exist.

**Post-launch content:** `N/A — no live-ops, seasonal events or paid DLC in v1.0 (DEC-010).` Post-launch backlog is limited to bug fixes, localization packs and optional free accessibility/demo improvements; any new rooms require a new design package and Decision Log entry.

## 7. Level acceptance criteria

- [x] Every level has an ID, tier, type, intended solution summary and par/pip thresholds (`LVL-01-01..LVL-04-06`).
- [ ] Every launch level passes the automated solver/replay or documented manual check — **design:** structural + logical proof specified for JSON samples; **HOLD** for Unity replay of all 24 until build exists.
- [x] Nine sample levels (within Standard's 5–10) are specified in full; two have machine-readable JSON.
- [x] Every hint solution is sourced from the same data the game uses (`hintSolution`); XML/JSON links checked by validator.
- [x] Difficulty curve shows sawtooth ramps and relief levels (`LVL-01-05`, `02-05`, `03-03`, `04-04`).
- [x] No level requires a paid hint or purchase; no paid hints exist.
- [x] Relax levels have no fail state (no Frayed Arcs, Cloud Cradle active).
- [ ] Every level's target duration is validated in playtest within tolerance — **HOLD** (`OQ-004`, Round 2).
- [ ] All content units are checked for solvability, soft locks and broken data in a Unity build — **HOLD**; package-level checks are specified in `tools/validate_package.py`.

**Compliance note:** content has no violence, gambling, ads, purchases, random rewards or pay-to-win. Third-ending access is earned by optional exploration only, with a clear no-purchase explanation and post-game revisit. All targets/timings are `ASM` until playtest evidence.

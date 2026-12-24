# AI and Procedural Systems — Magnet Jam: The Invisible Kingdom

Owning module: `ai-and-procedural-systems.md`. This game uses **authored, deterministic behaviour state machines**, not generative AI, procedural level generation, adaptive difficulty or machine-learned opponents. No runtime generative model or external service is used. The module is ACTIVE because Magnet Souls need legible autonomous behaviours.

## 1. Problem solved and why deterministic rules are sufficient

**Gameplay question:** "How will this Magnet Soul respond to my polarity, my distance, and the world I have changed?" The answer must be predictable enough to plan a puzzle, expressive enough to feel like a character, and identical on every replay/device so a hint or canonical solution never lies.

**Why FSMs, not learning or planning:** each soul has 3–5 authored states, one magnetic signal (Mags's polarity + distance + recent switch), and small authored spaces (2–4 perches, 2 seats, 4 components). A finite-state machine with timers and authored routes is simpler, testable, deterministic and readable in animation. Pathfinding/behaviour trees would add cost without a player-visible benefit. No RNG is used.

**Procedural generation:** `N/A — all 24 rooms, hints, waves, story beats and assets are authored; no runtime level, puzzle, dialogue or content generation exists.` (Future DLC is out of v1.0 scope.)

## 2. Inputs, outputs and state

**Common inputs per tick (120 Hz):** Mags position/polarity/velocity, event `OnSwitch` (with tick and position), `AuraSignal { distance, oppositePolarity, calmTicks, lineOfSight }`, world facts (perch/seat positions, grounded surfaces, blockers, whether a goal is active), room tick, and level-authored configuration (`route`, `allowFollow`, `startleRadius`). All inputs are read-only; souls never alter the solver except through their occupancy/goal signals.

**Common outputs:** soul state, position/visual anchor, facing/emotion tag for presentation, occupancy of a seat/perch, goal signals, presentation event `OnSoulStateChanged` (with state ID, entity ID, tick).

**State budget per soul:** `state` (enum, 1 byte), `stateTicks` (int32), `calmTicks` (int32), `startleCooldownTicks` (int32), `currentPerchId` / `seatId` (small int), `position` (fixed-point), `lastSwitchTick` (int32). Under 64 bytes each; max 8 active souls per room.

## 3. Behaviours, algorithms and state tables

### 3.1 Lark — shy bolt-bird (`AIB-001`, `CH-03`)

**Identity:** a small brass-and-enamel bird with a blue glass chest. It is drawn toward steady opposite polarity and panics when Mags's glow switches within 3.0 m. It is never yanked by Grip; it can carry a small `PerchSwitch` goal (OBJ-016) and later becomes a companion.

**Authored configuration per level:** ordered `perchRoute` (2–4 perches, each with ID, position, optional `goal=true`), `allowFollow` flag (true from `LVL-02-03` onward), `calmTicksRequired = 72` (0.6 s), `curiousExitTicks = 48` (0.4 s), `startleRadius = 3.0 m`, `startleCooldown = 240` ticks (2.0 s), `followDistance = 2.0–2.5 m`.

| State | Enter condition | Tick behaviour | Transitions (in priority order) |
|---|---|---|---|
| `Perch` | Start; after `Startled` cooldown finishes; after `Happy` | Stays at `currentPerchId`; increments `calmTicks` if Mags has not switched for 24 ticks; shows calm glyph. | 1) `OnSwitch` within 3.0 m -> `Startled`. 2) Mags within 4.0 m, opposite polarity, LOS, `calmTicks ≥ 48` -> `Curious` (choose next perch toward Mags; if already on goal perch and Mags within 4.0 m, -> `Happy` for 0.6 s and back). 3) `allowFollow` and Mags within 4.0 m, opposite polarity, `calmTicks ≥ 72`, Mags moves ≥2.0 m from the last follow spot -> `Follow`. |
| `Curious` | From `Perch` when opposite polarity + distance ≤4.0 m + calm | Hops along authored route toward a perch nearer to Mags over 0.45 s; cannot be gripped; displays curious glyph. If the current perch is the `goal` perch, stays and counts as occupying it. | 1) `OnSwitch` within 3.0 m -> `Startled`. 2) Arrived and `goal` perch occupied -> `Happy` (0.6 s) -> `Perch`. 3) Arrived at non-goal nearest perch -> `Perch`. 4) No next perch: -> `Perch` at current position, debug warning `LARK_NO_PERCH` once. |
| `Startled` | Any `OnSwitch` event within 3.0 m while in `Perch`/`Curious`/`Follow`/`Happy` | Flies over 0.8 s to the **farthest valid perch** within 6.0 m of Mags that is farther from Mags than current; tie-break lower perch index then lower ID; ignores Aura and cannot occupy a goal for 2.0 s; startle glyph + chirp. | 1) Arrival + 240 ticks elapsed -> `Perch`. 2) If no valid perch exists -> remain in place, `Perch` after cooldown. |
| `Follow` | From `Perch` when `allowFollow`, opposite, calm ≥72, Mags moved away | Hovers 2.0–2.5 m from Mags on the side away from Mags's facing; moves at ≤3.2 m/s; cannot be gripped; still triggers startle. | 1) `OnSwitch` within 3.0 m -> `Startled`. 2) Mags within 4.0 m of a `goal` perch and calm ≥48 -> `Curious` toward that perch. 3) Mags stops for 2.0 s within 1.5 m of a normal perch -> `Perch` there. |
| `Happy` | Goal perch occupied or story beat | 0.6 s celebration loop at current perch; emits `OnSoulStateChanged`; seat goal stays active. | Timer complete -> `Perch`. |

**Rules that make the example true to the brief:** opposite polarity attracts Lark (it approaches); switching polarity within 3.0 m makes it fly away to a far perch. Switching at >3.0 m is safe (shown by a faint safety ring on the floor around perches in tutorial rooms). `Echo Sense` shows Lark's perches and a mood glyph (calm spiral / curious dot / startle exclamation shape), never colour alone.

**Deterministic tie-breaks:** next perch = smallest `|perchIndex - currentIndex|` toward Mags's x-direction; if equal, lower index. Startle perch = farthest by squared distance; tie lower index; if none, stay. Follow side = side of Mags opposite Mags's current facing, clamped to room bounds.

### 3.2 Nim & Orla — the repelling pair (`AIB-002`, `CH-04` + `CH-05`)

**Identity:** Nim (Crimson `+`, round, excitable, brass-orange shell) and Orla (Azure `−`, tall, reserved, blue-steel shell). They constantly push apart when close, but can be seated on neighbouring Harmony Seats where their fields alternate into a chord.

**Authored configuration:** `pairRepelRadius = 3.5 m`, `pairRepelSpeed = 2.4 m/s`, `auraRadius = 2.5 m`, `followSpeed = 1.8 m/s`, `awaySpeed = 1.0 m/s`, `seatLatch = true`, `resonanceMaxSeatGap = 2.0 m`, `seatGoalMinGap = 1.2 m` (seats are authored 1.2 m apart).

| State | Enter condition | Tick behaviour | Transitions |
|---|---|---|---|
| `Idle` | Start; after cooldown at seat edge if unseated | Stands at authored start; shows neutral glyph. | 1) Opposite Aura within 2.5 m & LOS & not seated -> `Called`. 2) Same Aura within 2.5 m -> gently steps away at 1.0 m/s while within radius (never a hard launch, never past room bounds). |
| `Called` | Opposite Aura within 2.5 m | Moves along floor toward Mags at 1.8 m/s, stops at 1.2 m from Mags; obeys walls and blockers; can be led square-to-square; no Grip. | 1) Enters own Harmony Seat bounds -> `Seated`. 2) Opposite Aura lost for 0.4 s -> `Idle`. 3) Same polarity Aura appears -> `Idle` (gentle step-away rule). |
| `Repel` (overlay rule, not exclusive state) | Nim and Orla distance < 3.5 m and at least one is not `Seated` | Each unseated soul is displaced away from the other along the line between them at 2.4 m/s until distance ≥ 3.5 m; if a wall/blocker stops it, it stays put; no damage, no fail. Seated souls are latched and are **not** pushed out of their seat. | Ends when distance ≥ 3.5 m or both `Seated`. |
| `Seated` | Enters own authored Harmony Seat bounds (within 0.35 m) | Latched in seat; stays even if Mags switches or walks away; plays seated pose; no Aura movement. | `Resonance` when both souls in `Seated` and their seat centers are 1.2–2.0 m apart; level reset restores start state. |
| `Resonance` | Both `Seated` within `resonanceMaxSeatGap` | Both hum in alternating rhythm; `SoulSeat` goal active; emits `OnSoulStateChanged`; remains until level reset. | None. |

**Why alternating polarity works:** Nim is Crimson, so Mags in Azure attracts Nim; seat Nim first (seat latches). Then Mags switches to Crimson, which attracts Orla; Orla's seat is 1.2 m away and latched Nim is no longer pushed away. Both seated -> Resonance. `Echo Sense` shows each soul's `+` diamond / `−` bar and its matching seat icon.

### 3.3 The Sleeper — sleeping machine (`AIB-003`, `LVL-03-05`)

The Sleeper is a large dormant machine that wakes only when **four missing components** (`CMP-A..D`, `OBJ-012`) are brought to its matching sockets. It is implemented as a deterministic level-system FSM, not a moving agent.

| State | Condition | Behaviour | Transition |
|---|---|---|---|
| `Dormant` | `dockedCount < 4` | Body dark, slow breathing hum; each dock increments `dockedCount`, lights one of four socket glyphs and plays a partial wake note. Components latch on dock and cannot be pulled out. | `dockedCount == 4` -> `Waking` (enter once). |
| `Waking` | 4th dock event | 2.0 s scripted wake: gears align, eyes light, bridge path unfolds; Mags input remains free; no fail hazard active during wake. | 2.0 s complete -> `Awake`. |
| `Awake` | Wake sequence done | `SleeperComplete` goal active; path open; friendly idle loop; state is monotonic until level reset. | None. |

### 3.4 City Cores — paired core system (`AIB-004`, `LVL-02-06`)

Four floating core nodes (two Crimson, two Azure) are moved by Grip/chain onto four authored Core Seats arranged as two pairs; each pair's seats are 2.0 m apart. This is a system rule, not an autonomous agent:

| State | Condition | Behaviour |
|---|---|---|
| `Open` | No complete pair | Nodes are loose/chain bodies; pair glyphs show empty links. |
| `Paired` | One Crimson and one Azure node are each within 0.45 m of their assigned pair seats | Both nodes latch to the pair seats; pair link glows; that `CorePair` goal becomes active. |
| `Stable` | Both pairs active | City core system stabilizes; `CityStable` event fires once; all four nodes remain latched; chapter story continues. |

A node may only latch to the seat whose polarity glyph matches its own tag. If a node is moved onto a mismatching seat, it stops against the seat edge and shows a dim mismatch glyph; no latch. Circuit/pair dependencies are authored and acyclic.

### 3.5 Story actors (Rivet, Vey, ending Unison) — no gameplay AI

Rivet and Archivist Vey are non-combat story actors driven by `StoryDirector` beats (`STB-*`); they have no autonomous decisions, no pathfinding and no influence on goals. Their poses are presentation states (`ANM-SOUL-001..004`, `ANM-SOUL-018..021`). The Unison is an ending presentation force (`ANM-SOUL-025`), not an agent.

## 4. Determinism, reproducibility and debug visibility

- All soul updates are pure functions of `(state, stateTicks, calmTicks, startleCooldown, tick inputs, static config)` in fixed-point integers. No `UnityEngine.Random`, no wall-clock, no float comparisons for transitions (use fixed thresholds).
- Iteration order is by numeric soul ID; tie-breaks use lower ID/index as stated.
- **Debug overlay (dev builds only):** `F9` toggles soul state/stateTicks, Aura radius and calm meter, perch/seat indices, transition log (last 16), and `stateHash`. The overlay and transition log are stripped from release (`technical-plan.md` §7).
- **Hints:** canonical solution validation uses the same FSM tables (`tools/verify_level_solutions.py` is a logical proof; full tick replay is a Unity test `TC-AI-006`). A hint never tells the player to switch near Lark when the canonical step requires calm.

## 5. Runtime, memory and platform budget

| Metric | Budget (`ASM`) | Notes |
|---|---|---|
| Active souls per room | ≤8 | All launch rooms use 0–3 autonomous souls plus pair/core system. |
| Soul update cost | ≤0.10 ms/frame on low-end PC | 8 souls × 120 Hz trivial integer FSM; profile in `TC-PERF-002`. |
| Allocations per tick | 0 bytes | Preallocated arrays; events pooled. |
| Per-room FSM memory | <16 KB | State structs + authored config references. |
| Worst-case transition events | ≤8 per tick | Guarded; used only for presentation. |
| Path search | None | Authored perches/routes; no A* or navmesh. |
| Update independence | Runs inside fixed tick step 9 | No Update/FixedUpdate nondeterminism. |

## 6. Content safety and validation

No player-facing generated content exists; no prompts, uploads, text generation, moderation or reporting path is required (`N/A — no generative or user-generated content`). Authored names, copy and visuals are reviewed for the 9+ family-friendly rating in `release-legal.md`. Validation requirements for every room with a soul:
- All perch/seat IDs exist, are in bounds and reachable;
- Lark has ≥2 perches when a startle is possible; at least one goal perch;
- Nim/Orla seats are 1.2–2.0 m apart and match each soul's polarity;
- Sleeper has exactly 4 matching components and sockets;
- City Cores have exactly 4 nodes (2 Crimson, 2 Azure) and 4 seats in 2 pairs;
- circuit/pair dependency graph is acyclic;
- canonical solution's soul states end in the required final state (logical proof).

The package validator (`tools/validate_package.py`) checks the data fields; the Unity level validator repeats them at load.

## 7. Failure states and graceful degradation

| Failure | Detection | Behaviour | Recovery |
|---|---|---|---|
| No valid perch for next hop | Route empty / all perches >6.0 m | Stay on current perch after startle cooldown; dev warning `LARK_NO_PERCH`. | Player can still reach gate if goal not required; validator rejects required-goal rooms missing a route. |
| Soul blocked by geometry | Movement clamp reaches zero for 0.5 s | Stops, keeps state, shows a neutral "waiting" glyph; no teleport. | Player rewinds or changes polarity/path; validator rejects unreachable seats. |
| Both souls target same seat | Two `Seated` events for same seat in a tick | Lower numeric soul ID keeps seat; other returns to `Idle` at last valid position; dev warning `SEAT_CONFLICT`. | Player leads the other to its own seat; validators reject duplicate seat IDs. |
| Missing/invalid config | Loader validation | Level rejected before `ST-PLAY`; dev error names field; release shows `SCR-ERROR-01`. | Fix content data; no runtime guessing. |
| Save contains impossible soul state | Save only stores chapter/Echoes, not live room state | Not possible; rooms restart from authored start. | N/A. |
| Performance spike | Profiler >0.25 ms/frame for soul updates | No per-tick allocations; if a room exceeds budget, reduce soul count before launch. | Profile and simplify authored route. |

There is no network, no model timeout and no fallback to generative output.

## 8. Evaluation scenarios and measurable criteria

| Scenario | Setup | Expected | Pass criterion | Test |
|---|---|---|---|---|
| `AI-VS-01` Lark steady route | `LVL-01-03` start, Mags stays Azure; approaches within 4 m, never switches within 3 m | Lark moves Perch -> Curious -> goal Perch -> Happy within 0.6 s; `PerchSwitch` active | Goal active within 12 s of entering room; 0 startles | `TC-AI-001` |
| `AI-VS-02` Lark startle | Same, Mags switches polarity within 2.0 m of Lark | Within 1 tick Lark -> `Startled`; reaches farthest valid perch in 0.8 s; ignores Aura for 2.0 s | State event at tick t+1; arrival time 0.80 ±0.05 s; no goal occupancy during cooldown | `TC-AI-001` |
| `AI-VS-03` Lark safety distance | Switch at 3.5 m from Lark | No startle; Lark stays/continues with calm reset | 0 Startled events at ≥3.1 m | `TC-AI-001` |
| `AI-VS-04` Pair alternating | Nim/Orla, Mags starts Crimson; seat Orla? canonical: switch Azure, lead Nim to seat, switch Crimson, lead Orla | Nim seated first, Orla second; both `Resonance`; `SoulSeat` active | Both seated in ≤45 s; 0 unseats; 0 Repel displacement >3.5 m after both seated | `TC-AI-002` |
| `AI-VS-05` Pair repel | Mags moves both souls within 3.0 m before seating, same polarity | They separate to ≥3.5 m unless blocked; no fail/damage | Separation reaches ≥3.5 m or a wall stops at <0.1 m/s; no state outside table | `TC-AI-003` |
| `AI-VS-06` Pair wrong polarity | Mags Azure near Nim (opposite) and Orla (same) | Nim called, Orla steps gently away; no runaway | Orla speed ≤1.0 m/s; Nim stops at 1.2 m from Mags | `TC-AI-003` |
| `AI-VS-07` Sleeper wake | Dock CMP-A..D in any order | 4 partial notes; `Waking` 2.0 s; `Awake`; goal active once | Wake starts once at 4th dock; goal active at 2.00 ±0.05 s; 0 double events | `TC-AI-004` |
| `AI-VS-08` City cores | Place 2 Crimson + 2 Azure nodes on matching pair seats | Pair 1 active after two seats; Stable after both; chapter event once | Both pairs active; 1 `Stable` event; mismatched node never latches | `TC-AI-005` |
| `AI-VS-09` Determinism | 100 repeats of Lark and pair scenarios with same tick inputs on 2 PC classes | Identical state hash and state-event tick list | 100/100 identical | `TC-AI-006` |
| `AI-VS-10` Blocked soul | Place blocker in front of Nim's route | Stops, stays in state, no teleport; reset restores | Position stops within 0.05 m of blocker; no goal activation; no out-of-bounds | `TC-AI-004` |

## 9. Acceptance criteria

- [x] The need for AI is justified against simpler alternatives (authored deterministic FSMs; no learning/planning/generation).
- [x] Inputs, outputs, state, algorithms and authored config are complete for Lark, Nim & Orla, Sleeper and City Cores.
- [x] Determinism/reproducibility is explicit (fixed-point, ID order, tie-breaks, no RNG); debug overlay defined and stripped from release.
- [x] Runtime, memory and platform budgets are defined (`§5`).
- [x] Content safety/validation is defined; no generated content exists and validator rules are listed (`§6`).
- [x] Failure states and graceful degradation are defined (`§7`).
- [x] Evaluation scenarios have measurable pass criteria (`§8`).
- [ ] `TC-AI-001..006` executed in a Unity build — **HOLD** until build exists; no `MEASURED` claims are made.

**Compliance note:** no creature can be bribed, purchased, randomly manipulated or punished; souls respond to steady, readable player care. The FSMs do not create pressure, timer urgency or variable-reward hooks. All starting timings/speeds are `ASM` and will be calibrated in the greybox and Round 2 playtest.

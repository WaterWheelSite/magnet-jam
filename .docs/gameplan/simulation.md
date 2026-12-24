# Simulation and Systems — Magnet Jam: The Invisible Kingdom

Owning module: `simulation-and-systems.md`. The force/determinism plan is referenced by `mechanics.md` §5 and `technical-plan.md` §4; creature decision rules live in `ai-procedural.md`, not here except for the Aura signals they consume.

## 1. System boundary and fidelity

**Player-facing question the system answers:** "If I change my polarity and pull or push this thing, where will it, the chain and the creatures end up — and can I predict it?"

**In scope:** polarity sign, Grip eligibility and force, anchor ride, fixed-point 2D motion, collisions with static geometry and other critical bodies, chain-track/cluster movement and clamps, sockets/latches, aura signals to Magnet Souls, goal/gate evaluation, checkpoint snapshot/restore, counters (actions, rewinds), deterministic state hash.

**Out of scope (presentation only):** rendering interpolation, sprite/VFX animation, audio, UI animation, camera shake, cosmetic Physics2D debris. These may read solver state but may never write to it.

**Fidelity:** arcade kinematic magnetism, not electromagnetic field equations. Force is instantaneous (no propagation delay), field strength falls off linearly with distance, no energy conservation is claimed, and all speeds/forces are bounded. This keeps puzzles readable and testable. The simulation deliberately does **not** use Unity's Rigidbody2D solver for anything that can win, fail, dock, move a chain or change a soul state (`DEC-007`).

## 2. Entities, state variables and units

| Entity | State variables | Units / range | Invariants |
|---|---|---|---|
| `LevelState` | tick, roomId, bounds, killY, actionsCounted, rewinds, echoCollected, goalsActive | tick 0..∞; positions meters (fixed point) | tick monotonic within room; `rewinds ≥ 0`; `actionsCounted ≥ 0`; echoCollected never becomes false except new game. |
| `Mags` | pos, vel, grounded, polarity, attachedAnchorId, gripTargetId, gripLocked, switchLockoutTicks, jumpBufferTicks, coyoteTicks, state | pos within room bounds ±2 m; vel ≤ max(9.0, 8.5) m/s; polarity `+1` (Crimson) or `-1` (Azure) | Exactly one polarity; at most one attached anchor and one grip target; cannot be both attached and in free fall. |
| `MagneticBody` (OBJ-001/006/012) | id, kind (`TetherBody`/`RailBody`/`TrackChain`/`ClusterChain`), pos, vel, polarity, mass, gravityScale, collider, railId, s, sRange, socketId, settledTicks, locked | mass 0.5..20 units; vel ≤ mode cap; s within authored range | mass > 0; position inside bounds; locked bodies do not move; polarity is fixed for loose bodies. |
| `Anchor` (OBJ-002/015) | id, kind (`Surface`/`Zip`/`Moving`), pos/path, polarity, pathPhase, attachCooldown | fixed positions; moving path speed 2.2 m/s, period 4.0 s, dwell 0.8 s | Anchor cannot be moved by Grip; moving anchor follows authored path exactly. |
| `ChainGroup` (OBJ-003/005) | id, mode (`TrackChain`/`ClusterChain`), nodes, totalMass, s or cluster pos, sRange, relayIds, socketRules, charged, locked, circuitInputs | nodes 2..6; totalMass 4..15; speed cap 3.0–4.0 m/s | All nodes move together by one scalar/cluster transform; locked group has zero velocity; uncharged group cannot move until circuit satisfied. |
| `Soul` (OBJ-016, CH-03..05) | id, state, stateTicks, position, calmTicks, anchoredSeatId, polarityTag | states per `ai-procedural.md`; timers in ticks (120 ticks = 1 s) | No RNG; state transitions only from table; seated latch holds until level reset. |
| `Goal` (OBJ-004/008/013/016/019) | id, kind, required, active, linkedEntityIds | active boolean | Required goals must be represented by authored entities; no goal without a source; dock latches are monotonic except snapshot restore. |
| `Checkpoint` | pos, snapshotRef, lanternId | snapshot ≤ 4 KB | Snapshot only updated when Mags is grounded/attached and no chain is mid-lock; Echoes are stored outside the snapshot so they persist. |
| `AuraSignal` | ownerId, polarity, distance, calmTicks, lineOfSight | radius 3.0 m | Read-only to soul FSMs; no direct soul force. |

## 3. Inputs, outputs, constraints and invariants

**Inputs per tick:** `InputIntent { moveX ∈ [-1,1], jumpPressed, jumpHeld, switchPressed, gripHeld, cyclePressed, senseHeld, resetHeldTicks }` latched by the InputRouter; plus level definition (static colliders, entities, polarities, rails, sockets, goals) and the previous solver state.

**Outputs per tick:** new solver state; presentation events (`OnTetherChanged`, `OnSwitch`, `OnDock`, `OnChainMoved`, `OnSoulStateChanged`, `OnGoalActivated`, `OnEcho`, `OnRewind`, `OnWin`, `OnFail`) consumed by presentation/audio/analytics; state hash for QA/replay.

**Constraints / invariants:**
1. Polarity sign rule (owned by `REQ-004`): for a loose body, force direction is toward Mags when `Mags.polarity != body.polarity`, away from Mags when equal. Anchors invert the subject: Mags is pulled toward an opposite anchor and pushed from a matching one. No third case exists.
2. A body never crosses inside 0.90 m of Mags while tethered (it stops on a 0.90 m circle or against static geometry).
3. Speeds are clamped per mode: Mags walk 5.0 m/s (not a gameplay stat; movement constant), loose body 5.5 m/s, bridge chain 3.0 m/s, other chain 4.0 m/s, zip 9.0 m/s, repel 8.5 m/s, attached traverse 3.0 m/s, switch-release 6.0 m/s.
4. Only one tether exists; one Grip lock per press; switching mid-tether does not create a second lock.
5. No critical simulation state depends on wall-clock time, frame rate, locale, platform float behavior, or Unity physics.
6. Every goal has an authored source entity and every win requires all required goals + gate; moving a body away from a non-latching socket deactivates that goal; latched docks stay active until snapshot restore.
7. Echo collection count is monotonic and stored outside checkpoint snapshots; rewinds never decrement it.
8. The simulation never reads analytics, UI, or audio state.

## 4. Time model and update order

**Time model:** fixed-step deterministic tick at **120 Hz** (`dt = 1/120 s`). Render frame uses an accumulator; `maxStepsPerFrame = 2`. If a frame arrives late, at most two ticks run; excess backlog is dropped (simulation slows briefly) rather than allowing a long catch-up teleport. At 60 FPS the loop runs 2 ticks/frame; at 144 FPS some frames run 0 ticks; input is latched per tick so logical outcomes at the same tick indices are identical. Pausing and focus loss stop the accumulator without catch-up.

**Fixed-point representation:** world coordinates and velocities are signed 64-bit integers in **1/1024 m** units. All solver math uses integer add/multiply/divide, an integer square root for vector length, and deterministic normalization. Force constants are precomputed as fixed-point rationals so no floating point enters the solver. Presentation converts fixed-point to float for interpolation only. Bounds ±64 m keep all values far from overflow.

**Update order per tick (authoritative):**

| Order | Step | Reads | Writes | Determinism rule |
|---|---|---|---|---|
| 1 | Latch input intent | InputRouter state from previous frame | `tickIntent` | One intent snapshot per tick. |
| 2 | Update Mags controller | `tickIntent`, Mags state, polarity lockout | Mags desired velocity, jump/switch/coyote/buffer timers, grip press/release/cycle state | Switch consumes 1 action; Grip press that acquires a target consumes 1 action; invalid press consumes 0. |
| 3 | Resolve Grip target | Mags aim/facing, entities at tick-start positions | `gripTargetId` or none; break-grace timer | Eligible entities sorted by `(angularOffset, distance, entityId)`; first match wins; no auto-retarget while held. |
| 4 | Clear forces and compute Aura signals | Mags polarity/pos, souls, current state | Per-body force accumulators = 0; `AuraSignal` list | Entity iteration in ascending numeric ID. |
| 5 | Apply magnetic actions | Grip target, polarity, anchors, chains, bodies | Forces/impulses for bodies/chains; anchor ride velocity for Mags; moving-platform velocity | Attraction: `F = 28 × (1 − d/6.0) / mass` toward Mags; repulsion: same magnitude away from Mags; anchor uses ride constants; forces capped. |
| 6 | Integrate and collide Mags | Mags velocity, static colliders, attached anchor state | Mags position/state, grounded, attached flags | Swept axis-separated collision; attach if within 0.9 m of eligible anchor; switch-release impulse once. |
| 7 | Integrate bodies, chains and moving platforms | Forces, velocities, rails, clamps, static colliders | Body/chain positions, velocities, settle timers, platform phase, dock snap | Semi-implicit Euler; move per tick ≤ 0.046 m; swept static collision; pairwise body separation in ascending `(minId,maxId)` order, mass-weighted, 2 passes; clamps at ends; speed caps. |
| 8 | Resolve attachment and carrying | Mags, attached anchor/moving platform | Mags carried position/velocity | Attached Mags inherits platform delta; switch/jump detach with authored impulse. |
| 9 | Evaluate soul FSMs and pair/core goals | `AuraSignal`s, timers, seat/perch/core positions | Soul states/timers, pair/core activations | State tables in `ai-procedural.md`; pure function of state + signals; no RNG. |
| 10 | Evaluate goals, gate, win and fail | Goal conditions, gate, Mags state, killY, arcs | `goalsActive`, gate state, result event | Win checked before fail; win captures Mags; otherwise fail if void/arc; at most one result event. |
| 11 | Commit counters, checkpoint, hash | State changes from steps 2–10 | `actionsCounted`, `rewinds`, checkpoint snapshot, `stateHash` | Snapshot only if grounded/attached and no mid-lock; hash covers all solver fields in fixed ID order (FNV-1a 64-bit). |
| 12 | Publish presentation snapshot | Solver state | Interpolated visuals, audio/VFX events | Presentation cannot write back; late animation never affects logical state. |

## 5. Force model and chain rules

**Line-of-sight:** a Grip target is eligible only if the segment from Mags's core to the target's center does not intersect a `BlocksGrip` static collider (`Electrostatic Mesh`). Triggers, hazards and souls do not block. Grip does not affect souls directly.

**Loose body motion:**
- Pull/push force uses linear falloff: `F(d) = 28 * (1 - d / 6.0)` N at `0 ≤ d < 6.0`; at `d ≥ 6.0` force is 0. `a = F / mass`. Direction unit vector uses fixed-point normalized `(Mags.pos - body.pos)`.
- `RailBody` projects the force onto its authored rail tangent and clamps to its `s` range. `TetherBody` moves in 2D with gravity `−18 m/s² × gravityScale` applied after magnetic force; speed cap 5.5 m/s.
- Bodies collide with static `Solid` geometry and other critical bodies. Pairwise separation moves each body by penetration split inversely by mass (heavier moves less); no momentum exchange, no bounce, restitution 0. This is deterministic and keeps stacks stable.
- Settle: if speed <0.05 m/s for 30 ticks (0.25 s), velocity is zeroed and the settle timer resets on wake. Dock snap: if within 0.20 m of an authored socket center (0.25 m for Sleeper parts) and the socket accepts its tag/polarity, the body locks to the socket and `OnDock` fires once.

**Anchor motion (Mags as subject):**
- Opposite-polarity anchor in Grip: zip Mags toward the anchor at 9.0 m/s along the line; when within 0.9 m (or contact with the surface) Mags enters `ATTACHED`. On a `Surface`/`Moving` anchor, Left/Right or Left Stick moves along the surface tangent at 3.0 m/s; on a `Zip` anchor, Mags holds at the attach point. Jump detaches with normal jump velocity; switch detaches with 6.0 m/s directly away from the anchor and starts the 150 ms switch lockout.
- Matching-polarity anchor in Grip: on the press that locks the anchor, Mags receives an 8.5 m/s impulse directly away from the anchor; holding does not repeat the impulse; release and re-press is required for another leap, with a 0.25 s anchor cooldown. If a wall/ceiling blocks the direction, velocity along the blocked axis is zeroed and the leap still counts as a valid action.
- If Grip is held on an anchor and the target leaves range/LOS, the anchor tether breaks after 0.20 s; while `ATTACHED`, the anchor link does not require Grip to remain held (so the player can jump or switch with their other finger). This is an explicit exception to "hold to keep tether": **attachment persists until jump, switch, or level reset.**

**Chains:**
- `TrackChain`: nodes are fixed at authored arc-length offsets `offset[i]` along a polyline `P`; the whole chain is parameterized by scalar `s` in meters, `s ∈ [sMin, sMax]`. Grip on any relay projects force onto `P`'s tangent at that node: `a_s = F(d) * dot(tangent, forceDir) / totalMass`. Speed cap: bridge chain 3.0 m/s, other 4.0 m/s. `s` is clamped; static obstacles stop `s` at the contact value (binary interior clamp precomputed in level data as `sBlockers`). When a designated node lies within 0.20 m of its socket's `s` value, the chain locks at that `s`, sets its socket goal active and fires `OnChainMoved`/`OnBridgeLock`.
- `ClusterChain`: 2–4 nodes rigidly offset around a shared origin; force applies to the origin using total mass; moves like a `TetherBody` with its own cluster collider and rail/clamps if authored. No relative node motion.
- Circuit dependency: a chain may list `requiresCircuit` IDs (e.g. chain B charges when chain A's socket is latched). Until satisfied, the chain is `Slack`: gripping it shows strain and consumes no Grip lock? It may consume a Grip lock only when it becomes charged? Rule: Slack chain is not an eligible Grip target; Echo Sense marks it with a plug glyph and a line to its required circuit. Once charged, it becomes eligible. This is deterministic and avoids wasted actions.
- Moving platform phase is a pure function of tick within room: `phase = (tick + level.phaseOffset) mod 480`; 4.0 s period, 0.8 s dwell at each end, 2.2 m/s traverse.

## 6. Resource flows, bottlenecks and feedback loops

There is no economy or resource production. The "flow" is magnetic influence:
- **Force source:** Mags's polarity + held Grip (or anchor contact); bounded by range 6.0 m, cone 120°, LOS and one target.
- **Bottlenecks:** single tether, chain travel clamps, sockets, single-polarity state, Null Fields (suppress Grip/Switch), and soul calm timers (switch within 3.0 m startles Lark).
- **Feedback loops:** none are positive/unbounded. Docking a chain can charge another chain (authored acyclic chain dependency graph; validator rejects cycles unless an explicit `CircuitCycle` latch is authored, which no launch level uses). Soul seating can open a path; gate opens only when all required goals are active. The only loop back is player rewind, which restores a snapshot and increments `rewinds`.
- **Runaway checks:** speed caps and linear falloff prevent acceleration blow-up; bodies sleep when settled; all loops terminate within the 0.25 s settle threshold or hit a clamp. Validator checks chain dependency graph is acyclic for all 24 levels.

## 7. Agent decision rules and failure behavior

Soul FSMs are specified in `ai-procedural.md`. From the solver's perspective:
- Souls produce no forces on bodies; they receive `AuraSignal` and world facts and emit state changes/seat occupancy.
- Ark/none: if a soul's target seat/perch is removed (invalid data), validator rejects the level; at runtime `SoulSeat` never activates and a debug assertion fires in dev builds only.
- If two souls would enter the same seat, the lower numeric ID already seated keeps it; the other returns to `Idle` near its last valid position.
- If a soul is startled while on a goal perch, the goal deactivates on the same tick and the path closes; no fail occurs.
- Failure to settle: a body that remains below 0.05 m/s? That is settling, not failure. A body that is not settled and not moving beyond epsilon for 5 s (unreachable due to overlapping colliders) triggers a debug-only `SoftLockWatch` warning and, in release, `Echo Sense` highlights a reset option; the player can always hold Reset to lantern. No automatic teleport unless the player rewinds.

## 8. Player controls and observability

- Player controls map to tick intents through `InputRouter`; remapping only changes the source of intents, never solver rules.
- **Observable state:** polarity ring and glyph on Mags; tether line and target reticle; target outline; dock sockets show empty/occupied/latched shape; chain relays show slack/charged/moving/locked glyph; soul mood glyph and state posture; goal counter `"2 of 3 latches"` in HUD; Echo Sense highlights categories; optional debug overlay (dev builds only) shows IDs, force vectors, eligibility cone, s-values, state hash.
- **Hidden state:** exact internal velocity/force numbers and `s` values; they are inferable from motion and are not required for puzzle reasoning. The debug inspector is stripped from release.

## 9. Balancing parameters and calibration method

| Parameter | Default (`ASM`) | Unit | Calibration method | Failure signal |
|---|---|---|---|---|
| Tick rate | 120 | Hz | Determinism + feel test; never below 60. | Any replay hash divergence; jittery collisions. |
| Grip range / cone | 6.0 / 120° total | m / degrees | Greybox targeting error rate and time-to-target. | >2/5 testers mis-target repeatedly (`RSK-002`). |
| Max force | 28 | N·unit | Time-to-dock in canonical rooms (target 1.2–2.5 s for 2–4 m). | Crates snap too fast (loss of readability) or feel sluggish. |
| Loose body speed cap | 5.5 | m/s | Feel + collision stability; must be < collider thickness × 120. | Tunnelling or jitter at low FPS. |
| Gravity | −18 | m/s² | Jump arc and crate fall feel. | Platforming feels floaty/heavy. |
| Zip / repel / switch-release | 9.0 / 8.5 / 6.0 | m/s | Time to cross 8 m gaps, missed-attach rate. | Missed attaches >15%; motion discomfort. |
| Chain bridge speed cap | 3.0 | m/s | Bridge travel 3–6 m completes in 2–4 s. | Bridge feels too slow or snaps. |
| Settle threshold / time | 0.05 / 0.25 | m/s / s | Stable docking and no visual hover. | Bodies never sleep or sleep mid-visible motion. |
| Aura radius / Lark startle radius | 3.0 / 3.0 | m | Player can predict startle; Level 1-03 observation. | >2/5 testers surprised twice. |
| Switch lockout / break grace | 0.15 / 0.20 | s | Rapid-input tests and tether feel. | Double switches or premature breaks. |
| Rewind time budget | ≤1.0 | s | Frame capture from fail trigger to control. | Exceeds 1 s in 3 repeated runs. |
| Max critical bodies / chain groups | 24 / 6 | count | Per-level validator + profile on low-end PC. | Frame time >33 ms or memory >1.8 GB. |

All values are tuned in the greybox prototype before content scale; changes require a `DEC` and rerun of canonical solutions plus `TC-SIM-001..007`.

## 10. Save/load and simulation continuation

- **Mid-room:** not saved. Level completion, Echoes, chapter/story flags and settings save at their own moments (`technical-plan.md` §3). A player quitting mid-room returns to that room's start lantern; Echoes already collected remain.
- **Checkpoint snapshots:** held in memory and rebuilt from level start if a room is restarted; not persisted. Snapshot fields are listed in `mechanics.md` §5 and are hashed for tests.
- **Pause/focus loss:** accumulator stops; no offline catch-up; resume continues from the exact snapshot. Moving-platform phase derives from the room tick, which is frozen while paused.
- **App kill during level:** last saved chapter/Echo state survives; room restarts cleanly; no corrupt snapshot can be loaded.
- **Load validation:** loader checks schema, IDs, bounds, colliders, goal references, circuit acyclicity and hint steps before entering `ST-PLAY`; invalid data rejects with `SCR-ERROR-01` in release and a detailed dev error in the editor.

## 11. Validation scenarios and expected ranges

| Scenario | Setup | Expected result | Pass range | Failure signal | Test |
|---|---|---|---|---|---|
| `SIM-VS-01` Attract parity | Azure Mags at `(4,0)`, Crimson TetherBody mass 2 at `(0,0)`, socket at `(3,0)` floor frictionless; hold Grip | Body accelerates toward Mags, settles at socket latch at 3.0 m; never passes within 0.9 m | Socket time 1.3–2.2 s; final `x=3.0 ±0.02`; 0 sign errors | Wrong direction, overshoot >0.05 m, no dock | `TC-SIM-001` |
| `SIM-VS-02` Switch mid-tether | Same body at `x=2.0`, Mags Azure at `x=4.5`; switch to Crimson at tick 60 | Force reverses within 1 tick; body stops at nearest wall/clamp, no oscillation | Direction flips at tick 60; settle ≤0.25 s after clamp; action count +1 | Delay >1 tick, jitter, double action count | `TC-SIM-002` |
| `SIM-VS-03` Target tie-break | Three eligible bodies at angular offsets 10°, 10°, 25°, same distance; one with lower ID | Lowest `(offset, distance, id)` selected; cycle order stable | First pick = lowest ID among 10°; cycle 3 times returns same pick | Nondeterministic pick, skipped target | `TC-SIM-003` |
| `SIM-VS-04` Chain bridge clamp | TrackChain totalMass 12, `sRange=[0,6]`, full force along tangent; relay at start | `s` rises to 6.0, clamps, socket latches once, speed ≤3.0 m/s | Time 2.6–3.8 s; final `s=6.000`; 1 latch event | `s` exceeds 6.0, double latch, never reaches | `TC-SIM-005` |
| `SIM-VS-05` Cluster mass | ClusterChain totalMass 10, force 28 at d=1.0; no obstacles | `a = 28*0.833/10 = 2.33 m/s²`; speed caps at 4.0 m/s | Acceleration 2.33 ±0.02 m/s² (fixed-point); hit cap at ≤2.0 s | Uses single-node mass, cap wrong | `TC-SIM-005` |
| `SIM-VS-06` Determinism | Golden input log for `LVL-01-01` (1,200 ticks) replayed 100 times on 2 PC classes | Identical state hash every run; UI interpolation may differ only visually | 100/100 identical hashes; delta ≤0.05 m | Any hash mismatch | `TC-SIM-006` |
| `SIM-VS-07` Frame independence | Same input tick log driven at 30, 60 and 144 FPS presentation | Same tick count and final hash at each frame rate | Hashes identical; no lost input tick | Different end states or stuck accumulator | `TC-SIM-007` |
| `SIM-VS-08` Rewind snapshot | Collect Echo, dock one body, move chain partway, fall below `killY` | Restores last lantern; Echo stays; action count stays; rewinds +1; time to control ≤1.0 s | Echo true; rewind count +1; ≤1.0 s; world hash equals snapshot | Echo lost, duplicate Echo, >1.0 s, state drift | `TC-MECH-009`, `TC-MECH-010` |
| `SIM-VS-09` Simultaneous win/fail | All goals active; Mags enters gate and crosses `killY` on same tick | Win resolves once; no rewind; result screen | 1 result event, type WIN | Rewind after win or two results | `TC-MECH-008` |
| `SIM-VS-10` Circuit acyclicity | Level data with chain B requiring A, A requiring B | Loader rejects before play | Error code `CIRCUIT_CYCLE`; no `ST-PLAY` | Enters play and soft-locks | `TC-LVL-006` |

## 12. Acceptance criteria

- [x] System boundary, entities, state and units are defined with ranges and invariants.
- [x] Time model is fixed 120 Hz; update order is explicit; determinism uses fixed-point integers and stable ID ordering.
- [x] Every input, output, constraint and invariant is recorded (`§3`).
- [x] Force, chain, clamp, settle, dock, circuit and failure behaviours are specified; no dead-state/runaway loop is possible.
- [x] Tuning parameters have starting values and calibration plans (`§9`).
- [x] Save/load and interruption behaviour are specified (`§10`); mid-room continuation is intentionally N/A.
- [x] Validation scenarios have expected ranges and failure signals (`§11`).
- [ ] Simulator run counts per preset: no economy/ads simulator required (`N/A — no economy or ads`); 100-run determinism tests are defined and **HOLD** until a build exists.

**Compliance note:** the system uses no random outcomes, no paid influence, no dark-pattern pressure and no hidden chance. All numeric constants are labeled `ASM` until measured. This file owns the update order and force/chain rules; `mechanics.md` references them rather than duplicating them.

# Progression and Economy — Magnet Jam: The Invisible Kingdom

Owning module: `progression-and-economy.md`. This game has **no currency, shop, prices, upgrades, loot, energy, timers, ads or purchases**. Progression is a linear chapter/level unlock plus one optional collectible family (Memory Echoes) and a final ending choice. This file exists because chapter unlocks and a collection gate exist; it deliberately does not invent currencies or sinks.

## 1. Progression goals and player choices

| Goal ID | Player goal | How it advances | Choice involved | Psych rationale (need, principle, evidence strength) |
|---|---|---|---|---|
| `PROG-01` | Complete each room and repair the room's magnetic relationship | Room completion (all required goals + gate) | Which polarity order/route to use; whether to collect the Echo now or later | Competence: visible world repair and a clear "done" (Heuristic). |
| `PROG-02` | Reconnect Ferrum chapter by chapter | Complete 6 rooms per chapter to unlock the next chapter and story beat | Order of rooms within a chapter is fixed in narrative order; pacing is self-chosen | Autonomy/curiosity: each chapter answers one mystery question (`narrative.md` §6) (Limited). |
| `PROG-03` | Collect optional Memory Echoes | Find 1 hidden Echo per room (`ECHO-01..24`) | Explore a detour now vs. return post-game; no penalty either way | Curiosity/ownership: memories of the world are discovered, not sold (Limited/Heuristic). |
| `PROG-04` | Earn Resonance pips (optional mastery) | 1 = complete; 2 = +Echo; 3 = +Echo + ≤ par actions + 0 rewinds | Mastery expression, never required to advance | Competence: self-set mastery goal without time pressure (Heuristic). |
| `PROG-05` | Choose how Ferrum is held together | All 24 Echoes enable the balanced third option at `LVL-04-06`; all endings visible with exact unlock text | Final three-way choice; Back and Replay Final Choice allowed | Autonomy: self-determination (Research); closure (Heuristic). |

## 2. Resources / currencies

| Currency / resource ID | Name | Type | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|---|
| `RES-01` | **Memory Echo** (`ECHO-01..24`) | Non-spendable collectible (not a currency) | Unlock the balanced option at `LVL-04-06` when all 24 are collected; add Journal card; show exploration progress on map | Exactly one per level, `ECHO-01` in `LVL-01-01` through `ECHO-24` in `LVL-04-06` | None — never spent, never sold, never lost on rewind | 0 | 24 (unique IDs; duplicates ignored) | Curiosity/ownership (Limited/Heuristic); competence for optional exploration. |
| `RES-02` | **Memory Journal card** (`JRN-001..011`, plus `EPI-001..003`) | Derived record | Lore/replay collection; no gating except Journal completeness display | Level/story milestones listed in `narrative.md` §7 | None | 0 | 14 | Ownership/closure (Heuristic). |

**Currencies:** `N/A — zero currencies, zero premium currency, zero shop, zero prices, zero exchange rates.` **Power-ups / consumables:** `N/A — none; progression is comprehension and access, not stat upgrades.`

## 3. Whole-game balance table (all 24 levels)

There are no costs to compare with rewards; the table proves that every level is reachable, every Echo has a unique source, and all 24 Echoes are available before the final choice.

| Level | Unlock condition | Echo source | Cumulative Echoes (max) | Par actions | Reward on first clear | Next unlock | Notes |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | CH-01 unlocked | `ECHO-01` | 1 | 2 | Completion pip(s), `JRN-001`, foundry light | `LVL-01-02` | Start; no cost. |
| `LVL-01-02` | `LVL-01-01` clear | `ECHO-02` | 2 | 3 | Pips, Tutorial flag complete | `LVL-01-03` | Echo behind dock-opened grate. |
| `LVL-01-03` | `LVL-01-02` clear | `ECHO-03` | 3 | 3 | Pips, `JRN-002`, Lark map token | `LVL-01-04` | Lark joins map vignette. |
| `LVL-01-04` | `LVL-01-03` clear | `ECHO-04` | 4 | 7 | Pips, anchor tutorial complete | `LVL-01-05` | First Frayed Arc introduction. |
| `LVL-01-05` | `LVL-01-04` clear | `ECHO-05` | 5 | 8 | Pips, `JRN-003`, cog map animation | `LVL-01-06` | Relax; no fail. |
| `LVL-01-06` | `LVL-01-05` clear | `ECHO-06` | 6 | 8 | Pips, `JRN-004`, CH-02 unlock, story after | `LVL-02-01` | Chapter 1 milestone. |
| `LVL-02-01` | CH-02 unlocked | `ECHO-07` | 7 | 6 | Pips, Driftmarket entry card | `LVL-02-02` | Bridge restored on map. |
| `LVL-02-02` | `LVL-02-01` clear | `ECHO-08` | 8 | 7 | Pips, lantern pair lights | `LVL-02-03` | Pair pedestals. |
| `LVL-02-03` | `LVL-02-02` clear | `ECHO-09` | 9 | 6 | Pips, Lark follow flag | `LVL-02-04` | Lark can now follow in later rooms. |
| `LVL-02-04` | `LVL-02-03` clear | `ECHO-10` | 10 | 5 | Pips, `JRN-005`, reunion arch | `LVL-02-05` | Nim & Orla seated. |
| `LVL-02-05` | `LVL-02-04` clear | `ECHO-11` | 11 | 8 | Pips, lantern tower lit | `LVL-02-06` | Relax; no fail. |
| `LVL-02-06` | `LVL-02-05` clear | `ECHO-12` | 12 | 10 | Pips, `JRN-006`, CH-03 unlock, story after | `LVL-03-01` | Chapter 2 milestone; Vey invitation. |
| `LVL-03-01` | CH-03 unlocked | `ECHO-13` | 13 | 8 | Pips, Far Reaches entry card | `LVL-03-02` | Long repel leaps. |
| `LVL-03-02` | `LVL-03-01` clear | `ECHO-14` | 14 | 8 | Pips, bridge memory card | `LVL-03-03` | Story after `STB-021`. |
| `LVL-03-03` | `LVL-03-02` clear | `ECHO-15` | 15 | 9 | Pips, `JRN-007`, `JRN-008`, archive shelf alignment | `LVL-03-04` | Relax lore room. |
| `LVL-03-04` | `LVL-03-03` clear | `ECHO-16` | 16 | 9 | Pips, double-chain tutorial flag | `LVL-03-05` | Circuit-dependent chains. |
| `LVL-03-05` | `LVL-03-04` clear | `ECHO-17` | 17 | 11 | Pips, `JRN-009`, Sleeper map light, lift path | `LVL-03-06` | Sleeper wakes. |
| `LVL-03-06` | `LVL-03-05` clear | `ECHO-18` | 18 | 13 | Pips, `JRN-010`, CH-04 unlock, story after | `LVL-04-01` | Chapter 3 milestone; truth revealed. |
| `LVL-04-01` | CH-04 unlocked | `ECHO-19` | 19 | 11 | Pips, Undercore gate card | `LVL-04-02` | Polarity Lock Gates introduced. |
| `LVL-04-02` | `LVL-04-01` clear | `ECHO-20` | 20 | 11 | Pips, flashback card, spectacle vista unlocked | `LVL-04-03` | Spectacle; no new rule. |
| `LVL-04-03` | `LVL-04-02` clear | `ECHO-21` | 21 | 13 | Pips, all-verbs remix flag | `LVL-04-04` | Mastery remix. |
| `LVL-04-04` | `LVL-04-03` clear | `ECHO-22` | 22 | 6 | Pips, five engine lanterns lit, `JRN-011` | `LVL-04-05` | Relax; character closure. |
| `LVL-04-05` | `LVL-04-04` clear | `ECHO-23` | 23 | 14 | Pips, engine ring alignment | `LVL-04-06` | Six-node engine; no fail from order except rewind. |
| `LVL-04-06` | `LVL-04-05` clear | `ECHO-24` | 24 | 9 | Pips, ending choice, `EPI-001/002/003`, post-game map | Post-game: Echo cleanup and Replay Final Choice | All 24 Echoes obtainable before the choice; the 24th can be collected in this room before stepping on the Choice Dais. |

**Pacing checks:**
- **No forced grind:** no resource repeat, no timer, no daily cap; every unlock is one completion away.
- **No soft lock:** a room can always be retried from its start or last lantern; a completed level is never re-locked; all required goals are reachable by validation; Echoes persist.
- **No negative balance:** there is no balance to go negative; Echo IDs are a set, count 0..24; `max(0, min(24, uniqueValidIds))` clamp in save load.
- **No dead end:** the next chapter/level is always indicated on the map; if an Echo is missed, post-game cleanup and the choice screen's live count make recovery clear.
- **Free-player completion:** the game is premium with one purchase and no other paywall; even if a free demo is later added, it cannot contain a purchase gate inside the story. No ending, Echo, pip, hint or level is ever sold. Every owner can finish all 24 rooms and all three endings (third ending via free exploration).
- **Paid convenience:** `N/A — no shop, no paid hints, no boosters, no cosmetics store.`
- **Endowed progress / visible progress:** map shows all four chapter nodes from the start (locked silhouettes with names after first glimpse), Echo count `x/24` from the first pickup, and the next unlock always visible. The 2nd Echo in each chapter (around 25–50% chapter progress) lights a map landmark, giving a mid-chapter milestone.

## 4. Unlock schedule

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UL-01` | Chapter 1 Cinderworks + rooms `LVL-01-01..06` | New Game (default) | 0 | Main Menu Continue/New Game; chapter card | Immediate entry, autonomy. |
| `UL-02` | Polarity switch + Grip tutorial | Start of `LVL-01-01` | 0 | On-screen prompt; glyph on Mags | Quick competence. |
| `UL-03` | Memory Journal | Available from Main Menu and Pause from first launch | 0 | Journal button shows empty count `0/24` and locked cards | Ownership/curiosity. |
| `UL-04` | Chapter 2 Driftmarket + rooms `LVL-02-01..06` | Complete `LVL-01-06` | 0 | Map silhouette of drifting district + `"Complete The Engine Wakes"` | Goal gradient, next step clarity. |
| `UL-05` | Chapter 3 Far Reaches + rooms `LVL-03-01..06` | Complete `LVL-02-06` | 0 | Map silhouette + `"Complete City of Cores"` + Vey's invitation | Mystery/curiosity. |
| `UL-06` | Chapter 4 Undercore + rooms `LVL-04-01..06` | Complete `LVL-03-06` | 0 | Map lift silhouette + `"Complete The Archive's Bargain"` | Anticipation/climax build. |
| `UL-07` | `A Lattice of Many Poles` choice option | Derive `echoesCollected.length == 24` at `LVL-04-06` | 0 | Choice card always visible; locked state shows `"Find all 24 Memory Echoes (x/24)"` with Journal link, no timer/purchase | Autonomy/earned synthesis. |
| `UL-08` | Post-game: Replay Final Choice + map Echo cleanup | Complete `LVL-04-06` with any ending | 0 | Ending screen buttons and map Echo markers | Closure/replay autonomy. |

**Day 1 / Day 7 / Day 30 journey (not time-gated; illustrative pacing for a 3–4 hour game):**

| Day | What the player likely does | What they feel | What they see | Need served | KPI to watch (`ASM`) |
|---|---|---|---|---|---|
| Day 1 | Starts New Game; completes CH-01 (6 rooms, 30–45 min) and maybe 2–3 rooms of CH-02. | Curiosity -> competence -> surprise at The Engine Wakes; may stop at chapter boundary. | Foundry lights, first Echoes, map second chapter card, Story Results and autosave; no daily popup. | Competence, curiosity, calm. | Tutorial completion, CH-01 completion rate, first-session length, Thank You Test. |
| Day 7 | Returns when convenient; finishes CH-02–CH-03, reaches `LVL-03-06` truth reveal and likely CH-04; 2–3 hours total. | Relatedness with Nim & Orla, insight at the truth, growing autonomy. | City cores aligned, archive constellation, Undercore lift, Echo count roughly 12–20/24. | Relatedness, insight, autonomy. | Session frequency (choice, not streak), CH-03 completion, hints/rewinds per room, Echo discovery rate. |
| Day 30 | Finishes `LVL-04-06`, chooses an ending, optionally returns for missing Echoes and the balanced ending. | Closure, pride, reflection; a reason to return by choice, not pressure. | Ending illustration, `EPI` card, post-game map Echo markers, Replay Final Choice. | Autonomy, closure, completion. | Game completion rate, ending distribution, post-game Echo cleanup rate, review sentiment/Thank You Test. |

## 5. Upgrades, collection and restoration

**Upgrade tree:** `N/A — no upgrades, no stat progression, no purchases; Mags's abilities are earned by story/level teaching only.` The six mechanics unlock as tutorial knowledge (not as a power tree): `MECH-001/002/003` in `LVL-01-01`; `MECH-002/003` repulsion in `LVL-01-02`; `MECH-006` Lark in `LVL-01-03`; `MECH-004` in `LVL-01-04`; `MECH-005` in `LVL-01-06`; paired/city/sleeper behaviours in CH-02/CH-03. No ability is gated by Echoes, payment or RNG.

**Collection / restoration table:**

| Collection ID | Items | How shown | Progress visibility | Reward | Missable? | Recovery |
|---|---|---|---|---|---|---|
| `COL-01` | 24 Memory Echoes (`ECHO-01..24`) | 24 slots in Memory Journal, 4 per chapter; map shows chapter `x/6` and total `x/24` | Partial from first pickup; empty slots visible from start | Lore card + Journal art + balanced ending when 24/24 | Never permanently: any level is replayable | Post-game Echo cleanup markers on map; choice screen shows count and link to Journal. |
| `COL-02` | 24 Resonance pip sets (max 3 per level) | Result screen pips; Journal per-level pip summary | After each level; chapter total shown | Pride/mastery only; no currency or power | No — replay any room | Replay from map; pips overwrite only upward (max kept). |
| `COL-03` | 3 ending cards (`EPI-001..003`) | Journal ending shelf; ending screen | Slot silhouettes visible from start, names revealed after first ending | Closure; art card; Replay Final Choice | No — Replay Final Choice always available after first clear | Choose another ending from saved pre-choice snapshot. |
| `COL-04` | 11 story/journal cards (`JRN-001..011`) | Journal chapter tabs | Visible silhouettes from start | Lore replay of seen beats | No | Replay levels/story via Journal or map. |

**World restoration:** every level clear changes at least one visible element (lantern, bridge, shelf, map vignette) per `narrative.md` §7; chapter milestones change world layers and map overlays. These are presentation flags derived from completed level IDs, not separate currency.

## 6. Anti-exploit and integrity

| Risk | Rule / implementation | Test |
|---|---|---|
| Echo duplicate claim | Echoes stored as a set of stable `ECHO-NN` IDs; claiming an existing ID is a no-op; count is derived from unique valid IDs clamped 0..24. | `TC-PROG-003` |
| Interrupted save during claim | Echo pickup marks in-memory set and queues an atomic save; level result also saves; if the process dies before save, the Echo can be re-collected, never duplicated; after save, reload preserves it. | `TC-PROG-003`, `TC-SAVE-002` |
| Rewind removes Echo | Echoes live outside the checkpoint snapshot and are never decremented by rewind/reset. | `TC-MECH-010`, `TC-PROG-003` |
| Save tamper | Single-player local game; no leaderboards or online trust. Loader validates types, ranges, known level/Echo IDs; unknown IDs ignored; count clamped; no code execution from save; no negative or >24 possible. | `TC-SAVE-003` |
| Device clock | No time-based unlock, energy, streak, daily gift or offline earnings; clock changes have zero effect. | `TC-PROG-001` |
| Third-ending bypass | `balancedUnlocked` is derived only from 24 valid unique Echo IDs; no debug flag in release; no purchase field; choosing the option re-checks count at confirm. | `TC-PROG-004` |
| Double pips / pip loss | Pips per level stored as max(previous, new); replay never lowers a stored best; result count-up uses stored value. | `TC-PROG-002` |
| Negative / overflow | No numeric currency. Echo count computed with bounds; pip 0..3; chapter 1..4; ending enum; invalid save falls back to `.bak` or defaults. | `TC-SAVE-003` |
| Dominant strategy / inflation | No economy to inflate; optional pips cannot be bought or farmed; Echoes are fixed authored placements; hints cost nothing and do not block pips. | `TC-LVL-005` |

**Economy simulator:** `N/A — no currency, prices, drops, timers, sinks or purchases exist, so an economy simulator and 10,000-session runs are not applicable (Standard preset simulator trigger not met).` Progression integrity is still covered by deterministic unlock/persistence tests `TC-PROG-001..004` and save tests `TC-SAVE-001..005`.

## 7. Acceptance criteria

- [x] Every resource/collectible has an ID and a test (`RES-01`/`RES-02`; `TC-PROG-003/004`).
- [x] Whole-game progression table covers all 24 launch levels through the ending.
- [x] Full completion with all three endings is achievable without any purchase or paid convenience (premium single purchase; no other paywall).
- [x] Negative balances, duplicate claims, interrupted claims and clock manipulation are handled by design; clock has no gameplay role.
- [x] Unlock schedule shows day-1/day-7/day-30 player journeys and what is visible before each unlock.
- [x] Simulator run counts are `N/A — no economy or ads`; deterministic progression tests are specified.
- [x] Every progression mechanic has a Psych Rationale and evidence strength (`§1`, `§4`).
- [x] No progression rule violates `references/ethics.md` hard rules 1–5: no paid randomness, no gambling look-alike, no fake urgency, no pay-to-win, no paywalled completion.
- [ ] Progression tests executed in a build — **HOLD** until build exists; no measured pass claimed.

**Compliance note:** the design avoids inventing currencies, fake scarcity, daily-login pressure or grind. Memory Echoes are free, discoverable, non-spendable and recoverable; the third ending is earned by attention, never bought.

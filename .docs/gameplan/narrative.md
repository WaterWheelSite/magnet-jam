# Narrative and World — Magnet Jam: The Invisible Kingdom

Owning module: `narrative-and-world.md`. Story is delivered in short, skippable two-line beats over authored rooms; the world visibly changes as Mags repairs it. All exact text below uses localization keys in production (`story.stb_nnn.line1/line2`); English source lines are shown for edit and length validation.

## 1. Premise, player role, tone and world rules

**Premise:** Ferrum is a world of floating factory districts, market islands, mountain shards and old observatories held together by **The Lattice**, an invisible magnetic network built by the ancient **Latticewrights**. The Lattice does not only hold metal; it threads memories and identities between the people and Magnet Souls who live on it. Mags, a tiny two-pole spark, wakes in the abandoned **Cinderworks** foundry, discovers his attraction/repulsion powers, and accidentally wakes **The First Engine** — causing **The Unthreading**, a slow loss of magnetic balance that tears districts apart. To mend it, Mags crosses four drifting regions, reconnects communities and Magnet Souls, and learns that the Latticewrights deliberately split the network to keep **The Unison** asleep: a buried magnetic consciousness that wakes if every pole is pulled into one.

**Player role:** Mags, a small creature seen as an unlikely repairer. The player is not a soldier or chosen monarch; they are a neighbour who can change a room's relationships.

**Tone:** Warm, tactile, gently funny, never cynical. Stakes are big (a world drifting apart) but handled with kindness: no on-screen death, no gore, no cruel villain, no shame. Vey is an antagonist by position, not by malice. The Unison is a sleeping natural force, not a demon. Endings are bittersweet or hopeful, never "game over" punishment.

**World rules (hard canon):**
1. Every charged thing has a polarity: Crimson `+` or Azure `−`. Opposite attracts; matching repels. Inert metal is not moved by the field.
2. Mags can switch his active polarity; his passive Aura is read by Magnet Souls, who cannot be gripped or yanked like crates.
3. The Lattice connects metal, places, memories and identities. Physical repair visibly restores memory/life to a region.
4. The Latticewrights split the Lattice into many poles and built the Great Repulsion to keep The Unison from waking. The Unison stirs when all force converges into one pole.
5. Mags's journey changes the rule from "reconnect everything" vs. "keep everything apart" to a third possibility: a Lattice of many poles, close enough to hear each other, separate enough to stay themselves.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Mags** | Player character; tiny two-pole spark | Wants to mend what he broke but acts before thinking; flaw: assumes closeness is always the answer; change: learns that healthy distance is also care and chooses a lattice of many poles. | Earnest, curious, tactile, a little impulsive; speaks in short, wondering lines. | Palm-sized round creature, half Crimson `#FF5A4E` and half Azure `#35C8FF` enamelled body split by a curved brass seam, two bright eye-lights, stubby magnetic hands/feet, small spring antenna; 48 px-at-1080p readable silhouette, 5 px outline. | Hums when near charged metal; taps his seam before switching; bounces on his heels when a Mechanism wakes. | `SFX-MAG-004` (switch Crimson), `SFX-MAG-005` (switch Azure), `SFX-MAG-013` (happy), `SFX-MAG-014` (soft rewind) |
| `CH-02` | **Rivet** | Guide and caretaker of the Cinderworks; old foundry keeper | Wants to keep Mags safe by hiding the engine's history; flaw: overprotects and withholds truth; change: apologizes and trusts Mags with the whole story. | Dry, warm, practical, fond of small routines; calls Mags "little spark". | Bent brass dragonfly-like caretaker robot, one lantern eye, riveted apron, one slightly drooping wing, toolbox satchel; warm amber glow `#FFD166`. | Wipes his lens, taps a loose rivet when nervous, gives directions with a gentle wave. | `SFX-SOUL-001-v1..v3` (talk), `SFX-SOUL-002` (acknowledge) |
| `CH-03` | **Lark** | Shy metallic bird; Magnet Soul and recurring companion | Wants a safe flock and a steady friend; flaw: bolts whenever Mags switches too fast; change: learns to follow through changes and trusts Mags's steadiness. | Shy, observant, curious, playful once calm. | Small brass-and-enamel bird, round body, blue glass chest `#35C8FF`, hinged tail feathers, tiny magnet feet, a small red `+`/blue `−` wing-tip pattern. | Perches, tilts head, hops toward steady opposite polarity, fans tail when calm, hides face with wing when startled. | `SFX-SOUL-003-v1..v3` (chirp), `SFX-SOUL-004` (startle), `SFX-SOUL-005` (happy) |
| `CH-04` | **Nim & Orla** | Opposite magnetic duo; reunion puzzle and recurring friends | **Nim** wants closeness and excitement but pushes too hard; flaw: treats distance as rejection; change: learns to sit beside someone. **Orla** wants calm and space but withdraws completely; flaw: treats closeness as danger; change: learns that a seat nearby is not a merge. | Nim: excitable, chatty, affectionate. Orla: reserved, wry, protective. They speak as a pair, finishing each other's lines. | Nim: round brass-orange `#FF8A5B` body, Crimson `+` diamond crest, bouncy spring feet. Orla: taller blue-steel `#4A7BD0` body, Azure `−` bar crest, smooth slate feet. Both have small glowing seams and distinct silhouettes. | Nim bounces and leans in; Orla folds arms and leans back; seated together their hums alternate into a chord. | `SFX-SOUL-006-v1..v2` (Nim hum), `SFX-SOUL-007` (Nim joy), `SFX-SOUL-008-v1..v2` (Orla hum), `SFX-SOUL-009` (Orla joy) |
| `CH-05` | **Archivist Vey** | Keeper of the Far Reaches and last Latticewright custodian; not a villain | Wants to keep The Unison asleep at any cost; flaw: chose separation over trust and hid the truth; change: guides Mags to find a better way and accepts being proven incomplete. | Measured, tired, precise, dryly kind; speaks in archive metaphors. | Tall thin clockwork archivist in a slate-blue coat, four small brass lens-eyes on a rotating collar, long ribbon-like arms, a lantern-key staff; cool blue-grey with brass accents. | Turns a lens to inspect Mags; taps staff twice before revealing a memory; softens her collar lenses when moved. | `SFX-SOUL-010-v1..v3` (talk), `SFX-SOUL-011` (acknowledge) |
| — | **The Unison** | Buried force, not a speaking character | Wants to pull every memory into one. It has no dialogue and is never shown as a monster; it is a slow pulse and a pressure in the world. | N/A — natural force. | A vast sleeping eye-like pressure in deep amber/indigo layers beneath the Undercore; appears only as an ending illustration and distant pulse. | A slow 12-second breathing pulse in the world background as the engine aligns. | `SFX-SOUL-012` (Sleeper rumble), `SFX-SOUL-013` (Unison pulse) |

**Cast rules check:** every speaking character has a want, a flaw and a change; no character begs, scolds or makes the player feel guilty. Characters appear in animation and sound tables (`animation-audio.md`).

## 3. Story arc

| Story IDs | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001`, `STB-002` | Hook — waking and meeting Rivet | `LVL-01-01`, CH-01 | Foundry lights flicker on as Mags crosses the first room; first bridge of trust with Rivet. | Wonder, safety, curiosity. |
| `STB-003` – `STB-005` | Setup — learning the rules and meeting Lark | `LVL-01-03` – `LVL-01-05`, CH-01 | Perches light, cogs turn, factory lanes warm from grey to brass; Mags sees that machines "remember". | Companionship, competence, calm before the accident. |
| `STB-006` – `STB-008` | Inciting incident — The Engine Wakes | `LVL-01-06`, CH-01 | Engine rings spin, catwalks rise, the factory lifts; sky cracks with drifting fragments and The Unthreading begins. | Surprise, responsibility without shame, resolve. |
| `STB-009` – `STB-018` | Rising action — Driftmarket and its people | `LVL-02-01` – `LVL-02-06`, CH-02 | Bridges re-thread, lantern pairs relight, Nim & Orla's arch reunites, city cores align and the district stops drifting; Vey sends an invitation. | Relatedness, insight, momentum; midpoint question "what was the Lattice for?" |
| `STB-019` – `STB-026` | Midpoint twist cascade — the Great Repulsion's purpose | `LVL-03-01` – `LVL-03-06`, CH-03 | Archive shelves align and reveal the Latticewrights' history; Sleeper wakes and opens the path; Vey reveals The Unison and the deliberate split. | Reframes the Unthreading: separation was protection, not only damage. Moral tension, trust. |
| `STB-027` – `STB-029` | Climax preparation — the held breath and reconciliation | `LVL-04-02`, `LVL-04-04`, CH-04 | Flashback vista shows the first Great Repulsion; engine lanterns relight; Rivet apologizes; friends gather. | Compassion for the past, forgiveness, relatedness. |
| `STB-030` – `STB-032` | Climax — The Last Polarity | `LVL-04-06`, CH-04 | Engine rings align; the three-way choice is made; sky and Lattice change to match the chosen ending. | Autonomy, awe, closure. |
| `EPI-001` – `EPI-003` | Epilogue and post-game | `SCR-END-01`, ending screen | One Pull, Many Repels or A Lattice of Many Poles visual state; Memory Journal gains ending card; Replay Final Choice unlocks. | Warmth, reflection, Thank You Test. |

**Midpoint twist placement:** the seed is planted at `LVL-02-06` (`STB-018`, exactly 50% of 24 levels), recalled at `LVL-03-02` (`STB-021`) and confirmed at `LVL-03-06` (`STB-024..026`). It reframes the Unthreading from "Mags broke the world" to "Mags broke a protective separation" and sets up the final question. The climax (`LVL-04-06`) uses every mechanic the player has mastered: Grip, switch, chain, polarity gates, echoes, and the final three-way choice.

## 4. Story delivery table

All beats are skippable (Continue/Skip prompt; `Esc`/East skips; skip state saved in Journal). Text is two short lines maximum. "Difficulty pairing" names why the beat sits at that point (after/before the room's challenge).

| Story beat ID | Level or screen | Character / line | Exact text (two short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `LVL-01-01` before | Mags | "Something hums inside me. Is that... me?" / "Tiny gears. Big room. One very bright door." | Yes | Wonder and hook | Before the first tutorial step. |
| `STB-002` | `LVL-01-01` after | Rivet | "Careful, little spark. This foundry likes to keep what it catches." / "Name's Rivet. I keep the quiet things running." | Yes | Safety and guide | After the first easy win. |
| `STB-003` | `LVL-01-03` before | Mags | "A bolt-bird! Hello, shy thing." / "It likes your blue glow. Switch, and it may bolt." | Yes | Curiosity | Before Lark's first Aura puzzle. |
| `STB-004` | `LVL-01-04` before | Rivet | "Opposites pull. Matching colors push. You already know the rule." / "The ceiling's magnetic. Stick close, and don't look down." | Yes | Confidence | Before the first vertical Ride room. |
| `STB-005` | `LVL-01-05` before | Mags | "The factory feels warmer when the machines remember their work." / "Every cog here used to hold hands with another." | Yes | Calm and theme | Before the first Relax room. |
| `STB-006` | `LVL-01-06` before | Mags | "There it is. The First Engine. It's been asleep for a long, long time." / "Maybe it just needs one friendly pull." | Yes | Anticipation | Before Chapter 1's chain climax. |
| `STB-007` | `LVL-01-06` mid (engine lever) | Mags | "Oh. That was louder than I meant." / "The walls are... lifting. Did I break the sky?" | Yes | Surprise without shame | At the engine's wake moment, after the chain is solved. |
| `STB-008` | `LVL-01-06` after | Rivet | "The Lattice is unthreading. Whole districts are drifting loose." / "We follow the hum. Come on, little spark." | Yes | Resolve and next goal | After Chapter 1 completion. |
| `STB-009` | `LVL-02-01` before | Mags | "The market islands used to be one street. Now they wave from far away." / "A bridge is only a promise with bolts on." | Yes | Longing | Before the first Driftmarket bridge. |
| `STB-010` | `LVL-02-02` before | Rivet | "These lanterns carry bits of people's days. Touch one and it hums back." / "The Lattice doesn't just hold metal. It holds memories." | Yes | Wonder and lore | Before the pair-pedestal room. |
| `STB-011` | `LVL-02-03` before | Mags | "The bolt-bird followed us! It only panics when your glow changes." / "Stay steady, friend. I'll go slow." | Yes | Care | Before Lark's advanced steady-glow room. |
| `STB-012` | `LVL-02-04` before | Mags | "Two little magnets, always rolling apart. Nim and Orla miss each other." / "They think staying close means colliding. Maybe there's another way." | Yes | Empathy | Before the Nim & Orla hard room. |
| `STB-013` | `LVL-02-04` mid (Resonance) | Nim & Orla | "See? A seat for each. Close enough to sing, far enough to breathe." / "Two notes can share a chord without becoming one note." | Yes | Insight and theme | At the Resonance peak, after both seats latch. |
| `STB-014` | `LVL-02-04` after | Nim & Orla | "We forgot how to sit beside each other. Thank you, little spark." / "The old bridge wakes. Listen, it remembers its shape." | Yes | Gratitude | After the hard relatedness room. |
| `STB-015` | `LVL-02-05` before | Mags | "From up here, every floating island is holding its breath." / "Take your time. The view isn't going anywhere." | Yes | Calm | Before the Chapter 2 Relax room. |
| `STB-016` | `LVL-02-06` before | Rivet | "The city's cores are pulling every which way. No wonder it's dizzy." / "Pair them, blue with red, and the whole city can breathe." | Yes | Focus | Before City of Cores. |
| `STB-017` | `LVL-02-06` mid (first pair) | Mags | "One core pair sings. The lanterns along the street flicker awake." / "Keep going. The city is remembering its own name." | Yes | Momentum | After the first core pair; encourages the second. |
| `STB-018` | `LVL-02-06` after | Vey | "You have a light touch with other people's anchors, little spark." / "Come to the Far Reaches. There is a thing you should know." | Yes | Mystery, midpoint hook | After Chapter 2 completion (50% point). |
| `STB-019` | `LVL-03-01` before | Mags | "The Far Reaches are cold, quiet, and very good at keeping secrets." / "Every leap here says: sometimes you must push away to move forward." | Yes | Theme and anticipation | Before the long repel room. |
| `STB-020` | `LVL-03-03` before | Vey | "The Latticewrights built the Lattice to hold Ferrum close." / "Then they built the Great Repulsion to hold something else down." | Yes | Revelation | Before the lore-heavy Relax room. |
| `STB-021` | `LVL-03-02` after | Mags | "This bridge was made of linked memories. It still knows how to reach." / "One pull travels down the chain. The whole bridge listens." | Yes | Insight | After the bridge-chain room; recalls the midpoint question. |
| `STB-022` | `LVL-03-05` before | Mags | "A sleeping machine with four empty sockets. It lost its pieces." / "Bring them home. Gently. Even big things like to be whole." | Yes | Tenderness | Before the Sleeper room. |
| `STB-023` | `LVL-03-05` mid (awake) | Sleeper | "Warm. Connected. I remember the weight of the world." / "Beneath us, something is turning over in its sleep." | Yes | Awe and gentle unease | When the Sleeper wakes; deepens the mystery. |
| `STB-024` | `LVL-03-06` before | Vey | "The Unison sleeps below. If every pole becomes one, it wakes hungry." / "We split the Lattice so nothing could pull everything into itself." | Yes | Truth and reframe | Before the Expert archive finale. |
| `STB-025` | `LVL-03-06` mid (after second dock) | Mags | "Then why does everyone feel so lost?" / "Because distance protects you. It does not keep you warm." | Yes | Moral tension | Mid-room, after the second dock; no new fail pressure. |
| `STB-026` | `LVL-03-06` after | Vey | "The First Engine can still choose. Join all, or keep worlds apart." / "I have kept the lid on for centuries. Perhaps you can find a better way." | Yes | Hope and trust | After Chapter 3 completion. |
| `STB-027` | `LVL-04-02` before | Latticewright | "Push the mountain away from the well. Hold it there, together!" / "The first Great Repulsion was not cruelty. It was a held breath." | Yes | Compassion for the past | Before the Spectacle flashback room. |
| `STB-028` | `LVL-04-04` before | Rivet | "I hid the engine's history to keep you safe. I should have trusted you." / "You were never just a spark, Mags. You were a question." | Yes | Reconciliation | Before the pre-finale Relax room. |
| `STB-029` | `LVL-04-04` mid | Mags | "Whatever you choose, we choose it beside you. Not merged. Beside." / "Nim and Orla are humming the same tune in two different keys." | Yes | Relatedness, thematic answer | After two lanterns are relit; before the finale. |
| `STB-030` | `LVL-04-06` before | Mags | "Three ways to hold a world. Pull it all close. Push it all apart." / "Or teach every pole to keep its note." | Yes | Threshold | Before the final Expert room. |
| `STB-031` | `LVL-04-06` at `SCR-CHOICE-01` | Engine / Vey | "The Lattice is listening. What do you want, little spark?" / "Close? Apart? Or something nobody has tried?" | Yes | Autonomy | After all engine goals are active; before the choice. |
| `STB-032` | `LVL-04-06` after ending choice | Mags | "It was never about choosing one force forever." / "It was about knowing when to hold on, and when to give room." | Yes | Closure and theme | After any ending, before epilogue card. |

**Voice/sound:** no voice-over in v1.0; text beats have optional soft UI sounds (`SFX-UI-019` advance) and light character vocal-like hums tied to speaker (`SFX-SOUL-001/003/006/008/010`). Captions equal the displayed text, so no audio-only meaning is lost.

## 5. Endings and epilogues

| Epilogue ID | Ending name | Unlock condition | Closing lines (two short lines) | What the world looks like | Thank You note |
|---|---|---|---|---|---|
| `EPI-001` | **One Pull — Reconnect Everything** | Choose One Pull at `SCR-CHOICE-01` (always available) | "Every island returns to one bright center." / "Ferrum is whole. Beneath it, a single eye opens." | All Lattice threads converge into one warm white-gold hub; islands crowd into a single glowing continent; lanterns blaze; in the deep, one huge eye opens slowly and the world holds its breath. | "You chose closeness. The world is whole and changed; the next chapter belongs to everyone." |
| `EPI-002` | **Many Repels — Preserve Separation** | Choose Many Repels at `SCR-CHOICE-01` (always available) | "The islands keep their distance, and their songs." / "Mags keeps travelling, a small bridge between them." | The Lattice stays split into gentle blue and red arcs; islands orbit apart but every lantern is lit; Mags walks a small bridge with Lark, Rivet, Nim and Orla waving from different islands. | "You chose protection. Nothing is lost; the world is safe and still learning how to visit." |
| `EPI-003` | **A Lattice of Many Poles — The Balanced Chord** | Choose A Lattice of Many Poles, enabled only when `echoCount == 24` at `SCR-CHOICE-01` | "Every island keeps its note, and all of them are heard." / "The Unison sleeps. Ferrum has learned a new chord." | The Lattice becomes a braided pattern of alternating Crimson/Azure threads linking every island in paired chords; communities can travel and return; the Unison's eye stays closed and calm beneath a woven gold-and-blue seal. | "You listened to every memory. Ferrum is connected without being consumed; there is room for every note." |

**Ending rules:** none is labelled "bad" or "wrong"; two are bittersweet and one is hopeful synthesis. `One Pull` and `Many Repels` are always available. `A Lattice of Many Poles` requires all 24 Memory Echoes (`ECHO-01..24`), never a purchase, and the locked text states the exact count and points to the Memory Journal. After any ending, `SCR-END-01` offers `Replay Final Choice` (restores pre-choice save snapshot), `Memory Journal`, `Return to Map` (post-game Echo cleanup) and `Main Menu`. There is no epilogue ad, purchase prompt, rating prompt or notification.

## 6. Mystery boxes

| Chapter / world | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| CH-01 Cinderworks | "What is the First Engine for, and why does the Lattice hum?" | `LVL-01-01` (hum, bright door); `LVL-01-05` ("hold hands") | `LVL-01-06` (engine wakes, Unthreading) | `LVL-03-05` (Sleeper: "weight of the world"), `LVL-03-06` (Vey's explanation) |
| CH-02 Driftmarket | "Why do the floating districts drift apart, and what do the lanterns remember?" | `LVL-02-01` (used to be one street); `LVL-02-02` (lanterns hum) | `LVL-02-04` ("two notes share a chord"), `LVL-02-06` (Vey's invitation) | `STB-024`–`STB-026`, `LVL-04-06` |
| CH-03 Far Reaches | "Who built the Great Repulsion, and what is it holding down?" | `LVL-03-01` ("very good at keeping secrets"); `LVL-03-03` (archive memory plates) | `LVL-03-05` (Sleeper's line), `LVL-03-06` mid | `LVL-04-02` (Latticewright flashback) and `LVL-04-06` endings |
| CH-04 Undercore | "Can a world stay connected without collapsing into one pole?" | `LVL-04-01` (alternating gates), `LVL-04-02` ("held breath") | `LVL-04-04` ("not merged, beside"), `LVL-04-06` pre-choice | `LVL-04-06` ending choice and epilogue (`EPI-001..003`) |

## 7. How the world visibly changes

| Milestone | Visible change in world and UI | Memory/lore unlocked | Level/state trigger |
|---|---|---|---|
| `LVL-01-01` complete | Foundry entry lantern brightens; floor guide-lines warm from slate to brass; title card on map becomes `Chapter 1` lit node. | `JRN-001` "Foundry Entry" in Memory Journal. | After first level result + save. |
| `LVL-01-03` | Lark's perch lights stay on in the Cinderworks map vignette; Lark silhouette joins map camp. | `JRN-002` "Bolt-Bird" card. | After level complete. |
| `LVL-01-05` | All cogs on Cinderworks map turn slowly; background layer near/far gain 10% warmth. | `JRN-003` "The Quiet Foundry" card. | After Relax room complete. |
| `LVL-01-06` (The Engine Wakes) | Map sky splits with drifting fragments; Ch2 Driftmarket lanes appear; chapter milestone transition plays (`ANM-RWD-012`); map music gains a distant echo layer. | Chapter 2 unlocked; `JRN-004` "The Unthreading" card. | Engine lever + result + story after. |
| `LVL-02-04` Resonance | Driftmarket arch re-threads; the two soul tokens sit side by side on the map; extra lantern string lights on map vignette. | `JRN-005` "Two Notes" card. | Resonance event + level complete. |
| `LVL-02-06` City stabilized | All Driftmarket islands align on map, bridge lines draw between them, bell tower lights; foreground layer gains floating lantern particles (still within particle cap). | Chapter 3 unlocked; `JRN-006` "The City Breathes" card. | `CityStable` + result + story after. |
| `LVL-03-02` / `LVL-03-03` | Archive shelves align in map vignette; constellation lines appear in the Far Reaches background (static star patterns in reduced motion). | `JRN-007`/`JRN-008` archive cards. | After level complete. |
| `LVL-03-05` Sleeper wakes | Archive lift platform rises on map, opening the path to L3-06; Sleeper's eye icon lights on map. | `JRN-009` "The Sleeper Remembers" card. | `SleeperComplete` + result. |
| `LVL-03-06` | Undercore lift appears on map; the Lattice threads underneath all chapters become visible as braided lines; Ch4 unlocked. | `JRN-010` "The Held Breath" card. | Chapter 3 complete + story after. |
| `LVL-04-04` Quiet Before | Five lanterns around the First Engine on map/Ch4 vignette relight; character tokens (Rivet, Lark, Nim, Orla, Vey) gather at the engine rim. | `JRN-011` "Beside, Not Merged" card. | Each lantern plate lit + level complete. |
| `LVL-04-06` ending | Ending illustration (`AST-END-001/002/003`) and map overlay change to the chosen ending; Memory Journal adds `EPI-001/002/003` card; `Replay Final Choice` button appears on ending screen; `EG-01..03` map overlay. | `EPI-001/002/003` card; post-game Echo cleanup on map. | Ending chosen + gate enter. |

All world-change cues are presentation-only and saved as level/ending flags; they never alter puzzle rules. Reduced-motion alternatives (static lights, constellation patterns, no travelling particles) are specified in `animation-audio.md`.

## 8. Story delivery format, state and continuity

**String-table format (CSV/TSV imported to Unity Localization):**

| key | en | speaker_id | max_chars | context |
|---|---|---|---|---|
| `story.stb_001.line1` | `Something hums inside me. Is that... me?` | `CH-01` | 72 | `LVL-01-01` pre-beat |
| `story.stb_001.line2` | `Tiny gears. Big room. One very bright door.` | `CH-01` | 72 | `LVL-01-01` pre-beat |
| `ui.story.continue` | `Continue` | `UI` | 16 | Story overlay primary |
| `ui.story.skip` | `Skip` | `UI` | 16 | Story overlay secondary; skips whole beat |
| `ui.story.replay` | `Replay in Journal` | `UI` | 24 | Journal control |

All 32 beats × 2 lines and epilogue lines follow `story.stb_nnn.line1/2`, `story.epi_001.line1/2`. No story text is baked into images; `art-assets.md` and `asset-engine.md` forbid lettering in story art. The full string table is exported from this table and validated: key exists once, `max_chars ≤ 72` per line, no missing speaker, no missing level mapping.

**Narrative state variables (save):**
- `seenBeats: string[]` — `STB-001..032`, `EPI-001..003`; affects Journal replay only, not gating.
- `chapterUnlocked: int` — 1..4 derived from completed levels; never decreased.
- `levelsCompleted: string[24]`, `echoesCollected: string[24]`, `pips: map<levelId, 0..3>`.
- `endingChosen: "none" | "pull" | "repel" | "balanced"`; `finaleCleared: bool`; `preChoiceSnapshotAvailable: bool`.
- `balancedUnlocked` is **derived**: `echoesCollected.length == 24`. It is never stored as a purchasable or hidden flag; the choice screen shows the live count.
- No hidden morality score, no dialogue tree, no companion approval meter, no choice consequences beyond the ending and epilogue card. This keeps the story honest and testable.
- Skipping a beat sets `seenBeats` (so it appears in Journal replay) and moves on; skipping never changes unlocks. Replaying a beat from the Journal is always allowed.

**Continuity validation rules:** beat IDs unique and exactly 32; every beat maps to an existing level/screen; every beat has exactly two quoted lines ≤72 English chars in the delivery table; `storyBefore/storyMid/storyAfter` in level data match the table and never place more than one beat per slot; all mysterious questions are planted, recalled and answered; the four endings' prerequisites match `economy.md`; text uses localization keys only; banned shame phrases ("you let them down", "failed", "disappointed") absent from story copy; character names/sounds match cast table and audio spec.

## 9. Tone acceptance criteria

- [x] Every speaking character has a want, flaw and change (`CH-01..CH-05`; The Unison is explicitly a force, not a speaking character).
- [x] Every beat maps to a level/screen, is skippable, has exactly two short lines ≤72 characters, and is listed in the story delivery table.
- [x] Each chapter's mystery box is planted, recalled and answered (`§6`, 4/4).
- [x] Story text is authored for localization keys; no text is baked into art.
- [x] Characters appear in animation and sound tables (`animation-audio.md`; IDs in cast table).
- [x] No guilt, shame, panic, gore or scary content beyond the 9+ family-friendly target; Vey is not villainised; all endings are respectful.
- [x] No paid ending, no purchase prompt, no ad, no notification, no time pressure.
- [ ] Final editorial and localization-style read by a second editor — **HOLD** until production/translation (`OQ-007`, `OQ-011`).

**Compliance note:** narrative implements the user's theme — "sometimes saving the world means bringing everything together; sometimes it means keeping things apart" — and resolves it with an earned third path. The story never promises retention/addiction or guilt-trips the player; the Thank You Test is explicitly satisfied by all three epilogues (`EPI-001..003`).

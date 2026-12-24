#!/usr/bin/env python3
"""Build animation-audio.md from structured specs."""
from pathlib import Path
from collections import Counter
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
OUT = DOCS / "animation-audio.md"

def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")

cat_counts = Counter(a["category"] for a in ANIMS)
L = []
L.append("# Animation and Audio — Magnet Jam: The Invisible Kingdom\n")
L.append("Owning module: `animation-and-audio.md`. This file owns every `ANM-*`, `SFX-*`, `MUS-*` and `HAP-*` specification. Reward timings, colour combo and pitch ladder are owned by `reward-map.md`; accessibility limits by `accessibility-localization.md`; UI components by `screens-and-ui.md`; art direction by `art-assets.md`. Standalone generation prompts for every animation sheet, SFX variant and music stem live in `asset-engine.md`.\n")
L.append("**Counts:** `%d` animation sheets (`Mags %d`, `Soul %d`, `Object %d`, `World %d`, `UI %d`, `Reward %d`) · `%d` SFX bases → `%d` variant outputs · `%d` music cues → `%d` stems · `%d` haptic patterns.\n" % (
    len(ANIMS), cat_counts["Mags"], cat_counts["Soul"], cat_counts["Object"], cat_counts["World"], cat_counts["UI"], cat_counts["Reward"],
    len(SFX), sum(len(s["variants"]) for s in SFX), len(MUSIC), sum(len(m["layers"]) for m in MUSIC), len(HAPTICS)))

L.append("## 1. Animation principles and 2.5D rules\n")
L.append("- **Communicate state, character, input or payoff.** Animations never delay logical state: simulation transitions happen on the fixed tick; presentation catches up within the specified duration and has a deterministic end state.\n- **Latency:** feedback begins within **100 ms** of input for every press/toggle/switch; button press transform starts on the press frame (`<=70 ms`), release spring `120-220 ms`.\n- **Timing:** anticipation -> action -> follow-through/overlap; squash/stretch on Mags, springs on UI; overlay/ambient motion never obscures gameplay.\n- **Interrupts:** every row defines an interrupt/cancel rule and an end state. No animation can leave Mags, a soul, a body, a button or a screen stuck half-played; presentation always reads the authoritative logical state.\n- **No over-animation:** ambient world layers and UI idle loops are subtle; gameplay readability and silhouette clarity outrank spectacle.\n- **2.5D depth on a 2D plane:** far layer parallax factor **0.15**, mid **0.40**, near **0.80**, foreground **1.20** (`ASM`). Ground contact shadow stays under each character/object; UI buttons travel exactly their bevel height on press (primary `10 px`, secondary/panel `8 px`, icon/card `6 px`, popup `12 px`, modal `14 px` at 1080p) and spring back with 4% overshoot over 140-200 ms. Lit top-left edges stay fixed; shadow direction never flips.\n- **2.5D sprite depth:** characters/objects are single 2D sprites with 4-layer build (soft shadow, body, highlight, rim light). There are no runtime 3D meshes or skeletal rigs in v1.0; animation is sprite-sheet/frame based plus transform/particle composition.\n- **Reduced motion:** replaces shake, zoom, flash, particle movement, expanding rings, parallax drift, ambient drift, button bounce and typewriter text with static pose/outline/colour cards/labels; see `§2.5`.\n- **Photosensitivity:** no more than **3 flashes per second**, no full-screen white flash, no rapid full-screen luminosity change; combo step 6 uses pale-gold particles over a calm base, not a white flash. See `accessibility-localization.md`.\n")

L.append("## 2. Animation specification (`ANM-*`)\n")
L.append("| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for a in ANIMS:
    L.append("| `%s` | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        a["id"], esc(a["target"]), esc(a["trigger"]), esc(a["desc"]), a["dur"], a["easing"], "Yes" if a["loop"] else "No",
        esc(a["layers"]), esc(a["interrupt"]), esc(a["reduced"]), esc(a["sound"]), esc(a["haptic"]), a["priority"]))
L.append("")

L.append("## 2.1 Required coverage map\n")
L.append("| Required category | Covered by | Coverage note |")
L.append("|---|---|---|")
L.append("| App and screen transitions | `ANM-UI-001`, `ANM-UI-002`, `ANM-UI-003`, `ANM-UI-004`, `ANM-UI-028`, `ANM-UI-030` | Every screen has fade in/out, boot reveal, menu/Journal/ending ambience. |")
L.append("| Menu and UI | `ANM-UI-004`–`ANM-UI-035` | Includes hover/focus, press, release, disabled/locked, toggle, tab, pip fill, progress, toast, tooltip via fade, panel/popup, list scroll, map nodes/path/avatar, tutorial hand/arrow, hint highlight, Echo Sense. |")
L.append("| Buttons and interactive UI state set | `ANM-UI-010` (idle shimmer), `ANM-UI-011` (hover/focus), `ANM-UI-012` (press down), `ANM-UI-013` (release spring), `ANM-UI-014` (disabled/locked), `ANM-UI-015` (toggle), `ANM-UI-016` (tab), `ANM-UI-029` (choice sigil) | Every button type uses the state set; press travel equals bevel height; focus ring static pulse-less; disabled has locked tap. |")
L.append("| Level map | `ANM-UI-005`, `ANM-UI-006`, `ANM-UI-007`, `ANM-RWD-012`, `ANM-WLD-001..016` | Node unlock, path draw, avatar move, chapter reveal, ambient layer loops. |")
L.append("| Gameplay objects | `ANM-OBJ-001`–`ANM-OBJ-020` | Every object has idle + action + spawn/remove or dock/lock/collect states. |")
L.append("| Characters | `ANM-MAG-001..012`, `ANM-SOUL-001..025` | Mags: idle, run, jump, fall, land, switch both polarities, grip, attached, repel, celebrate, rewind. Rivet, Lark, Nim, Orla, Vey, Sleeper, Unison: idle, appear/enter equivalents, happy/soft sad/surprised/mischief where used, exit/disappear via story card out. |")
L.append("| Feedback juice and colour combo | `ANM-RWD-001`–`ANM-RWD-006`, `ANM-UI-034`, `ANM-MAG-005/006`, `ANM-OBJ-003/006/008/011/012` | All six combo steps have exact VFX sheets; screen shake/zoom are code-driven camera offsets (0/1/2/4 px; 0 in reduced motion). |")
L.append("| Win and lose sequences | `ANM-RWD-007`, `ANM-UI-026`, `ANM-UI-027`, `ANM-UI-017`, `ANM-MAG-010`, `ANM-MAG-011` | Win timeline: 0-200 ms quiet dip, 200-900 ms bloom, 600-1800 ms pip reveal, buttons active; lose: 120 ms overlay, 0.35 s auto-rewind, <=1.0 s control. |")
L.append("| Tutorial | `ANM-UI-031`, `ANM-UI-032`, `ANM-UI-033`, `ANM-UI-024`, `ANM-UI-034` | Hand tap, arrow bounce, prompt in, target highlight, Echo Sense; static alternatives. |")
L.append("| Reward moments and milestones | `ANM-RWD-006`–`ANM-RWD-014` | Full Bloom, win, Echo, soul trust, Sleeper, city, chapter, ending commit, epilogue. No chest/daily gift exists (N/A). |")
L.append("| Ambient layers | `ANM-WLD-001`–`ANM-WLD-016` | Every world has far/mid/near/foreground loops with speeds/opacity caps; pauses on modal/pause. |")
L.append("| Haptics coverage | `HAP-001`–`HAP-008` | Map in `§5.5`; toggle in Settings; every haptic has non-haptic feedback. |")
L.append("")

L.append("## 2.2 Full palette / combo animation pairing\n")
L.append("Exact hexes, timings and reward rows are owned by `reward-map.md` §1; animation sheets use these pairings:\n")
L.append("| Step | Animation sheet | Sound note | Haptic |")
L.append("|---|---|---|---|")
L.append("| 1 Tug | `ANM-RWD-001` | `C5` (`SFX-MAG-006`/`SFX-UI-001`) | `HAP-001` |")
L.append("| 2 Dock | `ANM-RWD-002` | `D5` (`SFX-OBJ-002`) | `HAP-002` |")
L.append("| 3 Link | `ANM-RWD-003` | `E5` (`SFX-OBJ-006-v*`) | `HAP-003` |")
L.append("| 4 Chain | `ANM-RWD-004` | `G5` (`SFX-OBJ-006-v*` + `SFX-UI-010`) | `HAP-003` |")
L.append("| 5 Resonance | `ANM-RWD-005` | `A5` (`SFX-OBJ-005`/`SFX-OBJ-016`) | `HAP-004` |")
L.append("| 6 Full Bloom | `ANM-RWD-006` | `C6` (`SFX-OBJ-010` arpeggio) | `HAP-004`/`HAP-005` |")
L.append("")

L.append("## 2.3 Character animation sheet layout\n")
L.append("Every character row in `asset-engine.md` has exact frame size, frame count, columns/rows and timing. Summary: Mags sheets are `256x256` cells (idle/run/celebrate 8 frames in 4 columns; switch 6 in 3; launch 5 in 5); Rivet/Lark/Nim/Orla/Vey are `256x256` or `384x384` cells; Sleeper and The Unison are `1024x1024` art with `512x512` animation cells; all sheets are row-major, transparent cells, loop flag as declared. Story beats use the character's idle/talk/worry/warm poses from the sheet set, not bespoke rigs.\n")

L.append("## 2.4 Performance and pooling rules\n")
L.append("- **Runtime structure:** sprite sheets + `SpriteRenderer` frame animation (no runtime skeletal rigs, no per-frame animation allocations).`Animator` is avoided in gameplay hot paths; a lightweight `SheetAnimator` advances frames from the fixed tick, or presentation update using precomputed frame tables.\n- **Particle budget:** max **96** live particles / **24** simultaneous bursts in gameplay; pooled per FX prefab; combo step 6 uses 48 wedges but only one instance at a time; world foreground loops use <=16 particles at low opacity.\n- **Atlas limits:** UI atlases <=2048x2048 (4 px padding), icons <=1024x1024, per-chapter gameplay atlases <=2048x2048; world/ending layers are standalone textures (not atlased).\n- **Ambient loops:** pause when offscreen, paused, a modal/popup is open, or during story overlay; far/mid/near/foreground speeds capped in `asset-engine.md`; background layers update at <=30 Hz visual tick if needed.\n- **UI motion:** CSS-like transform/CanvasGroup tweens in code, no per-frame layout rebuilds; 9-slice sprites; focus transitions <=120 ms.\n- **Camera:** default no shake; small shakes only on combo step 4-6 / milestones, amplitude <=4 px, disabled in reduced motion; no zoom except optional camera frame on attach (disabled in reduced motion).\n- **Target:** 60 FPS with 30 FPS floor on low-end PC; animation/VFX contributes <=4 ms CPU/GPU on low-end (`ASM`, validate in `TC-PERF-002`).\n- **Pause/focus loss:** all sheet/particle/ambient animation stops; no catch-up burst on resume.\n")

L.append("## 2.5 Reduced-motion mode (exact list)\n")
L.append("Settings > Accessibility > **Reduced motion** removes or replaces:\n- Screen shake and camera zoom (no offsets), slow-motion payoff, hit-stop and scale pulses (`1.03x-1.16x` become static).\n- Expanding/contracting rings, orbiting particles, confetti, bloom wedges and trails: replaced by static 2-4 px outline, horseshoe/latch/check/tri-ring/star-seal/braid icons and a static colour card.\n- Parallax, ambient layer drift, foreground motes, lantern sway, snow/embers and UI idle shimmer: frozen poster frames or 180-degree static layers.\n- Button press travel/bounce, tutorial hand tap/arrow bounce, popup scale, list scroll bounce, typewriter text: instant state change or simple 120 ms opacity fade; story text appears fully at once.\n- Echo Sense scan ring replaced by static outlines/glyphs; broken-tether strain ticks replaced by a static amber notch.\n- Keep: sound, haptics (if enabled), colour changes paired with shape/text, and all logical timing (rewind <=1.0 s, result pips appear after 600 ms total, no information lost).\n- Every `ANM` row in `§2` has an explicit reduced-motion alternative; every `DM` row in `reward-map.md` has one too.\n")

L.append("## 3. Audio direction and character sound personality\n")
L.append("- **Mood:** cozy-industrial toy workshop — felt piano, marimba, celesta, glass bells, warm muted brass, soft upright bass, brushed shakers, gentle clock ticks. No harsh synths, no aggressive percussion, no horror textures.\n- **Tempo/key range:** menu 68-96 BPM; puzzle 72-96 BPM; climax 92-112 BPM; key C major / A minor / E minor with C-major pentatonic combo notes `C5-D5-E5-G5-A5-C6` up to `C7` (two octaves max), then reset.\n- **Mags:** small springy taps, bright C5/D5 polarity chimes, soft rubber-band tether, never a voice with words. **Rivet:** warm buzzing-brass blips and lens clicks. **Lark:** glass-and-brass chirps, flutter startle, happy three-note. **Nim:** bouncy warm hum (C4/G4); **Orla:** calm lower hum (A3/E4); together their hums form a chord. **Vey:** dry clockwork ticks, muted reed, precise cool bell. **Sleeper:** huge warm friendly hum; **The Unison:** deep slow non-threatening pulse.\n- **Mixing philosophy:** gameplay SFX (Grip, switch, dock, chain, souls) sit forward and dry; music sits under at −6 dB default; world ambience in `MUS`/ambient stems; quiet dips precede payoffs so the biggest chord is always the loudest moment of a level.\n")

L.append("## 4. Sound effects (`SFX-*`)\n")
L.append("Every base row lists its variant outputs; each variant has its own independent prompt in `asset-engine.md` (`SFX-...-v1..vN`). Single-variant rows use the base ID with no suffix. Loudness target for every SFX: peak below **−1 dBTP**, balanced to music at −16 LUFS integrated in the full mix (`ASM-018`).\n")
L.append("| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for s in SFX:
    var = f"{len(s['variants'])} ({', '.join(s['variants'])})" if len(s["variants"]) > 1 else "1 (single)"
    L.append("| `%s` | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        s["id"], esc(s["target"]), esc(s["action"]), esc(s["desc"]), var, s["length_ms"], esc(s["pitch"]), s["priority"], s["mix"], esc(s["sound_off"])))
L.append("")

L.append("## 5. Music system (`MUS-*`)\n")
L.append("| Music ID | Track / layers | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms / text) |")
L.append("|---|---|---|---|---|---|---|---|---|")
for m in MUSIC:
    layers = "; ".join(f"`{m['id']}-{ln}` ({ld})" for ln, ld in m["layers"])
    L.append("| `%s` | **%s** — %s | %s | %s | %s | %s | %s | %s | %s |" % (
        m["id"], esc(m["name"]), esc(layers), esc(m["when"]), esc(m["mood"]), m["bpm"], esc(m["key"]), esc(m["length"]), esc(m["loop_points"]), esc(m["fade"])))
L.append("")

L.append("### 5.1 Adaptive music and transitions\n")
L.append("- **Stems:** all stems for a cue share BPM/key/length and start sample-aligned; `base` always plays; additional stems fade in/out over 600 ms (200 ms for tension pulses) by state. Example `MUS-003 Cinderworks Morning`: `base` always; `pulse` fades in after the first successful dock in a room or when the player holds Grip for more than 1 s; `melody` fades in when all required goals are half active or after a chain completes, and returns to base after result/rewind. `MUS-004`: `marimba` enters on first goal; `lantern_choir` enters when both core pairs or Nim & Orla resonance are active. `MUS-005`: `low_strings` under tension/gate rooms; `glass_bells` after an Echo or archive shelf alignment. `MUS-006`: `engine_pulse` on Grip/chain movement, `swell` when all goals active; drops to base on rewind. `MUS-007` relax: base + warmth always (no tension layers). `MUS-008` choice: `swell` rises and falls gently, never pulses urgently.\n- **Transitions:** Menu -> Map crossfade 600 ms; Map -> Gameplay 500 ms (music starts at first playable tick); Gameplay -> Result: music ducks −8 dB over 150 ms, 200 ms quiet dip, `MUS-011` win stinger, then result bed/menu music at 600 ms; Gameplay -> Fail: duck −8 dB, `MUS-012` soft rewind cue, resume chapter music 500 ms after control returns; Chapter change: 250 ms dip, `MUS-014`, crossfade 600 ms into new chapter; Choice -> Ending: `MUS-008` resolves into `MUS-009` (balanced) or `MUS-010` (pull/repel) over 300 ms dip + 1200 ms fade.\n- **Silence rules:** short 150-300 ms music ducking dips precede payoff/milestone (owned by `reward-map.md` §3): `DM-007/008/013/014/015/018/019`; no other silence is forced. Story overlay ducks music −6 dB while text is on screen.\n- **Pause/focus loss:** music ducks −8 dB and freezes position while paused; mutes when window unfocused; resumes at saved level and position on return (no audio catch-up).\n")

L.append("## 6. Mixing, technical and sound-off\n")
L.append("| Mixer group | Default level | Content | Notes |")
L.append("|---|---|---|---|")
L.append("| Master | 0 dB | All | Final loudness target −16 LUFS integrated, true peak < −1 dBTP (`ASM-018`); limiter ceiling −1 dBTP. |")
L.append("| Music | −6 dB | All `MUS-*` stems | Ducked 6-8 dB under stingers/story; pause/focus handling. |")
L.append("| SFX | 0 dB (relative mix) | `SFX-MAG`, `SFX-OBJ` | Gameplay-forward; loop groups (Grip, chain, anchor, platform) capped so only one instance per group plays. |")
L.append("| UI | −2 dB | `SFX-UI` | Short, crisp; never masks gameplay cues. |")
L.append("| Characters/Ambient | −4 dB | `SFX-SOUL`, Sleeper/Unison pulses | Dialogue blips short; world pulses low and slow. |")
L.append("")
L.append("- **Ducking:** music dips 6 dB under story/win/chapter stingers with attack 100 ms / release 400 ms; gameplay SFX unaffected.\n- **Voice limit / priority:** max **24** simultaneous SFX voices; max 8 per category; priority order P0 (Grip/switch/dock/gate) > P1 (objects/souls) > P2 (UI ambience/character blips); when the limit is hit, steal the oldest lowest-priority voice; loop groups count as one voice; no more than 4 identical SFX bases within 100 ms.\n- **Pitch/variation rules:** repeated actions use the declared 3-5 variants with **2-4%** random pitch variation; combo notes climb C-major pentatonic `C5-D5-E5-G5-A5-C6` up to `C7` (two octaves), then reset; failure uses descending soft E4-C4, never harsh. Variant selection uses a deterministic shuffled bag so all variants play before repeats (no gameplay RNG involvement).\n- **Formats/import:** source 48 kHz 24-bit WAV (stereo music, mono SFX); build uses Ogg Vorbis for music/long loops and ADPCM/PCM for short SFX; normalize true peak ≤ −1 dBTP; loop metadata stored per looping clip; music/streaming stems loaded from Addressables chapter/shared audio groups; memory budget ≤120 MB audio on low-end PC.\n- **Audio focus handling:** Auto-pause on focus loss; duck −12 dB for 150 ms then mute; on focus return restore previous mixer levels, do not auto-resume gameplay until player presses Resume; pause music position and resume from same point.\n- **Loudness verification:** measure each cue and SFX in-engine with a loudness meter per platform; target −16 LUFS integrated / < −1 dBTP is `ASM-018` and must be confirmed by measurement before release (`TC-AUD-004`).\n- **Sound-off:** all critical audio cues have visual/text/haptic substitutes listed in the SFX table and reward rows; full game completable muted; Settings has independent Master/Music/SFX sliders and Haptics toggle; sound-off never removes information needed to solve a room.\n")

L.append("### 6.1 Haptics map (`HAP-*`)\n")
L.append("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch / non-haptic fallback |")
L.append("|---|---|---|---|---|---|")
for h in HAPTICS:
    L.append("| `%s` | %s | %s | %s | %s | %s; fallback: %s |" % (h["id"], esc(h["event"]), esc(h["pattern"]), esc(h["strength"]), esc(h["platform"]), esc(h["off"]), esc(h["non"])))
L.append("")
L.append("Haptics are never the only feedback; they are disabled by default on devices without rumble and can be turned off independently in Settings > Audio > Haptics. No haptic pattern exceeds 250 ms except the milestone swell (`HAP-005`).\n")

L.append("## 7. Audio asset list, sources and licences\n")
L.append("- Complete asset list and generation prompts: `asset-engine.md` Batch 5 (SFX) and Batch 6 (music). Every `SFX-*` variant and `MUS-*` stem resolves there; zero missing.\n- All Magnet Jam SFX and music are **NEW — project-owned** (commissioned or generated and reviewed) unless replaced by licensed library assets recorded in the licence register (`release-legal.md` §5). No copyrighted melody or existing game sound is permitted.\n- Fonts are source-only (`AST-FONT-001/002`, SIL OFL 1.1). No voice-over files exist; dialogue uses short instrumental/vocal-like character blips.\n- If generative audio tools are used, record tool, licence and platform disclosure (`POL-014`, `OQ-009`).\n")

L.append("## 8. Acceptance checklist\n")
L.append("- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off/reduced-motion substitute where relevant (`§2`, `§4`, `reward-map.md`).\n- [x] Every existing category has real `ANM` IDs: screens, buttons, gameplay objects, characters, win/fail, tutorial, ambient layers, reward (`§2.1`).\n- [x] Buttons have the full state animation set with exact ms timings and depth travel (`§2.1`, `§2.5`, `screens-and-ui.md` §8).\n- [x] Every background/foreground layer has an ambient loop ID (`ANM-WLD-001..016`).\n- [x] Every colour-combo step has its animation and pitch pairing (`§2.2`, `reward-map.md` §1).\n- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set (`§5`, `§6`).\n- [x] Loudness target and per-platform verification are stated (`§6`; `ASM-018`).\n- [x] Reduced-motion alternatives, photosensitivity limits and sound-off path are complete (`§2.5`, `§6`).\n- [x] Haptics have a map, toggle and non-haptic fallback (`§6.1`).\n- [x] Licences are recorded for every sound, track and font (licence register in `release-legal.md`; all new/project-owned plus OFL fonts).\n- [ ] Audio loudness, loop seams, variant rotation and animation frames are verified in a Unity build — **HOLD** until build (`TC-AUD-002..006`); no `MEASURED` claim is made.\n")
L.append("**Compliance note:** audio is friendly, tactile and non-punishing; no harsh alarms, no gambling/slot-reward sounds, no manipulative urgency and no voice-over pressure exist. All audio can be muted with full visual/text play; no cue is sold, ad-gated or chance-based.\n")

OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(ANIMS)} ANM, {len(SFX)} SFX bases, {len(MUSIC)} music cues, {len(HAPTICS)} haptics)")

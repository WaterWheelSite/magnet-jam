#!/usr/bin/env python3
"""Build test-notes.md from spec_tests.py."""
from pathlib import Path
from collections import Counter, defaultdict
from spec_tests import TESTS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
OUT = DOCS / "test-notes.md"

def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")

PREFIX_NAMES = {
    "MECH": "Mechanics, controls, tutorial, recovery", "UI": "Menus, navigation and UI", "LVL": "Levels, content and Echoes",
    "NAR": "Narrative, cast, endings", "PROG": "Progression and collection", "SIM": "Simulation, physics and determinism",
    "AI": "Magnet Soul AI", "AUD": "Animation, audio and haptics", "A11Y": "Accessibility, localization and photosensitivity",
    "ANL": "Analytics, privacy and consent", "SAVE": "Save, migration and persistence", "PERF": "Performance, platform and soak",
    "ETH": "Ethics and store compliance", "PT": "Playtesting", "REL": "Build/CI, debug strip and release plan",
}

by_prefix = defaultdict(list)
for t in TESTS:
    by_prefix[t["id"].split("-")[1]].append(t)

L = []
L.append("# Test Notes and Playtest Plan — Magnet Jam: The Invisible Kingdom\n")
L.append("Owning module: `qa-and-playtesting.md`. This file specifies **%d concrete test cases** (`TC-*`) plus the Greybox prototype protocol (Gate 4), Round 2 content/accessibility playtest, device/resolution matrices and release-gate evidence. Gate definitions and pass thresholds live in `references/quality-gates-and-validation.md`; priority definitions are P0–P3 there. **No test has been executed in a build at the time of this design package; all results are `HOLD`.**\n" % len(TESTS))

L.append("## 1. Coverage summary\n")
L.append("| Prefix | Area | Cases | Design purpose |")
L.append("|---|---|---:|---|")
for p in ["MECH","UI","LVL","NAR","PROG","SIM","AI","AUD","A11Y","ANL","SAVE","PERF","ETH","PT","REL"]:
    L.append(f"| `TC-{p}-*` | {PREFIX_NAMES[p]} | {len(by_prefix[p])} | {', '.join(sorted({x['priority'] for x in by_prefix[p]}))} priorities; see table §2 |")
L.append(f"| **Total** | | **{len(TESTS)}** | 86 ≥ 84 target (`REQ-035`); every applicable QA area covered. |")
L.append("")
L.append("**N/A areas:** ad placements, ad simulator, IAP/purchase flows, purchase restore, rewarded continue, daily rewards/streaks, notifications, parent gate, live-ops events — `N/A — premium one-time PC game with no ads, IAP, notifications, retention or live ops (DEC-010)`. Economy simulator is `N/A — no currency, prices, drops, timers or sinks; deterministic progression is covered by TC-PROG-001..004`. WebGL/Android/iOS device/browser tests are `N/A — Windows PC only (ASM-002)`.\n")

L.append("## 2. Test cases (`TC-*`)\n")
L.append("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for t in TESTS:
    L.append("| `%s` | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        t["id"], esc(t["reqs"]), esc(t["entities"]), esc(t["area"]), esc(t["pre"]), esc(t["steps"]), esc(t["expected"]), esc(t["type"]), t["priority"], esc(t["platform"])))
L.append("")

L.append("## 3. Test techniques and automation\n")
L.append("- **Requirement-based testing:** every `REQ-001..036` maps to at least one test in `registers/traceability.csv` and the §2 table; 86 tests cover all P0/P1 behaviour.\n- **Boundary values:** par/pip thresholds (threshold 6, one below 5, one above 7, rewind 1), Echo count 23 vs 24 for the third ending, tether range 6.0 m, switch lockout 0.15 s, attach radius 0.9 m, chain clamps 0/6 m, save size/cap, text 100/125/150%, contrast thresholds.\n- **State-transition testing:** `ST-BOOT..ST-ENDING`, Mags sub-states, soul FSM tables, consent Off→On→Off, save main/bak recovery, ending Replay Final Choice.\n- **Negative/error-path testing:** invalid level data, circuit cycle, corrupt save, storage full, missing target, Null Field suppression, Lark startle, blocked soul, analytics offline/withdrawal, invalid inputs/rapid taps.\n- **Exploratory charters (4):** (1) *\"Break the magnet\"* — try to move bodies out of bounds, trap Mags, or skip sockets; (2) *\"Confuse the creature\"* — vary switching distance/timing around Lark and Nim/Orla; (3) *\"Mute and dim\"* — complete rooms muted/reduced-motion/150% text; (4) *\"Crash the save\"* — kill app at every save moment and disk-full scenario.\n- **Automated (Unity Test Framework):** EditMode for domain rules, fixed-point solver, FSM, goal evaluator, progression, save migration/validation, analytics gate; PlayMode for level load, input->action->feedback, rewind, pause/focus, UI flow, addressables load/unload, golden replays (`TC-SIM-001..007`, `TC-AI-001..006`, `TC-SAVE-001..005`, `TC-ANL-001..003`, `TC-REL-002`).\n- **Automated (package tools):** `tools/validate_package.py` checks required files, ID references, prompt coverage (484 outputs + 2 fonts), 24-level map, 9 samples, 32 story beats/line lengths, JSON samples, traceability, and forbidden placeholders.\n- **Manual:** feel, targeting comfort, audio balance, animation polish, tutorial clarity, visual accessibility, store assets, device compatibility, playtests.\n- **Evidence:** keep logs, captures, simulator outputs and playtest notes under `test-runs/<build>/<date>/` in LFS/CI artifacts with build hash, device, OS and tester code (no personal data). Results are recorded against the actual test ID; an unexecuted test is `HOLD`, never `PASS`.\n")

L.append("## 4. Device, resolution and configuration matrix\n")
L.append("| Class | Device / configuration (`ASM-002`, PC-first) | What is tested | Evidence |")
L.append("|---|---|---|---|")
L.append("| Low-end PC | Windows 10 22H2, Intel Iris Xe or GTX 1050, 8 GB RAM, 1080p, Low preset | FPS floor, memory, load, GC, soak, input, 150% text | `TC-PERF-001/002/004`, `TC-SIM-006/007` |")
L.append("| Mid PC | Windows 11, GTX 1660, 16 GB RAM, 1080p, Medium | Default experience, audio, full test suite | All tests, `TC-PERF-001` |")
L.append("| High PC | Windows 11, RTX 3060+, 16 GB RAM, 1440p, High | High preset, 1440p/21:9, VFX, load, soak | `TC-PERF-001`, `TC-UI-005` |")
L.append("| Input configurations | Keyboard+mouse; Xbox-style gamepad; keyboard-only; gamepad-only; remapped keys; controller unplug/replug | Full navigation/play parity | `TC-MECH-002`, `TC-A11Y-005`, `TC-UI-008` |")
L.append("| Display configurations | 1280×720, 1920×1080, 1920×1200, 2560×1080 (21:9), 2560×1440; windowed/fullscreen; multi-monitor with negative coords; Alt-Tab/minimise | Layout, safe area, parallax bleed, focus loss | `TC-UI-005`, `TC-MECH-011` |")
L.append("| Text/localization configurations | Text scale 100/125/150%; pseudo-locale `en-XA` +40%; high contrast; reduced motion; colourblind palettes | Overflow, readability, accessibility | `TC-UI-006`, `TC-A11Y-001/002/004/006` |")
L.append("| Audio configurations | Speakers, headphones, muted, Master 0%, focus loss/restore | Mix, captions, sound-off playthrough | `TC-AUD-004/005`, `TC-A11Y-003` |")
L.append("| Save/IO conditions | Clean, existing, preview v0 fixture, corrupted main, good backup, both corrupt, disk full/read-only, kill mid-write, clock ±30 days | Recovery and migration | `TC-SAVE-001..005` |")
L.append("")

L.append("## 5. Playtest protocol\n")
L.append("Gate pass thresholds are owned by `references/quality-gates-and-validation.md` (5 target players; ≥4/5 understand goal unaided; ≥4/5 want to play more; median enjoyment ≥4/5; median fairness ≥4/5; 0 crashes/P0). Details below follow `modules/qa-and-playtesting.md`.\n")
L.append("| Element | Round 1 — Greybox prototype (Gate 4) | Round 2 — Vertical slice/content & accessibility |")
L.append("|---|---|---|")
L.append("| Timing (`ASM-022`) | 2-day greybox build + 1-week recruitment/analysis, before content scale | After 6-room vertical slice (CH-01/CH-02), before full content lock |")
L.append("| Participants | **5 target players** matching Player Needs Profile (cozy puzzle/adventure, 13–35 core; include at least one lower-skill tester); guardian consent + assent for minors | **5–8 target players**, including **≥2 accessibility or low-skill testers**; guardian consent + assent for minors |")
L.append("| Consent & privacy | Written consent; no recording of minors without guardian consent; notes use tester codes, no personal data; recordings stored locally and deleted after 90 days | Same |")
L.append("| Session length | 15 minutes individual, moderated, think-aloud | 45–60 minutes individual, moderated, think-aloud + short post-session interview |")
L.append("| Tasks | First 30 seconds; tutorial `LVL-01-01`; Grip + switch; one anchor ride; one Nim/Orla pair; one fail and retry; settings and sound-off check; stop at a natural point | Tutorial + 6 rooms across CH-01/CH-02 (incl. one Relax, one soul room); one fail/retry; one hint flow; one reward moment; settings, sound-off, reduced-motion, text 150% and gamepad-only pass; choice screen mock; stopping behaviour |")
L.append("| Observe | Task success unaided, time to first meaningful action, mis-targets, hints used, fails before win, confusion points, can they explain the goal and polarity rule, stopping behaviour | Same + Echo discovery, pip understanding, difficulty curve, pacing, perceived fairness, accessibility friction, Thank You Test |")
L.append("| Measure | First-try success per room, session length, enjoyment 1–5, want-to-play-again yes/no, perceived fairness 1–5, rule explanation yes/no, Thank You Test yes/no, usability notes | Same + time per room vs estimate, hints/rewinds per room, Echo find rate, pip outcome, Thank You Test ≥80% yes, a11y mode usability |")
L.append("| Pass / outcome | Gate 4 thresholds; if any fail -> `REVISE` with design fix and retest with **≥3 new or returning testers** before content scale | Round 2 thresholds + timing within ±2 min; failed thresholds -> fix and retest with **≥3 testers** before launch |")
L.append("| Evidence | Session notes, build hash, task timings, recordings (with consent), aggregate metrics, decision-log entry | Same + level funnel table, accessibility captures, retest record |")
L.append("")
L.append("**Player Needs Profile for recruitment:** enjoys tactile/cozy puzzle adventure, gentle story/characters, 15–30 minute sessions; comfortable with keyboard+mouse or gamepad; no prior knowledge of magnetic physics required; includes at least one lower-skill tester and (Round 2) at least two accessibility testers.\n")

L.append("## 6. Prototype scope, protocol and Gate 4 result\n")
L.append("**Smallest useful prototype:** a Windows PC greybox build with placeholder art (`TEMP-ASSET-MAG-*`, `TEMP-ASSET-OBJ-*`, `TEMP-ASSET-UI-*`, simple generated `TEMP-ASSET-SFX-*` tones) covering the core interaction, feedback loop, win/fail/retry/pause/exit, readability, one representative room of each core mechanic class:\n")
L.append("| Prototype room | What it proves | Placeholder list | Required functionality | Test focus |")
L.append("|---|---|---|---|---|")
L.append("| `P-LVL-01-01` (condensed First Spark) | Opposite-polarity attraction, Grip targeting, crate dock, gate/win, tutorial prompt, Echo pickup | `TEMP-ASSET-MAG-*`, `TEMP-ASSET-OBJ-001/004/008/009`, `TEMP-ASSET-UI-*` glyphs, `TEMP-ASSET-SFX-*` tones | Move/hop, switch, Grip, lift, pause, result, Echo, save | First 30 s, comprehension, target clarity, first room completion (`TC-PT-001`) |")
L.append("| `P-LVL-01-04` (condensed Hang-Time) | Anchor attach/zip, switch-release repel launch, vertical readability, Frayed Arc warning, rewind ≤1 s | As above + `TEMP-ASSET-OBJ-002/007/010` | Magnet Ride, attached traverse, camera framing, fail/rewind, reset | Traversal feel, missed-attach rate, fairness, motion comfort (`TC-MECH-006/009`, `TC-AI` no) |")
L.append("| `P-LVL-02-04` (condensed Two Who Repel) | Passive Aura, Nim/Orla seating, alternating polarity, 2-step plan, paired resonance, save persistence | As above + `TEMP-ASSET-SOUL-*` shapes for Nim/Orla | Aura FSMs, seats/latch, paired goal, resonance, story stub, save | Care/relatedness, predictability, hint clarity, want-to-play-more (`TC-PT-001`) |")
L.append("")
L.append("**Protocol (Round 1):** 5 target testers; 15-minute moderated sessions; consent first; think-aloud; no coaching during tasks; moderator records unaided completion, time-to-first-action, mis-targets, rewinds, hints, confusion quotes, and post-session answers: (a) explain what opposite/matching colours do, (b) enjoyment 1–5, (c) fairness 1–5, (d) want to play more yes/no, (e) Thank You Test yes/no, (f) what was confusing. **Pass thresholds:** ≥4/5 complete all 3 rooms unaided; ≥4/5 explain the polarity rule; median enjoyment ≥4/5; median fairness ≥4/5; ≥4/5 want more; 0 crashes or P0 blockers. **Outcome statuses:** PASS / REVISE / HOLD / CANCEL. Any failure gets a written design fix and retest with ≥3 new or returning testers before content scale.\n")
L.append("**Gate 4 result:** **`HOLD — awaiting prototype test results`**. No prototype build has been created or played in this package session; `OQ-004` is open. This is not a PASS and no playtest metric is claimed.\n")

L.append("## 7. Smoke list, gate status and release evidence\n")
L.append("**P0 smoke list (10 cases run on every build):**\n")
L.append("| # | Smoke check | Test IDs |")
L.append("|---|---|---|")
L.append("| 1 | Launch -> Boot -> Main Menu -> New Game/Continue -> Map | `TC-UI-001` |")
L.append("| 2 | `LVL-01-01`: move, switch, Grip, dock, Echo, win, Result, save | `TC-MECH-001`, `TC-UI-004`, `TC-SAVE-002` |")
L.append("| 3 | Grip targeting rule + tie-break + invalid press | `TC-MECH-004/005`, `TC-SIM-003` |")
L.append("| 4 | Anchor zip/attach/switch release + chain clamp | `TC-MECH-006/007`, `TC-SIM-004/005` |")
L.append("| 5 | Fail -> rewind ≤1 s; Echo persists; no ad/purchase | `TC-MECH-009`, `TC-UI-004` |")
L.append("| 6 | Pause, Alt-Tab focus loss, resume exact state | `TC-MECH-011`, `TC-UI-008` |")
L.append("| 7 | Save atomic/kill-mid-write/corrupt main + backup | `TC-SAVE-001/003` |")
L.append("| 8 | Final choice gating at 23/24 vs 24/24 + ending save/Replay | `TC-UI-009`, `TC-PROG-004`, `TC-NAR-004` |")
L.append("| 9 | Consent off: zero events; opt-in/withdraw works; game playable | `TC-ANL-001/002` |")
L.append("| 10 | Release build: CI artifact, 10 smoke pass, debug/cheat strip, size | `TC-REL-002`, `TC-PERF-001` |")
L.append("")
L.append("**Gate status:**\n- **Gate 4 — Prototype:** `HOLD — awaiting prototype test results` (no build/playtest; `OQ-004`).\n- **Gate 6 — Release readiness:** `HOLD — verification pending` (design package complete; build, tests, playtests, performance/soak, accessibility, ethics re-audit and legal/rating/IP sign-off pending; `OQ-012`).\n- **Nothing in this file is a test result.** Every `TC-*` is `Specified / Not run` until evidence exists under `test-runs/`.\n")

L.append("## 8. Acceptance checklist\n")
L.append("- [x] Every requirement has priority, acceptance criterion and verification method (`registers/requirements.md`).\n- [x] Coverage meets Standard traceability (`registers/traceability.csv` core requirements + entity families; 36/36 REQs covered).\n- [x] Every applicable test area has actual test cases, not just headings (86 cases across 15 prefixes; N/A areas explicitly stated).\n- [x] Simulators have explicit pass criteria and run counts or N/A reason (`N/A — no economy or ads`; 100-run determinism defined).\n- [x] Playtest rounds, participants, tasks, measures, privacy and iteration rules are set (§5–§6).\n- [x] Device/resolution matrix and evidence storage are defined (§4, §3).\n- [x] Regression smoke list exists (10 P0 cases) and release gate criteria are recorded (§7).\n- [ ] All tests executed on a build with evidence — **HOLD**; no `MEASURED` result is claimed.\n- [ ] Gate 4 Round 1 and Gate 6 release evidence complete — **HOLD** (`OQ-004`, `OQ-012`).\n")
L.append("**Compliance note:** playtests never record minors without guardian consent, never collect personal data, never pressure testers to continue, and never test manipulative monetisation (none exists). Test results will update the design and Decision Log honestly; a failed threshold triggers a fix, not spin.\n")

OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(TESTS)} test cases)")

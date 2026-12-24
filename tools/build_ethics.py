#!/usr/bin/env python3
"""Build the Magnet Jam design-stage ethics audit (EQ-01..EQ-21 coverage check)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "ethics-audit.md"

rows = []

def add(feature, qid, evidence):
    rows.append((feature, qid, evidence))

# Mechanics
add("MECH-001 Move & Hop", "EQ-01", "Movement/jump only; no reward from payment, ads or chance (`mechanics.md` §9, `CTRL-01/02`).")
add("MECH-001 Move & Hop", "EQ-02", "No gambling imagery, coins, spins, jackpots or multipliers; platforming is plain movement (`mechanics.md` §9).")
add("MECH-001 Move & Hop", "EQ-04", "No difficulty spike built to sell help; free hints after safe practice; no pay-to-win exists (`mechanics.md` §7).")
add("MECH-001 Move & Hop", "EQ-08", "Every level ends in `SCR-RESULT-01` with autosave and Next/Map; no trap (`profile.md` Natural stopping point).")
add("MECH-001 Move & Hop", "EQ-09", "Near-miss status uses exact latches/actions only; no chance-based or paid near-miss (`mechanics.md` §8).")
add("MECH-001 Move & Hop", "EQ-16", "Serves competence via clear movement and coyote/buffer tolerance; Psych Rationale in `mechanics.md` §9.")
add("MECH-001 Move & Hop", "EQ-19", "Reduced motion removes dust/zoom; sound-off uses pose/shadow ticks (`reward-map.md` DM-001/022).")
add("MECH-001 Move & Hop", "EQ-21", "Movement is immediate and pressure-free; honest Thank You Test: player leaves levels in control, not rushed.")

add("MECH-002 Polarity Switch", "EQ-01", "Switch power is earned by play/tutorial only; no unlock purchase or random grant (`REQ-004`, `LVL-01-01`).")
add("MECH-002 Polarity Switch", "EQ-02", "Two-colour red/blue force is presented as polarity glyphs, not betting or chance imagery (`DEC-004`).")
add("MECH-002 Polarity Switch", "EQ-04", "150 ms lockout and generous target tolerances prevent accidental punishment; no paid boost (`ASM-009`).")
add("MECH-002 Polarity Switch", "EQ-09", "Feedback states the actual polarity and force; no false near-miss prompt (`mechanics.md` §2, `CTRL-03`).")
add("MECH-002 Polarity Switch", "EQ-16", "Autonomy + competence: the player authors each relationship flip; Psych Rationale in `mechanics.md` §9.")
add("MECH-002 Polarity Switch", "EQ-19", "Colour is backed by `+` diamond / `−` bar glyph, swap sound and static ring in reduced motion (`DM-021`).")
add("MECH-002 Polarity Switch", "EQ-21", "Switch never costs resources or triggers pressure; can be used freely in every room (`mechanics.md` §3.3).")

add("MECH-003 Magnet Grip", "EQ-01", "Grip strength is fixed; no paid magnet upgrades, boosters, energy or random outcome (`mechanics.md` §4, `CTRL-04`).")
add("MECH-003 Magnet Grip", "EQ-02", "No slot, spin, wager or loot presentation; tether/rings only (`reward-map.md` DM-002/003).")
add("MECH-003 Magnet Grip", "EQ-04", "Free hints/assist exist; no level needs a purchase; target tolerances and aim assist reduce frustration (`mechanics.md` §7).")
add("MECH-003 Magnet Grip", "EQ-09", "HUD shows exact `x of y latches` and par; invalid press is a soft tick, never a fake near-miss (`DM-024`).")
add("MECH-003 Magnet Grip", "EQ-16", "Competence: readable cause-and-effect plus one-target choice; Psych Rationale in `mechanics.md` §9.")
add("MECH-003 Magnet Grip", "EQ-19", "Tether line, reticle and glyph carry meaning without colour/sound; reduced-motion static outline (`DM-002`).")
add("MECH-003 Magnet Grip", "EQ-21", "Grip is free, reversible and never punished with lost progress beyond a quick rewind (`mechanics.md` §8).")

add("MECH-004 Magnet Ride", "EQ-01", "Ride anchors are static level entities; no paid traversal boost or luck (`mechanics.md` OBJ-002/015).")
add("MECH-004 Magnet Ride", "EQ-02", "No chance-based launch or gambling look-alike; deterministic zip/repel (`simulation.md` §5).")
add("MECH-004 Magnet Ride", "EQ-04", "Attach radius 0.9 m, catch ledges and rewind prevent unfair falls; no pay-to-win (`ASM-010`).")
add("MECH-004 Magnet Ride", "EQ-16", "Autonomy/competence: same rule moves Mags; Psych Rationale in `mechanics.md` §9.")
add("MECH-004 Magnet Ride", "EQ-19", "Reduced motion disables camera zoom/shake while keeping attach icons and sound cues (`animation-audio.md`).")
add("MECH-004 Magnet Ride", "EQ-21", "Traversal enables wonder and mastery; no urgency, cost or grind.")

add("MECH-005 Chain Magnetism", "EQ-01", "One pull moves a chain by physics rule only; no paid chain power, RNG or loot (`simulation.md` §5).")
add("MECH-005 Chain Magnetism", "EQ-02", "Chain links use link/ring glyphs, not reels, coins or spins (`reward-map.md` DM-004/005).")
add("MECH-005 Chain Magnetism", "EQ-04", "Clamps and deterministic travel prevent soft-locks; hints/assist free; no pay-to-win (`simulation.md` §5).")
add("MECH-005 Chain Magnetism", "EQ-16", "Insight and ownership: one pull affects many; chain restores the world (`mechanics.md` §9).")
add("MECH-005 Chain Magnetism", "EQ-19", "Linked-ring glyph + tension bars + hum substitute for colour/sound; reduced-motion static end-state (`DM-005`).")
add("MECH-005 Chain Magnetism", "EQ-21", "World visibly re-threads after the chain solves; warm closure, no pressure.")

add("MECH-006 Magnet Souls & Aura", "EQ-01", "Souls respond to steady polarity/world care; never bought, fed, randomly befriended or farmed (`ai-procedural.md` §3).")
add("MECH-006 Magnet Souls & Aura", "EQ-02", "No gacha/affection meter tied to spending; no gambling-like visuals (`ai-procedural.md`).")
add("MECH-006 Magnet Souls & Aura", "EQ-04", "No soul is lost permanently; startle/repel states are recoverable; free hints (`mechanics.md` §7-8).")
add("MECH-006 Magnet Souls & Aura", "EQ-06", "Souls never beg, scold or guilt the player; dialogue is kind and skippable (`narrative.md` STB-012..014).")
add("MECH-006 Magnet Souls & Aura", "EQ-16", "Relatedness (self-determination, Research): steady presence, seating beside each other; Evidence strength noted in `mechanics.md` §9.")
add("MECH-006 Magnet Souls & Aura", "EQ-21", "Reunions feel earned and gentle; player can stop after any level without a soul suffering off-screen.")

# Screens
add("SCR-BOOT-01 Boot & Splash", "EQ-10", "No purchase prompts, shop links or upsell on boot/splash (`screens-and-ui.md` §1).")
add("SCR-BOOT-01 Boot & Splash", "EQ-11", "No ads of any kind; game is premium (`DEC-010`).")
add("SCR-BOOT-01 Boot & Splash", "EQ-12", "No ad SDK/offer exists at boot or tutorial (`module-activation.md` Monetization N/A).")
add("SCR-BOOT-01 Boot & Splash", "EQ-21", "Fast, quiet boot into Main Menu; no consent wall blocking play (consent optional in Settings).")

add("SCR-MENU-01, SCR-MAP-01, SCR-PRE-01", "EQ-03", "Preview shows real goal, Echo `x/1` and optional par; no countdown, limited offer or fake scarcity (`screens-and-ui.md` §2).")
add("SCR-MENU-01, SCR-MAP-01, SCR-PRE-01", "EQ-06", "Copy is neutral/warm: `Continue`, `Next room`, `Memory Journal`; no guilt or over-promise (`ui` strings).")
add("SCR-MENU-01, SCR-MAP-01, SCR-PRE-01", "EQ-08", "Main menu Continue leads to a clean map; each node shows completed state; player may quit at any time (`profile.md`).")
add("SCR-MENU-01, SCR-MAP-01, SCR-PRE-01", "EQ-10", "No purchase prompts on menu, map or preview (`DEC-010`).")
add("SCR-MENU-01, SCR-MAP-01, SCR-PRE-01", "EQ-16", "Autonomy: choose unlocked node; visible next unlock; Journal access (`economy.md` §4).")
add("SCR-MENU-01, SCR-MAP-01, SCR-PRE-01", "EQ-21", "Menus help the player resume or stop comfortably; no dark patterns.")

add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-06", "Story copy is two short skippable lines, no shame/panic; see `narrative.md` §4 and copy audit rules §8.")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-08", "Story overlay is skippable; every level ends at a clear result/autosave (`mechanics.md` §3.2).")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-10", "No purchase prompts or shop entry during gameplay/tutorial/story (`screens-and-ui.md` §1).")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-13", "Fail is handled by `SCR-FAIL-01` with Rewind primary, no interstitial/purchase (`mechanics.md` §8).")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-16", "Competence/curiosity: goal counter, Echo Sense, hints and skippable story respect autonomy (`mechanics.md` §7).")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-17", "No notifications exist; story never urges return (`module-activation.md` Retention N/A).")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-19", "HUD/story captions, shape glyphs, text 150%, reduced-motion and sound-off paths specified (`accessibility-localization.md`).")
add("SCR-GAME-01 Gameplay HUD & SCR-STORY-01", "EQ-21", "Player can pause/stop at will; gameplay respects attention and never uses fake urgency.")

add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-04", "Hints are free/unlimited and never reduce pips or Echoes; no difficulty spike to sell help (`mechanics.md` §7).")
add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-09", "Hint text comes only from validated `hintSolution`; no false near-miss or chance (validator rule, `levels.md` §3).")
add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-10", "No purchase prompt in Pause/Hint/Help (`DEC-010`).")
add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-15", "No paid hints exist; hints, assist and help are free (`mechanics.md` §7).")
add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-16", "Autonomy: skip tutorial, replay tips, choose hint tier, pause without losing progress (`mechanics.md` §6-7).")
add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-17", "No notifications; Pause is user-initiated, not a nag (`screens-and-ui.md`).")
add("SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01", "EQ-21", "Help teaches without shaming; returning to the room is the default.")

add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-04", "Result shows earned pips/actions truthfully; no paid boost path (`economy.md` §1-3).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-06", "Fail copy: `The thread slipped. Let's rewind.` — no blame, no sad character begging (`mechanics.md` §8).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-08", "Result is the natural stopping point with Next/Map and autosave (`profile.md`).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-09", "Pips/action counts are exact; near-miss is never chance-based or paid (`reward-map.md` DM-008/009).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-13", "Rewind is primary on fail; no interstitial or purchase prompt; auto-rewind under 1 s (`mechanics.md` §8).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-14", "No rewarded continue exists; fail cannot be continued by ad/purchase (`DEC-010`).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-16", "Competence/calm: pips optional, rewind kind, auto-hint offer after 3 rewinds (`DM-016`).")
add("SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind", "EQ-21", "A failed attempt costs <1 s and no dignity; result feels like closure, not a slot payout.")

add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-03", "All three outcomes explained truthfully; no countdown, scarcity or fake urgency; third option states exact `x/24` Echo requirement (`screens-and-ui.md` §2, `narrative.md` §5).")
add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-05", "All endings free; third ending requires only free Echo exploration; no purchase path (`economy.md` §4).")
add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-06", "No ending labelled bad; epilogues are respectful; Back/Replay Final Choice avoid regret pressure (`narrative.md` §5).")
add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-08", "Ending card gives closure and offers Journal/Map/Menu/Replay Final Choice; player chooses when to stop (`screens-and-ui.md`).")
add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-16", "Autonomy (Research, self-determination): the player authors the ending; no hidden morality score (`narrative.md` §8).")
add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-17", "No notification or return prompt after ending; no guilt copy (`narrative.md` §5).")
add("SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending", "EQ-21", "Endings reward attention and care; player leaves with a reflective, non-punitive conclusion.")

add("SCR-JOURNAL-01 Memory Journal", "EQ-01", "Journal cards/Echoes are earned only by play/discovery; no purchase/skip (`economy.md` `COL-01..04`).")
add("SCR-JOURNAL-01 Memory Journal", "EQ-08", "Journal is view-only and non-blocking; Back returns to previous screen (`screens-and-ui.md`).")
add("SCR-JOURNAL-01 Memory Journal", "EQ-16", "Ownership/curiosity: replay seen beats, inspect Echo cards, see collection progress (`narrative.md` §8).")
add("SCR-JOURNAL-01 Memory Journal", "EQ-21", "Reading past memories is optional and calm; no countdown to view.")

add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-11", "No ads; settings contain no ad toggles; consent controls analytics only (`analytics-privacy.md`).")
add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-14", "No rewarded continue feature exists (`DEC-010`).")
add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-17", "No notification permissions/settings exist; no nagging (`Retention N/A`).")
add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-18", "No purchases/social/external links; consent screen is plain-language and rejects as easily as accepts (`analytics-privacy.md` §1).")
add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-19", "Independent sound, music, haptics, reduced-motion, high-contrast, text-scale, remap controls (`accessibility-localization.md`).")
add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-20", "Analytics consent defaults off; `Decline` equally prominent; withdrawal in Settings; game fully playable after decline (`REQ-032`).")
add("SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01", "EQ-21", "Settings make the game more comfortable, never lock content behind configuration; error popup is friendly and recoverable.")

# N/A systems and cross-cutting
add("Ad system (NOT APPLICABLE)", "EQ-11", "`module-activation.md`: Monetization NOT APPLICABLE; no ad placements, SDKs, interstitials or rewarded offers exist.")
add("Ad system (NOT APPLICABLE)", "EQ-12", "Tutorial and first 3 levels/first 5 minutes contain no ads because no ads exist anywhere (`DEC-010`).")
add("Ad system (NOT APPLICABLE)", "EQ-14", "No rewarded continue-after-fail exists; fail screen has Rewind only (`mechanics.md` §8).")
add("IAP / shop (NOT APPLICABLE)", "EQ-05", "No IAP, shop, paid hints, boosters, DLC or paywall; one purchase includes all 24 levels and all endings (`DEC-010`).")
add("IAP / shop (NOT APPLICABLE)", "EQ-15", "Hints are free/unlimited; no paid hint product exists (`mechanics.md` §7).")
add("Notifications & retention (NOT APPLICABLE)", "EQ-07", "No streaks, daily gifts, daily puzzles or time-gated rewards exist; missing a day costs nothing (`Retention N/A`, `economy.md` §4).")
add("Notifications & retention (NOT APPLICABLE)", "EQ-17", "No notifications or push permissions are requested; no return prompts (`DEC-010`).")
add("Notifications & retention (NOT APPLICABLE)", "EQ-18", "No social pressure, sharing, chat, external links, purchases or engagement counters (`release-legal.md` §5).")

add("Analytics (opt-in) & Consent", "EQ-18", "No PII, location, contacts or free text; analytics off by default; child-safe minimum (`analytics-privacy.md` §1; `ASM-015`).")
add("Analytics (opt-in) & Consent", "EQ-20", "Consent is opt-in with reject equal to accept; events queued only after opt-in; withdrawal works; rejecting keeps all gameplay (`analytics-privacy.md` §1-2).")
add("Analytics (opt-in) & Consent", "EQ-21", "Analytics exist only to improve fairness/clarity; no manipulative tests or dark-pattern experiments (`analytics-privacy.md` §5).")

add("Endings EPI-001..003", "EQ-03", "Unlock rules are exact and shown: One Pull/Many Repels always available; third way requires 24 free Echoes; no time limit (`narrative.md` §5).")
add("Endings EPI-001..003", "EQ-05", "All three endings are free, including the third way via exploration; Replay Final Choice is free (`economy.md` §5).")
add("Endings EPI-001..003", "EQ-06", "None labelled bad; no scolding; original choices honoured with bittersweet dignity (`narrative.md` §5).")
add("Endings EPI-001..003", "EQ-16", "Relatedness/autonomy: player chooses how the world holds together; friends stay beside Mags (`narrative.md` §3).")
add("Endings EPI-001..003", "EQ-21", "Each epilogue closes with gratitude and a free stop; player is glad they played and chose.")

add("Accessibility system", "EQ-19", "All measurable rules: contrast, colourblind glyphs, sound-off, reduced motion, 150% text, keyboard/gamepad, high contrast, flash ≤3/s, captions (`accessibility-localization.md` §1).")
add("Accessibility system", "EQ-21", "Accessibility options are free, visible in Settings, and never alter puzzle outcomes or rewards.")

add("Whole game — Thank You Test", "EQ-21", "One-sentence test: a player can finish a calm, clever 3–4 hour story with no ads, purchases, timers, guilt or chance; every session ends with closure and a saved, honest result. PASS at design; validate with playtest (`OQ-004`).")
add("Whole game — Thank You Test", "EQ-16", "Needs served: competence, curiosity, relatedness, autonomy, calm; not targeted: competition, status, FOMO, grind (`profile.md` §Needs).")

# checks
qs = [f"EQ-{i:02d}" for i in range(1, 22)]
missing = [q for q in qs if q not in {r[1] for r in rows}]
assert not missing, f"Missing coverage: {missing}"

lines = []
lines.append("# Ethics Audit — Magnet Jam: The Invisible Kingdom\n")
lines.append("Owning reference: `references/ethics.md` (`EQ-01..EQ-21`, hard rules 1–15, Thank You Test). Audit depth: **Standard — full audit**. Stage: **design-stage audit, 2026-12-24**; no build exists, so release-candidate re-audit is `HOLD` and must be rerun whenever a feature, screen, price, copy or economy change lands.\n")
lines.append("**Result:** all rows **PASS** at design stage; **0 open FIX**. No ads, IAP, subscriptions, notifications or retention features exist (`DEC-010`), so those forbidden features are audited as `NOT APPLICABLE` with an explicit PASS for their hard-rule questions. Evidence columns cite actual owning files; nothing here claims a build test.\n")
lines.append("| Audit ID | Feature (ID) | Question ID | Result | Evidence | Fix owner and date | Re-audit result |")
lines.append("|---|---|---|---|---|---|---|")
for i, (feature, qid, evidence) in enumerate(rows, 1):
    lines.append(f"| `ETH-{i:03d}` | {feature} | `{qid}` | PASS | {evidence} | — | N/A — PASS at design |")
lines.append("")
lines.append("## Audit summary\n")
lines.append(f"- Rows: **{len(rows)}** (`ETH-001..ETH-{len(rows):03d}`).")
lines.append("- Questions covered: **EQ-01..EQ-21** (all present; coverage asserted by `tools/build_ethics.py`).")
lines.append("- Open FIX rows: **0**. Design-stage PASS is not a release claim; build verification and release-candidate re-audit remain `HOLD` (`OQ-004`, `OQ-012`).")
lines.append("- Hard rules check: no paid randomness, gambling look-alike, fake urgency, pay-to-win, paywall, guilt/shame, away-punishment, trap session, deceptive near-miss, purchase prompt during play/tutorial/fail, ads, child pressure, colour-only signal, forced consent or guaranteed-revenue claim exists in this design.")
lines.append("- Thank You Test sentence: *Would the player be glad tomorrow that they played and that they spent what they spent?* **Design answer: Yes** — they receive a complete, calm, generous 3–4 hour game with a free third path earned by attention, no ads, no purchases after the initial price, no timers and no guilt. Validate in playtest.\n")
lines.append("## Sign-off\n")
lines.append("| Role | Name | Decision | Date | Exceptions (owner) |")
lines.append("|---|---|---|---|---|")
lines.append("| Game designer / product owner | — (assign at review) | Design-stage ethics audit reviewed | 2026-12-24 | None open; release re-audit pending (QA lead) |")
lines.append("| Accessibility lead | — (assign at review) | Accessibility rows reviewed | 2026-12-24 | Build measurements pending (`TC-A11Y-001..008`) |")
lines.append("| Privacy reviewer | — (assign at review) | Consent/data rows reviewed | 2026-12-24 | Processor/legal review pending (`OQ-010`, `OQ-011`) |")
lines.append("| Producer / legal | — (assign at review) | Release gate owner | — | Release sign-off `HOLD` (`OQ-011`, `OQ-012`) |")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {OUT} with {len(rows)} rows covering EQ-01..EQ-21")

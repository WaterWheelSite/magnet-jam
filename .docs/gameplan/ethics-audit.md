# Ethics Audit — Magnet Jam: The Invisible Kingdom

Owning reference: `references/ethics.md` (`EQ-01..EQ-21`, hard rules 1–15, Thank You Test). Audit depth: **Standard — full audit**. Stage: **design-stage audit, 2026-12-24**; no build exists, so release-candidate re-audit is `HOLD` and must be rerun whenever a feature, screen, price, copy or economy change lands.

**Result:** all rows **PASS** at design stage; **0 open FIX**. No ads, IAP, subscriptions, notifications or retention features exist (`DEC-010`), so those forbidden features are audited as `NOT APPLICABLE` with an explicit PASS for their hard-rule questions. Evidence columns cite actual owning files; nothing here claims a build test.

| Audit ID | Feature (ID) | Question ID | Result | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | MECH-001 Move & Hop | `EQ-01` | PASS | Movement/jump only; no reward from payment, ads or chance (`mechanics.md` §9, `CTRL-01/02`). | — | N/A — PASS at design |
| `ETH-002` | MECH-001 Move & Hop | `EQ-02` | PASS | No gambling imagery, coins, spins, jackpots or multipliers; platforming is plain movement (`mechanics.md` §9). | — | N/A — PASS at design |
| `ETH-003` | MECH-001 Move & Hop | `EQ-04` | PASS | No difficulty spike built to sell help; free hints after safe practice; no pay-to-win exists (`mechanics.md` §7). | — | N/A — PASS at design |
| `ETH-004` | MECH-001 Move & Hop | `EQ-08` | PASS | Every level ends in `SCR-RESULT-01` with autosave and Next/Map; no trap (`profile.md` Natural stopping point). | — | N/A — PASS at design |
| `ETH-005` | MECH-001 Move & Hop | `EQ-09` | PASS | Near-miss status uses exact latches/actions only; no chance-based or paid near-miss (`mechanics.md` §8). | — | N/A — PASS at design |
| `ETH-006` | MECH-001 Move & Hop | `EQ-16` | PASS | Serves competence via clear movement and coyote/buffer tolerance; Psych Rationale in `mechanics.md` §9. | — | N/A — PASS at design |
| `ETH-007` | MECH-001 Move & Hop | `EQ-19` | PASS | Reduced motion removes dust/zoom; sound-off uses pose/shadow ticks (`reward-map.md` DM-001/022). | — | N/A — PASS at design |
| `ETH-008` | MECH-001 Move & Hop | `EQ-21` | PASS | Movement is immediate and pressure-free; honest Thank You Test: player leaves levels in control, not rushed. | — | N/A — PASS at design |
| `ETH-009` | MECH-002 Polarity Switch | `EQ-01` | PASS | Switch power is earned by play/tutorial only; no unlock purchase or random grant (`REQ-004`, `LVL-01-01`). | — | N/A — PASS at design |
| `ETH-010` | MECH-002 Polarity Switch | `EQ-02` | PASS | Two-colour red/blue force is presented as polarity glyphs, not betting or chance imagery (`DEC-004`). | — | N/A — PASS at design |
| `ETH-011` | MECH-002 Polarity Switch | `EQ-04` | PASS | 150 ms lockout and generous target tolerances prevent accidental punishment; no paid boost (`ASM-009`). | — | N/A — PASS at design |
| `ETH-012` | MECH-002 Polarity Switch | `EQ-09` | PASS | Feedback states the actual polarity and force; no false near-miss prompt (`mechanics.md` §2, `CTRL-03`). | — | N/A — PASS at design |
| `ETH-013` | MECH-002 Polarity Switch | `EQ-16` | PASS | Autonomy + competence: the player authors each relationship flip; Psych Rationale in `mechanics.md` §9. | — | N/A — PASS at design |
| `ETH-014` | MECH-002 Polarity Switch | `EQ-19` | PASS | Colour is backed by `+` diamond / `−` bar glyph, swap sound and static ring in reduced motion (`DM-021`). | — | N/A — PASS at design |
| `ETH-015` | MECH-002 Polarity Switch | `EQ-21` | PASS | Switch never costs resources or triggers pressure; can be used freely in every room (`mechanics.md` §3.3). | — | N/A — PASS at design |
| `ETH-016` | MECH-003 Magnet Grip | `EQ-01` | PASS | Grip strength is fixed; no paid magnet upgrades, boosters, energy or random outcome (`mechanics.md` §4, `CTRL-04`). | — | N/A — PASS at design |
| `ETH-017` | MECH-003 Magnet Grip | `EQ-02` | PASS | No slot, spin, wager or loot presentation; tether/rings only (`reward-map.md` DM-002/003). | — | N/A — PASS at design |
| `ETH-018` | MECH-003 Magnet Grip | `EQ-04` | PASS | Free hints/assist exist; no level needs a purchase; target tolerances and aim assist reduce frustration (`mechanics.md` §7). | — | N/A — PASS at design |
| `ETH-019` | MECH-003 Magnet Grip | `EQ-09` | PASS | HUD shows exact `x of y latches` and par; invalid press is a soft tick, never a fake near-miss (`DM-024`). | — | N/A — PASS at design |
| `ETH-020` | MECH-003 Magnet Grip | `EQ-16` | PASS | Competence: readable cause-and-effect plus one-target choice; Psych Rationale in `mechanics.md` §9. | — | N/A — PASS at design |
| `ETH-021` | MECH-003 Magnet Grip | `EQ-19` | PASS | Tether line, reticle and glyph carry meaning without colour/sound; reduced-motion static outline (`DM-002`). | — | N/A — PASS at design |
| `ETH-022` | MECH-003 Magnet Grip | `EQ-21` | PASS | Grip is free, reversible and never punished with lost progress beyond a quick rewind (`mechanics.md` §8). | — | N/A — PASS at design |
| `ETH-023` | MECH-004 Magnet Ride | `EQ-01` | PASS | Ride anchors are static level entities; no paid traversal boost or luck (`mechanics.md` OBJ-002/015). | — | N/A — PASS at design |
| `ETH-024` | MECH-004 Magnet Ride | `EQ-02` | PASS | No chance-based launch or gambling look-alike; deterministic zip/repel (`simulation.md` §5). | — | N/A — PASS at design |
| `ETH-025` | MECH-004 Magnet Ride | `EQ-04` | PASS | Attach radius 0.9 m, catch ledges and rewind prevent unfair falls; no pay-to-win (`ASM-010`). | — | N/A — PASS at design |
| `ETH-026` | MECH-004 Magnet Ride | `EQ-16` | PASS | Autonomy/competence: same rule moves Mags; Psych Rationale in `mechanics.md` §9. | — | N/A — PASS at design |
| `ETH-027` | MECH-004 Magnet Ride | `EQ-19` | PASS | Reduced motion disables camera zoom/shake while keeping attach icons and sound cues (`animation-audio.md`). | — | N/A — PASS at design |
| `ETH-028` | MECH-004 Magnet Ride | `EQ-21` | PASS | Traversal enables wonder and mastery; no urgency, cost or grind. | — | N/A — PASS at design |
| `ETH-029` | MECH-005 Chain Magnetism | `EQ-01` | PASS | One pull moves a chain by physics rule only; no paid chain power, RNG or loot (`simulation.md` §5). | — | N/A — PASS at design |
| `ETH-030` | MECH-005 Chain Magnetism | `EQ-02` | PASS | Chain links use link/ring glyphs, not reels, coins or spins (`reward-map.md` DM-004/005). | — | N/A — PASS at design |
| `ETH-031` | MECH-005 Chain Magnetism | `EQ-04` | PASS | Clamps and deterministic travel prevent soft-locks; hints/assist free; no pay-to-win (`simulation.md` §5). | — | N/A — PASS at design |
| `ETH-032` | MECH-005 Chain Magnetism | `EQ-16` | PASS | Insight and ownership: one pull affects many; chain restores the world (`mechanics.md` §9). | — | N/A — PASS at design |
| `ETH-033` | MECH-005 Chain Magnetism | `EQ-19` | PASS | Linked-ring glyph + tension bars + hum substitute for colour/sound; reduced-motion static end-state (`DM-005`). | — | N/A — PASS at design |
| `ETH-034` | MECH-005 Chain Magnetism | `EQ-21` | PASS | World visibly re-threads after the chain solves; warm closure, no pressure. | — | N/A — PASS at design |
| `ETH-035` | MECH-006 Magnet Souls & Aura | `EQ-01` | PASS | Souls respond to steady polarity/world care; never bought, fed, randomly befriended or farmed (`ai-procedural.md` §3). | — | N/A — PASS at design |
| `ETH-036` | MECH-006 Magnet Souls & Aura | `EQ-02` | PASS | No gacha/affection meter tied to spending; no gambling-like visuals (`ai-procedural.md`). | — | N/A — PASS at design |
| `ETH-037` | MECH-006 Magnet Souls & Aura | `EQ-04` | PASS | No soul is lost permanently; startle/repel states are recoverable; free hints (`mechanics.md` §7-8). | — | N/A — PASS at design |
| `ETH-038` | MECH-006 Magnet Souls & Aura | `EQ-06` | PASS | Souls never beg, scold or guilt the player; dialogue is kind and skippable (`narrative.md` STB-012..014). | — | N/A — PASS at design |
| `ETH-039` | MECH-006 Magnet Souls & Aura | `EQ-16` | PASS | Relatedness (self-determination, Research): steady presence, seating beside each other; Evidence strength noted in `mechanics.md` §9. | — | N/A — PASS at design |
| `ETH-040` | MECH-006 Magnet Souls & Aura | `EQ-21` | PASS | Reunions feel earned and gentle; player can stop after any level without a soul suffering off-screen. | — | N/A — PASS at design |
| `ETH-041` | SCR-BOOT-01 Boot & Splash | `EQ-10` | PASS | No purchase prompts, shop links or upsell on boot/splash (`screens-and-ui.md` §1). | — | N/A — PASS at design |
| `ETH-042` | SCR-BOOT-01 Boot & Splash | `EQ-11` | PASS | No ads of any kind; game is premium (`DEC-010`). | — | N/A — PASS at design |
| `ETH-043` | SCR-BOOT-01 Boot & Splash | `EQ-12` | PASS | No ad SDK/offer exists at boot or tutorial (`module-activation.md` Monetization N/A). | — | N/A — PASS at design |
| `ETH-044` | SCR-BOOT-01 Boot & Splash | `EQ-21` | PASS | Fast, quiet boot into Main Menu; no consent wall blocking play (consent optional in Settings). | — | N/A — PASS at design |
| `ETH-045` | SCR-MENU-01, SCR-MAP-01, SCR-PRE-01 | `EQ-03` | PASS | Preview shows real goal, Echo `x/1` and optional par; no countdown, limited offer or fake scarcity (`screens-and-ui.md` §2). | — | N/A — PASS at design |
| `ETH-046` | SCR-MENU-01, SCR-MAP-01, SCR-PRE-01 | `EQ-06` | PASS | Copy is neutral/warm: `Continue`, `Next room`, `Memory Journal`; no guilt or over-promise (`ui` strings). | — | N/A — PASS at design |
| `ETH-047` | SCR-MENU-01, SCR-MAP-01, SCR-PRE-01 | `EQ-08` | PASS | Main menu Continue leads to a clean map; each node shows completed state; player may quit at any time (`profile.md`). | — | N/A — PASS at design |
| `ETH-048` | SCR-MENU-01, SCR-MAP-01, SCR-PRE-01 | `EQ-10` | PASS | No purchase prompts on menu, map or preview (`DEC-010`). | — | N/A — PASS at design |
| `ETH-049` | SCR-MENU-01, SCR-MAP-01, SCR-PRE-01 | `EQ-16` | PASS | Autonomy: choose unlocked node; visible next unlock; Journal access (`economy.md` §4). | — | N/A — PASS at design |
| `ETH-050` | SCR-MENU-01, SCR-MAP-01, SCR-PRE-01 | `EQ-21` | PASS | Menus help the player resume or stop comfortably; no dark patterns. | — | N/A — PASS at design |
| `ETH-051` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-06` | PASS | Story copy is two short skippable lines, no shame/panic; see `narrative.md` §4 and copy audit rules §8. | — | N/A — PASS at design |
| `ETH-052` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-08` | PASS | Story overlay is skippable; every level ends at a clear result/autosave (`mechanics.md` §3.2). | — | N/A — PASS at design |
| `ETH-053` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-10` | PASS | No purchase prompts or shop entry during gameplay/tutorial/story (`screens-and-ui.md` §1). | — | N/A — PASS at design |
| `ETH-054` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-13` | PASS | Fail is handled by `SCR-FAIL-01` with Rewind primary, no interstitial/purchase (`mechanics.md` §8). | — | N/A — PASS at design |
| `ETH-055` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-16` | PASS | Competence/curiosity: goal counter, Echo Sense, hints and skippable story respect autonomy (`mechanics.md` §7). | — | N/A — PASS at design |
| `ETH-056` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-17` | PASS | No notifications exist; story never urges return (`module-activation.md` Retention N/A). | — | N/A — PASS at design |
| `ETH-057` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-19` | PASS | HUD/story captions, shape glyphs, text 150%, reduced-motion and sound-off paths specified (`accessibility-localization.md`). | — | N/A — PASS at design |
| `ETH-058` | SCR-GAME-01 Gameplay HUD & SCR-STORY-01 | `EQ-21` | PASS | Player can pause/stop at will; gameplay respects attention and never uses fake urgency. | — | N/A — PASS at design |
| `ETH-059` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-04` | PASS | Hints are free/unlimited and never reduce pips or Echoes; no difficulty spike to sell help (`mechanics.md` §7). | — | N/A — PASS at design |
| `ETH-060` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-09` | PASS | Hint text comes only from validated `hintSolution`; no false near-miss or chance (validator rule, `levels.md` §3). | — | N/A — PASS at design |
| `ETH-061` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-10` | PASS | No purchase prompt in Pause/Hint/Help (`DEC-010`). | — | N/A — PASS at design |
| `ETH-062` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-15` | PASS | No paid hints exist; hints, assist and help are free (`mechanics.md` §7). | — | N/A — PASS at design |
| `ETH-063` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-16` | PASS | Autonomy: skip tutorial, replay tips, choose hint tier, pause without losing progress (`mechanics.md` §6-7). | — | N/A — PASS at design |
| `ETH-064` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-17` | PASS | No notifications; Pause is user-initiated, not a nag (`screens-and-ui.md`). | — | N/A — PASS at design |
| `ETH-065` | SCR-PAUSE-01, SCR-HINT-01, SCR-HELP-01 | `EQ-21` | PASS | Help teaches without shaming; returning to the room is the default. | — | N/A — PASS at design |
| `ETH-066` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-04` | PASS | Result shows earned pips/actions truthfully; no paid boost path (`economy.md` §1-3). | — | N/A — PASS at design |
| `ETH-067` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-06` | PASS | Fail copy: `The thread slipped. Let's rewind.` — no blame, no sad character begging (`mechanics.md` §8). | — | N/A — PASS at design |
| `ETH-068` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-08` | PASS | Result is the natural stopping point with Next/Map and autosave (`profile.md`). | — | N/A — PASS at design |
| `ETH-069` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-09` | PASS | Pips/action counts are exact; near-miss is never chance-based or paid (`reward-map.md` DM-008/009). | — | N/A — PASS at design |
| `ETH-070` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-13` | PASS | Rewind is primary on fail; no interstitial or purchase prompt; auto-rewind under 1 s (`mechanics.md` §8). | — | N/A — PASS at design |
| `ETH-071` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-14` | PASS | No rewarded continue exists; fail cannot be continued by ad/purchase (`DEC-010`). | — | N/A — PASS at design |
| `ETH-072` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-16` | PASS | Competence/calm: pips optional, rewind kind, auto-hint offer after 3 rewinds (`DM-016`). | — | N/A — PASS at design |
| `ETH-073` | SCR-RESULT-01 Resonance Result & SCR-FAIL-01 Rewind | `EQ-21` | PASS | A failed attempt costs <1 s and no dignity; result feels like closure, not a slot payout. | — | N/A — PASS at design |
| `ETH-074` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-03` | PASS | All three outcomes explained truthfully; no countdown, scarcity or fake urgency; third option states exact `x/24` Echo requirement (`screens-and-ui.md` §2, `narrative.md` §5). | — | N/A — PASS at design |
| `ETH-075` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-05` | PASS | All endings free; third ending requires only free Echo exploration; no purchase path (`economy.md` §4). | — | N/A — PASS at design |
| `ETH-076` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-06` | PASS | No ending labelled bad; epilogues are respectful; Back/Replay Final Choice avoid regret pressure (`narrative.md` §5). | — | N/A — PASS at design |
| `ETH-077` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-08` | PASS | Ending card gives closure and offers Journal/Map/Menu/Replay Final Choice; player chooses when to stop (`screens-and-ui.md`). | — | N/A — PASS at design |
| `ETH-078` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-16` | PASS | Autonomy (Research, self-determination): the player authors the ending; no hidden morality score (`narrative.md` §8). | — | N/A — PASS at design |
| `ETH-079` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-17` | PASS | No notification or return prompt after ending; no guilt copy (`narrative.md` §5). | — | N/A — PASS at design |
| `ETH-080` | SCR-CHOICE-01 The Last Polarity & SCR-END-01 Ending | `EQ-21` | PASS | Endings reward attention and care; player leaves with a reflective, non-punitive conclusion. | — | N/A — PASS at design |
| `ETH-081` | SCR-JOURNAL-01 Memory Journal | `EQ-01` | PASS | Journal cards/Echoes are earned only by play/discovery; no purchase/skip (`economy.md` `COL-01..04`). | — | N/A — PASS at design |
| `ETH-082` | SCR-JOURNAL-01 Memory Journal | `EQ-08` | PASS | Journal is view-only and non-blocking; Back returns to previous screen (`screens-and-ui.md`). | — | N/A — PASS at design |
| `ETH-083` | SCR-JOURNAL-01 Memory Journal | `EQ-16` | PASS | Ownership/curiosity: replay seen beats, inspect Echo cards, see collection progress (`narrative.md` §8). | — | N/A — PASS at design |
| `ETH-084` | SCR-JOURNAL-01 Memory Journal | `EQ-21` | PASS | Reading past memories is optional and calm; no countdown to view. | — | N/A — PASS at design |
| `ETH-085` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-11` | PASS | No ads; settings contain no ad toggles; consent controls analytics only (`analytics-privacy.md`). | — | N/A — PASS at design |
| `ETH-086` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-14` | PASS | No rewarded continue feature exists (`DEC-010`). | — | N/A — PASS at design |
| `ETH-087` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-17` | PASS | No notification permissions/settings exist; no nagging (`Retention N/A`). | — | N/A — PASS at design |
| `ETH-088` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-18` | PASS | No purchases/social/external links; consent screen is plain-language and rejects as easily as accepts (`analytics-privacy.md` §1). | — | N/A — PASS at design |
| `ETH-089` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-19` | PASS | Independent sound, music, haptics, reduced-motion, high-contrast, text-scale, remap controls (`accessibility-localization.md`). | — | N/A — PASS at design |
| `ETH-090` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-20` | PASS | Analytics consent defaults off; `Decline` equally prominent; withdrawal in Settings; game fully playable after decline (`REQ-032`). | — | N/A — PASS at design |
| `ETH-091` | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-ERROR-01 | `EQ-21` | PASS | Settings make the game more comfortable, never lock content behind configuration; error popup is friendly and recoverable. | — | N/A — PASS at design |
| `ETH-092` | Ad system (NOT APPLICABLE) | `EQ-11` | PASS | `module-activation.md`: Monetization NOT APPLICABLE; no ad placements, SDKs, interstitials or rewarded offers exist. | — | N/A — PASS at design |
| `ETH-093` | Ad system (NOT APPLICABLE) | `EQ-12` | PASS | Tutorial and first 3 levels/first 5 minutes contain no ads because no ads exist anywhere (`DEC-010`). | — | N/A — PASS at design |
| `ETH-094` | Ad system (NOT APPLICABLE) | `EQ-14` | PASS | No rewarded continue-after-fail exists; fail screen has Rewind only (`mechanics.md` §8). | — | N/A — PASS at design |
| `ETH-095` | IAP / shop (NOT APPLICABLE) | `EQ-05` | PASS | No IAP, shop, paid hints, boosters, DLC or paywall; one purchase includes all 24 levels and all endings (`DEC-010`). | — | N/A — PASS at design |
| `ETH-096` | IAP / shop (NOT APPLICABLE) | `EQ-15` | PASS | Hints are free/unlimited; no paid hint product exists (`mechanics.md` §7). | — | N/A — PASS at design |
| `ETH-097` | Notifications & retention (NOT APPLICABLE) | `EQ-07` | PASS | No streaks, daily gifts, daily puzzles or time-gated rewards exist; missing a day costs nothing (`Retention N/A`, `economy.md` §4). | — | N/A — PASS at design |
| `ETH-098` | Notifications & retention (NOT APPLICABLE) | `EQ-17` | PASS | No notifications or push permissions are requested; no return prompts (`DEC-010`). | — | N/A — PASS at design |
| `ETH-099` | Notifications & retention (NOT APPLICABLE) | `EQ-18` | PASS | No social pressure, sharing, chat, external links, purchases or engagement counters (`release-legal.md` §5). | — | N/A — PASS at design |
| `ETH-100` | Analytics (opt-in) & Consent | `EQ-18` | PASS | No PII, location, contacts or free text; analytics off by default; child-safe minimum (`analytics-privacy.md` §1; `ASM-015`). | — | N/A — PASS at design |
| `ETH-101` | Analytics (opt-in) & Consent | `EQ-20` | PASS | Consent is opt-in with reject equal to accept; events queued only after opt-in; withdrawal works; rejecting keeps all gameplay (`analytics-privacy.md` §1-2). | — | N/A — PASS at design |
| `ETH-102` | Analytics (opt-in) & Consent | `EQ-21` | PASS | Analytics exist only to improve fairness/clarity; no manipulative tests or dark-pattern experiments (`analytics-privacy.md` §5). | — | N/A — PASS at design |
| `ETH-103` | Endings EPI-001..003 | `EQ-03` | PASS | Unlock rules are exact and shown: One Pull/Many Repels always available; third way requires 24 free Echoes; no time limit (`narrative.md` §5). | — | N/A — PASS at design |
| `ETH-104` | Endings EPI-001..003 | `EQ-05` | PASS | All three endings are free, including the third way via exploration; Replay Final Choice is free (`economy.md` §5). | — | N/A — PASS at design |
| `ETH-105` | Endings EPI-001..003 | `EQ-06` | PASS | None labelled bad; no scolding; original choices honoured with bittersweet dignity (`narrative.md` §5). | — | N/A — PASS at design |
| `ETH-106` | Endings EPI-001..003 | `EQ-16` | PASS | Relatedness/autonomy: player chooses how the world holds together; friends stay beside Mags (`narrative.md` §3). | — | N/A — PASS at design |
| `ETH-107` | Endings EPI-001..003 | `EQ-21` | PASS | Each epilogue closes with gratitude and a free stop; player is glad they played and chose. | — | N/A — PASS at design |
| `ETH-108` | Accessibility system | `EQ-19` | PASS | All measurable rules: contrast, colourblind glyphs, sound-off, reduced motion, 150% text, keyboard/gamepad, high contrast, flash ≤3/s, captions (`accessibility-localization.md` §1). | — | N/A — PASS at design |
| `ETH-109` | Accessibility system | `EQ-21` | PASS | Accessibility options are free, visible in Settings, and never alter puzzle outcomes or rewards. | — | N/A — PASS at design |
| `ETH-110` | Whole game — Thank You Test | `EQ-21` | PASS | One-sentence test: a player can finish a calm, clever 3–4 hour story with no ads, purchases, timers, guilt or chance; every session ends with closure and a saved, honest result. PASS at design; validate with playtest (`OQ-004`). | — | N/A — PASS at design |
| `ETH-111` | Whole game — Thank You Test | `EQ-16` | PASS | Needs served: competence, curiosity, relatedness, autonomy, calm; not targeted: competition, status, FOMO, grind (`profile.md` §Needs). | — | N/A — PASS at design |

## Audit summary

- Rows: **111** (`ETH-001..ETH-111`).
- Questions covered: **EQ-01..EQ-21** (all present; coverage asserted by `tools/build_ethics.py`).
- Open FIX rows: **0**. Design-stage PASS is not a release claim; build verification and release-candidate re-audit remain `HOLD` (`OQ-004`, `OQ-012`).
- Hard rules check: no paid randomness, gambling look-alike, fake urgency, pay-to-win, paywall, guilt/shame, away-punishment, trap session, deceptive near-miss, purchase prompt during play/tutorial/fail, ads, child pressure, colour-only signal, forced consent or guaranteed-revenue claim exists in this design.
- Thank You Test sentence: *Would the player be glad tomorrow that they played and that they spent what they spent?* **Design answer: Yes** — they receive a complete, calm, generous 3–4 hour game with a free third path earned by attention, no ads, no purchases after the initial price, no timers and no guilt. Validate in playtest.

## Sign-off

| Role | Name | Decision | Date | Exceptions (owner) |
|---|---|---|---|---|
| Game designer / product owner | — (assign at review) | Design-stage ethics audit reviewed | 2026-12-24 | None open; release re-audit pending (QA lead) |
| Accessibility lead | — (assign at review) | Accessibility rows reviewed | 2026-12-24 | Build measurements pending (`TC-A11Y-001..008`) |
| Privacy reviewer | — (assign at review) | Consent/data rows reviewed | 2026-12-24 | Processor/legal review pending (`OQ-010`, `OQ-011`) |
| Producer / legal | — (assign at review) | Release gate owner | — | Release sign-off `HOLD` (`OQ-011`, `OQ-012`) |

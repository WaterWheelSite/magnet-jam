# UI, Screens and Design System — Magnet Jam: The Invisible Kingdom

Owning module: `ui-and-screens.md`. Visual depth/2.5D look rules and world layers are owned by `art-assets.md`; motion IDs by `animation-audio.md`; measurable accessibility rules by `accessibility-localization.md`; story text by `narrative.md`; screen IDs here are referenced everywhere else.

## 1. Screen map and flow

**Platform:** Windows PC (Steam), 1920×1080 reference, mouse + keyboard and gamepad. **No touch, Android back button or WebGL/browser tab focus** in v1.0 (`ASM-002`): Android back, web tab focus loss, browser resize/fullscreen-exit, deep links and notification-entry paths are `N/A — Windows PC only`. PC focus loss / Alt-Tab / minimise is covered by auto-pause rules below. Home/quit confirmation covers lost room state; saves are atomic at level boundaries.

**All 18 screens/popups/overlays:**
`SCR-BOOT-01`, `SCR-MENU-01`, `SCR-MAP-01`, `SCR-PRE-01`, `SCR-GAME-01`, `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-RESULT-01`, `SCR-FAIL-01`, `SCR-CHOICE-01`, `SCR-END-01`, `SCR-JOURNAL-01`, `SCR-SETTINGS-01`, `SCR-HELP-01`, `SCR-CONSENT-01`, `SCR-CREDITS-01`, `SCR-ERROR-01`.

**Explicitly N/A screens (not created):** Shop, Purchase/Restore, Ad offer, Daily Reward, Daily Puzzle, Notification Settings, Rate prompt, Parent Gate, Language selector, separate Loading screen — `N/A — premium one-time PC game with no ads, IAP, notifications, retention loop or launch localization choice; English-only text; boot screen carries the loading state; no external links or social features require a parent gate.` Consent (`SCR-CONSENT-01`) is reachable from Settings and a non-blocking first-run footer link; it never blocks play.

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01 Boot] --> MENU[SCR-MENU-01 Main Menu]
  MENU -->|Continue / New Game| MAP[SCR-MAP-01 Lattice Map]
  MENU -->|Memory Journal| JOURNAL[SCR-JOURNAL-01]
  MENU -->|Settings| SETTINGS[SCR-SETTINGS-01]
  MENU -->|Quit| QUIT[Confirm quit / exit]
  MAP -->|select unlocked room| PRE[SCR-PRE-01 Room Preview]
  MAP -->|Back| MENU
  PRE -->|Enter room| GAME[SCR-GAME-01 Gameplay HUD]
  PRE -->|Back| MAP
  GAME -->|story trigger| STORY[SCR-STORY-01 Story Overlay]
  STORY -->|Continue / Skip| GAME
  GAME -->|Esc / focus loss| PAUSE[SCR-PAUSE-01 Pause]
  GAME -->|H / Hint| HINT[SCR-HINT-01 Hint Panel]
  HINT -->|Back| GAME
  GAME -->|all goals + gate| RESULT[SCR-RESULT-01 Resonance Result]
  GAME -->|fail or hold-reset| FAIL[SCR-FAIL-01 Rewind]
  FAIL -->|auto Rewind <=1 s| GAME
  PAUSE -->|Resume| GAME
  PAUSE -->|Hint| HINT
  PAUSE -->|Settings| SETTINGS
  PAUSE -->|Return to Map (confirm)| MAP
  RESULT -->|Next room| PRE
  RESULT -->|Replay room| GAME
  RESULT -->|Map| MAP
  GAME -->|LVL-04-06 Choice Dais| CHOICE[SCR-CHOICE-01 The Last Polarity]
  CHOICE -->|Back| GAME
  CHOICE -->|Confirm ending| END[SCR-END-01 Ending & Epilogue]
  END -->|Replay Final Choice| CHOICE
  END -->|Map / Journal / Menu| MAP
  END -->|Memory Journal| JOURNAL
  SETTINGS -->|Privacy & Analytics| CONSENT[SCR-CONSENT-01]
  SETTINGS -->|Controls & How to Play| HELP[SCR-HELP-01]
  SETTINGS -->|Credits & Licences| CREDITS[SCR-CREDITS-01]
  CONSENT -->|Back| SETTINGS
  HELP -->|Back| SETTINGS
  CREDITS -->|Back| SETTINGS
  JOURNAL -->|Back| MENU
  ERROR[SCR-ERROR-01 Save/Display Error] -.->|Retry / Load backup / OK| BOOT
```

**Back / navigation rules:**
- `Esc` / gamepad East/Back closes the top popup first, otherwise returns to the parent screen; in `SCR-GAME-01` it always opens Pause (never instantly discards room progress).
- Pause `Return to Map` shows a confirm dialog if the room is mid-progress: `"Leave this room? Room progress resets. Collected Echoes stay."` Default focus = `Stay`.
- Quit from Main Menu or Pause while a room is active confirms; progress already saved at last level/echo is preserved; mid-room state is intentionally not saved.
- Focus loss / Alt-Tab / minimise: within 1 frame enters `ST-PAUSED`, freezes simulation, ducks audio −12 dB then mutes while unfocused, and resumes from the same state after focus return and `Resume`.
- No purchase, consent-blocking or parent-gate path exists; consent never blocks play. No deep links/notifications.
- Every screen has an explicit focus entry and focus return: closing a popup returns focus to the button that opened it; pause returns focus to `Resume`; result returns focus to `Next room`.

## 2. Screen specifications

### `SCR-BOOT-01` — Boot & Splash
| Field | Content |
|---|---|
| Screen ID | `SCR-BOOT-01` |
| Purpose | Load save/settings, preload shared UI/audio, show logo/splash; first launch initialises default save. |
| Requirement IDs | `REQ-021`, `REQ-027` |
| Preconditions | Application start. |
| Layout | Full-screen brand splash (`AST-BRAND-003`) at 1920×1080; centre logo lockup (`AST-BRAND-002`) at 720×280; bottom-centre 480×12 progress bar (`AST-UI-011-track/fill`); bottom-right version text (Body 20 px). Safe area 96 px. |
| Elements | `AST-BRAND-003` splash, `AST-BRAND-002` logo, `AST-UI-011` progress track/fill, body version label. |
| States | Loading (default), first-launch (same), save-recovered (toast after menu), error (opens `SCR-ERROR-01`). |
| Actions | None during boot; auto-navigates when load ≥ minimum 0.8 s and preload complete. |
| Animations in/out | `ANM-UI-003` logo reveal (600 ms) -> `ANM-UI-001` crossfade (250 ms) to Menu. |
| Sounds | `MUS-001` starts at 300 ms fade-in; `SFX-UI-014` (save ready, soft) if save loaded. |
| Back behaviour | No back; cannot skip load. |
| Edge cases | Corrupt save -> load `.bak`; if both fail -> friendly `SCR-ERROR-01` with `Load backup`/`Start fresh` default safe; missing display resolution -> fallback 1920×1080 window; already running instance uses one instance (no data race). |
| Accessibility | No motion dependency; logo has text context; progress bar has `"Loading"` accessible label; reduced motion uses static splash; high contrast preserves title contrast ≥7.99:1. |
| Analytics | `ANL-001` `app_open`, `ANL-002` `first_open` (queued only after consent), `ANL-003` `session_start`. |

### `SCR-MENU-01` — Main Menu
| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Resume/continue journey, start new game, open Memory Journal/Settings, quit. |
| Requirement IDs | `REQ-021`, `REQ-022`, `REQ-023` |
| Preconditions | Boot complete. |
| Layout | 1920×1080: background `AST-WLD-001..004` (Ch1 Cinderworks far/mid/near/foreground as calm home scene) with slow parallax; left 640 px translucent `AST-UI-005-elev1` panel containing logo (`AST-BRAND-002`), progress chip `"Chapter 1 · 0/24 Echoes"`; primary action stack in lower half (one-hand PC mouse-friendly): Continue (448×88, `AST-UI-001`), New Game (`AST-UI-002`, hidden/disabled `"Continue"` if no save), Memory Journal, Settings, Quit; footer small link `"Privacy & analytics choices"` opening Consent; right side shows Mags idle animation `ANM-MAG-001` and floating island layer; no store/ads. |
| Elements | `AST-UI-005`, `AST-UI-001`, `AST-UI-002`, `AST-UI-003` icon buttons for sound/music/settings? Settings only; `AST-BRAND-002`, `AST-ICO-006`, `AST-ICO-010`, `AST-ICO-021`, `AST-ICO-035`, `AST-UI-015` toast, `AST-UI-020` badge `"NEW"` on Journal if unseen. |
| States | No save (Continue disabled text `"No journey yet"`; New Game primary), save exists (Continue primary largest, New Game secondary with overwrite confirm), post-game (Continue -> map, Journal shows ending shelf), consent prompt dismissed (footer link remains). |
| Actions | Continue -> `SCR-MAP-01` (focus: current node); New Game -> confirm overwrite if save -> `SCR-MAP-01` (reset progress after confirm) and `ANL` via `ANL-008`; Journal -> `SCR-JOURNAL-01` (`ANL-029`); Settings -> `SCR-SETTINGS-01`; Quit -> confirm -> exit; Privacy link -> `SCR-CONSENT-01` (`ANL-023`). |
| Animations in/out | `ANM-UI-001` in; `ANM-UI-004` ambient menu loop (Mags idle, slow layer drift, 12 s loop); popup `ANM-UI-008/009`; `ANM-UI-002` out to Map/Journal/Settings. |
| Sounds | `MUS-001`; `SFX-UI-001` tap, `SFX-UI-002` back, `SFX-UI-005/006` popup, `SFX-UI-003/004` toggles. |
| Back behaviour | Esc closes top confirm/dialog; with no dialog opens Quit confirm (default Stay). |
| Edge cases | Rapid double-click Continue ignores second input for 300 ms; Save from future version -> error popup; window resize reflows panel; long text scales with clamp. |
| Accessibility | Focus starts on Continue (or New Game); logical order top→bottom; 88 px targets; high-contrast panel outline; reduced motion stops parallax/ambient drift; captions not needed. |
| Analytics | `ANL-038` `menu_action` (param action: continue/new_game/journal/settings/quit/consent); `ANL-029` journal_open; `ANL-023` consent_shown. |

### `SCR-MAP-01` — Lattice Map (chapter & room select)
| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Show the four chapters/24 rooms as a floating Lattice map; choose the next unlocked room, see Echo/pip progress, open Journal, return to menu. |
| Requirement IDs | `REQ-015`, `REQ-017`, `REQ-021`, `REQ-022` |
| Preconditions | Boot/New Game/Menu Continue or Result/Ending `Map`. |
| Layout | Full-screen world map illustration using `AST-WLD-001..016` vignettes; top bar: Chapter tabs `AST-UI-004` (CH-01..CH-04) with lock glyphs; left 420 px `AST-UI-005-elev1` progress panel: chapter title, `"Echoes 0/24"`, pips total, `"Next: LVL-01-01"`; centre/right node graph with 6 `AST-UI-012` nodes per chapter connected by path lines; bottom-right controls `AST-ICO-018` Back, `AST-ICO-021` Journal, `AST-ICO-010` Settings. Current node is largest, focused with `AST-UI-017-map_node`. Chapter map shows 4 chapter frames, each with 6 node markers and Echo badge (found/empty), no timer or events. |
| Elements | `AST-UI-004` tabs, `AST-UI-012` nodes (states locked/available/current/complete/echo_found), `AST-UI-005`, `AST-UI-020` badges, `AST-UI-013` no (choice sigils not on map), `AST-ICO-006`, `AST-ICO-023`, `AST-ICO-018`, `AST-ICO-021`, `AST-ICO-010`. |
| States | Locked chapter (silhouette + name + `"Complete <level>"`), unlocked chapter, node locked/available/current/complete/echo_found, post-game cleanup markers (Echo remaining marker on nodes), all complete (ending shelf badge). |
| Actions | Select available/current/complete node -> `SCR-PRE-01` (`ANL-008` level_preview_open); locked node -> toast `"Complete <previous room> to open this path"` + `SFX-UI-008`; switch chapter tab -> `SFX-UI-007`; Back -> `SCR-MENU-01`; Journal -> `SCR-JOURNAL-01`; Settings -> `SCR-SETTINGS-01`. |
| Animations in/out | `ANM-UI-001` in; `ANM-UI-005` node unlock; `ANM-UI-006` path draw on chapter clear; `ANM-UI-007` Mags avatar move to selected node; ambient floating markers (`ANM-WLD-*` layers paused when popup open). |
| Sounds | `MUS-002`; `SFX-UI-001/002/007/008`, `SFX-UI-013` chapter unlock stinger handled on Result first. |
| Back behaviour | Esc -> `SCR-MENU-01`; popup first. |
| Edge cases | No save -> CH-01 only; rapid node double-click debounced 300 ms; selecting locked node does not open Preview; long chapter names scale; post-game all nodes replayable; focus returns to selected node after Preview. |
| Accessibility | Full keyboard/gamepad node navigation in level order; `+`/`−` glyph and text on chapter locks; Echo badge shape + count, not colour only; reduced motion makes path/node changes static; focus ring 4 px `#FFE27A` + 2 px ink. |
| Analytics | `ANL-008` `level_preview_open` (param level_id, chapter, echo_count, pips_total); `ANL-029` journal_open. |

### `SCR-PRE-01` — Room Preview
| Field | Content |
|---|---|
| Screen ID | `SCR-PRE-01` |
| Purpose | Show truthful goal preview, Echo availability and optional par before entering; let player start or go back. |
| Requirement IDs | `REQ-021`, `REQ-023`, `REQ-013` |
| Preconditions | Available node selected on Map or Next from Result. |
| Layout | 1920×1080: background dimmed map; centred 1100×700 `AST-UI-006-compact` popup; header: chapter tag + room number + title (H1 40 px); left 420 px: goal text (Body 24), object glyph row (`AST-ICO-001/002/003/004/008`), `"Echo 0/1"` chip, `"Par x actions"` optional tag, `"Best pips"` `AST-UI-010` pips; right 520 px: small isometric/2D room vignette built from the room's `AST-WLD-*` and object art; bottom actions: Enter room (primary 360×80), Back (secondary). No reward chest or exaggerated claim; preview matches actual result rules. |
| Elements | `AST-UI-006`, `AST-UI-001`, `AST-UI-002`, `AST-UI-010`, `AST-ICO-006`, `AST-ICO-008`, `AST-ICO-028`, `AST-ICO-018`, `AST-UI-014` tutorial prompt glyphs if tutorial room. |
| States | First visit (Echo empty, best pips empty), revisited (Echo found/not, best pips filled), post-game cleanup (Echo remaining highlighted), locked (not reachable). |
| Actions | Enter -> `SCR-GAME-01` (`ANL-009` level_start); Back -> `SCR-MAP-01`; Story-before plays after Enter before playable, not as a blocking popup here. |
| Animations in/out | `ANM-UI-008` in, `ANM-UI-009` out; room vignette static with subtle 2.5D parallax only when not reduced motion. |
| Sounds | `SFX-UI-005/006`, `SFX-UI-001/002`, `MUS-002` ducked −6 dB. |
| Back behaviour | Esc -> `SCR-MAP-01`; focus returns to level node. |
| Edge cases | Rapid Enter double-tap debounced; Echo already collected shows check not empty promise; no timing/limited offer; if save changed (node completed elsewhere) refresh values on open. |
| Accessibility | Goal text max 2 short lines plus icon; 44+ px labels; focus Enter; screen reader announces title, goal, Echo status, par, best pips; reduced motion static vignette. |
| Analytics | `ANL-008` `level_preview_open` already fired; Enter fires `ANL-009` `level_start` (level_id, first_attempt, echo_owned). |

### `SCR-GAME-01` — Gameplay HUD
| Field | Content |
|---|---|
| Screen ID | `SCR-GAME-01` |
| Purpose | Play the room with readable polarity, goal, Echo, hint and pause affordances. |
| Requirement IDs | `REQ-005`, `REQ-014`, `REQ-021`, `REQ-022`, `REQ-030` |
| Preconditions | Entered from Preview after loading/validating room and any `storyBefore` beat. |
| Layout | 1920×1080 playfield with 96 px safe margins for HUD: top-left `AST-UI-005-elev0` HUD panel (room title small + goal counter `"2 of 3 latches"` + Echo chip `"0/1"` — no timer); top-right: Pause icon button `AST-UI-003` 64×64, Echo Sense icon hint; bottom-left: context prompt panel `AST-UI-014` (only when relevant, max 1 line ≤40 chars) with device glyph; bottom-right: `AST-UI-010` optional pip tracker? Avoid pressure: show only `"Par x"` in pause, not live action count in HUD; live action count hidden to keep calm, visible in Pause (`Actions x / par y`, rewinds). Reticle/tether overlays over playfield; tutorial hand/arrow via `AST-UI-014`; story beats open `SCR-STORY-01` overlay. |
| Elements | `AST-UI-005-elev0`, `AST-UI-003` pause/hint/sense, `AST-ICO-003/004/006/007/008`, `AST-UI-014` prompts, `AST-UI-018` reticle/cursor states, `AST-UI-015` toasts, `AST-ICO-024` check, `AST-BRAND` none. |
| States | Playing; Grip targeting valid/invalid; attached; rewinding; story paused; hint highlighted; pause/focus-lost; Echo collected toast; goal counter increments; null-field suppressed; low-health not applicable; no fail timer. |
| Actions | All `CTRL-01..10` gameplay actions; Pause opens `SCR-PAUSE-01`; Hint opens `SCR-HINT-01`; Show step ghost path; Story continue/skip; Echo Sense toggle/hold. |
| Animations in/out | `ANM-UI-001` fade in from Preview; `ANM-UI-034` Echo Sense pulse; `ANM-UI-024/025` hints; `ANM-UI-033` tutorial prompt in; `ANM-UI-027` fail overlay; `ANM-UI-002` fade out to Result. |
| Sounds | Chapter `MUS-003..007`; all `SFX-MAG-*`, `SFX-OBJ-*`, `SFX-SOUL-*`; HUD `SFX-UI-017/018`. |
| Back behaviour | Esc -> Pause (not quit); focus loss -> Pause automatically. |
| Edge cases | Simultaneous win/fail resolves win; rapid switch buffered once; pause during tether records state; focus loss stops simulation; Echo toast doesn't block input; target breaks show strain; no target shows soft dim; app minimise safe. |
| Accessibility | All polarity/state cues use shape glyphs + text/captions; prompt panel text 24 px (scales 150%); high-contrast outlines; reduced motion removes shake/zoom/particles but keeps static outlines; input remap; hold/toggle; no rapid inputs required; HUD never hides pause/hint; screen-reader announces goal counter/Echo/prompt changes via live region. |
| Analytics | `ANL-009` level_start (already), `ANL-010` level_win, `ANL-011` level_fail (reason void/arc), `ANL-013` checkpoint_rewind (manual), `ANL-012` level_quit, `ANL-014` hint_open, `ANL-016` echo_collect, `ANL-018` story_beat_shown, `ANL-020` pause_open. |

### `SCR-STORY-01` — Story Beat Overlay
| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Deliver one two-line story beat with speaker, without forcing a cutscene. |
| Requirement IDs | `REQ-018`, `REQ-021`, `REQ-030` |
| Preconditions | Level data triggers `storyBefore`/`storyMid`/`storyAfter`; not during pause/hint. |
| Layout | Full-width bottom letterbox band 1920×300 over frozen gameplay (gameplay dimmed 55%); left 300×300 speaker portrait/pose (`AST-CHAR-002/003/006`, or a Mags icon for `CH-01`); centre 1100 px `AST-UI-006-compact` story card: speaker name (Subheading), two lines (Body 28, max 2 lines each), line 2 appears after Continue/advance; bottom-right buttons: Continue (primary), Skip (secondary), `AST-ICO-035`. No text baked in art. |
| Elements | `AST-CHAR-*` speaker art, `AST-UI-006`, `AST-UI-001`, `AST-UI-002`, `AST-ICO-035`, `AST-UI-015` optional, `AST-ICO-019` none. |
| States | Line 1, line 2, completed (auto-fade to previous flow), skipped (same as completed), replay (from Journal non-blocking overlay with Close). |
| Actions | Continue/Enter -> next line or close (`SFX-UI-019`); Skip/Esc -> close whole beat (sets `seenBeats`, `ANL-019`); gamepad South continue, East skip. No Pause during story (Esc = Skip, consistent). |
| Animations in/out | `ANM-UI-022` card in (220 ms), `ANM-UI-021` text reveal (30 ms/char capped 900 ms; instant in reduced motion), `ANM-UI-023` out (180 ms). |
| Sounds | Speaker hum/chirp (`SFX-SOUL-*`) soft; `SFX-UI-019` advance; music ducked −6 dB during overlay. |
| Back behaviour | Esc = Skip entire beat; no penalty; beat still saved as seen for Journal replay. |
| Edge cases | Rapid Continue debounced 200 ms; skip during line 1 closes cleanly; window focus loss auto-pauses underlying game and holds overlay; missing key shows `[story.stb_nnn.line1]` in dev only and fails validator before build. |
| Accessibility | Full text displayed (not timed); captions equal text; 150% text wraps no clipping; screen reader reads speaker + both lines; reduced motion instant card; high-contrast border; no audio-only meaning. |
| Analytics | `ANL-018` `story_beat_shown` (beat_id, level_id), `ANL-019` `story_beat_skipped` (beat_id, line_index). |

### `SCR-PAUSE-01` — Pause
| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Stop safely, resume, review controls/hints/actions, open settings, restart checkpoint or leave to map. |
| Requirement IDs | `REQ-011`, `REQ-021` |
| Preconditions | `ST-PLAY` or auto focus-loss pause. |
| Layout | Full-screen dimmed gameplay (no blur in low preset; 45% `#050916`); centre-left 520×760 `AST-UI-006` popup: title `"Paused"`; buttons stack: Resume (primary), Hint (`AST-ICO-007`), Controls & Help (`AST-ICO-017`), Settings (`AST-ICO-010`), Restart checkpoint (secondary, shows `"Counts as a rewind"`), Return to Lattice Map (secondary, confirm if mid-room), Quit to Main Menu (secondary, confirm). Footer info: `"Actions x / par y · Rewinds z · Echo x/1"` and `"Progress saves at room end and Echo pickup."` No purchase/ad/notification. |
| Elements | `AST-UI-006`, `AST-UI-001`, `AST-UI-002`, `AST-UI-003`, icons `AST-ICO-007/017/010/018/022`, `AST-UI-010` optional pips, `AST-UI-015`. |
| States | Normal pause, auto-paused (focus loss; title `"Paused — welcome back"`), mid-room leave confirmation, restart confirmation only if Echo uncollected? Keep simple: Restart checkpoint immediate with 0.5 s hold? Button press restarts and counts as rewind; Return to Map confirms. |
| Actions | Resume -> `SCR-GAME-01`; Hint -> `SCR-HINT-01`; Controls -> `SCR-HELP-01`; Settings -> `SCR-SETTINGS-01`; Restart checkpoint -> confirm (default Stay) or hold? We'll use confirm dialog: `"Restart from last lantern? Counts as a rewind."` default Stay; Return to Map -> confirm default Stay; Quit -> confirm default Stay. |
| Animations in/out | `ANM-UI-008/009` popup 160 ms; music paused/ducked −8 dB; no ambient layer motion while paused. |
| Sounds | `SFX-UI-005/006`, `SFX-UI-001/002`; music ducks and holds. |
| Back behaviour | Esc = Resume; if modal open, closes modal first. Focus loss enter = auto pause, on focus return popup stays with focus Resume. |
| Edge cases | Double Esc debounced 300 ms; pause while tether/settle safe (no catch-up on resume); pause during story not allowed; app minimise freezes; no autosave mid-room beyond Echo. |
| Accessibility | 48+ px targets; focus order Resume→Hint→Controls→Settings→Restart→Return→Quit; screen reader announces state + stats; high contrast; reduced motion static; text 150% expands panel with scroll if needed. |
| Analytics | `ANL-020` `pause_open` (level_id, reason: user/focus), `ANL-013` checkpoint_rewind on confirm, `ANL-012` level_quit on leave map/quit. |

### `SCR-HINT-01` — Hint Panel
| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Offer free, validated nudges and step highlights; explain without shaming. |
| Requirement IDs | `REQ-013`, `REQ-021` |
| Preconditions | Opened from Gameplay (`H`) or Pause; never from Result/Fail automatically except the quiet assist offer after 3 rewinds. |
| Layout | Right-side 640×620 `AST-UI-005-elev2` panel (gameplay dimmed 35% but visible); title `"Need a nudge?"`; three tier buttons: `Nudge` (orientation only), `Next move` (polarity + target), `Show step` (ghost path + brief text) each 400×64; content area 560×220 with text (Body 24) + glyph icons; footer buttons: `Close` (primary), `Restart from lantern` (secondary, confirms). `"Hints are always free."` caption; no ad, purchase, countdown. |
| Elements | `AST-UI-005-elev2`, `AST-UI-001`, `AST-UI-002`, `AST-UI-004` tabs for tier, `AST-ICO-007`, `AST-ICO-001/002/003/004/028`, `AST-UI-014` prompt icons, `AST-UI-015`. |
| States | Tier 1/2/3 content, step complete (auto-advances to next canonical step or shows `"Step complete"`), irreversible state (offers restart), no hint available (invalid data -> dev error, release shows friendly `"No hint for this room"`; validator prevents). |
| Actions | Select tier -> show hint (`ANL-015` hint_step_shown); Next hint -> advance to following canonical step if current done; Close -> `SCR-GAME-01`; Restart -> confirm -> `SCR-REWINDING`. Hints never change pips/Echoes. |
| Animations in/out | `ANM-UI-008` panel in, `ANM-UI-024` target highlight pulse, `ANM-025` text reveal, `ANM-UI-009` out. |
| Sounds | `SFX-UI-017` open, `SFX-UI-001/002`, `SFX-UI-007` tab; no failure buzzer. |
| Back behaviour | Esc -> close to Gameplay (not Pause); focus returns to Hint button or prior focus. |
| Edge cases | Rapid tier clicks debounced 250 ms; hint step references target no longer in same state -> shows restart option; opened in Pause -> Close returns to Pause or Gameplay? Return to caller (`Pause`), focus restores. |
| Accessibility | Text 24 px min and 150% scale; tier buttons labelled `Nudge`, `Next move`, `Show step`; icons + text; reduced motion static outline/dashed ghost path; sound-off no meaning lost; screen reader reads hint text and target name. |
| Analytics | `ANL-014` `hint_open` (level_id, source: gameplay/pause/assist), `ANL-015` `hint_step_shown` (level_id, step_index, tier). |

### `SCR-RESULT-01` — Resonance Result
| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-01` |
| Purpose | Close a solved room with honest pips/Echo/action summary, save, and offer Next/Replay/Map. |
| Requirement IDs | `REQ-009`, `REQ-017`, `REQ-021`, `REQ-022` |
| Preconditions | Win condition met and `ST-RESULT` entered (after final story beat? Order: gameplay win -> result, then `storyAfter` shown before return to map when Next; story beats are triggered around result). We define: if `storyAfter`, it plays after the pip reveal and before leaving result, skippable. |
| Layout | 1920×1080: dimmed room; centre 1080×760 `AST-UI-006` result panel; header `"Room Re-threaded"` + room title; centre `AST-UI-010` 3 large pips filling sequentially; below: Echo row `"Memory Echo: Found / Not found this time"` with `AST-ICO-006`; stats row `"Actions x / par y"`, `"Rewinds z"` (no time pressure stat); buttons: Next room (primary, hidden if final room -> `"See the Last Polarity"`/`"Return to Map"`), Replay room (secondary), Lattice Map (secondary), Memory Journal (tertiary). No star store, no chest, no ad, no purchase. |
| Elements | `AST-UI-006`, `AST-UI-010-pip1/2/3/empty`, `AST-UI-001/002/003`, `AST-ICO-006`, `AST-ICO-024`, `AST-ICO-023`, `AST-ICO-005` no, `AST-ICO-018`, `AST-UI-020` badge for new chapter. |
| States | 1 pip (complete, no Echo), 2 pips (Echo), 3 pips (Echo + par + 0 rewinds), new best, chapter complete (milestone card `ANM-RWD-012`), final room (no Next room; choice/ending flow handled in-room before result). |
| Actions | Next room -> next level Preview (or Map if chapter end) (`SFX-UI-001`); Replay -> `SCR-GAME-01` at start lantern; Map -> `SCR-MAP-01`; Journal -> `SCR-JOURNAL-01`; story-after Continue/Skip plays when advancing. |
| Animations in/out | `ANM-UI-026` panel in 300 ms; `ANM-RWD-007` payoff; `ANM-UI-017` pip fill; `ANM-UI-018` progress count; `ANM-UI-002` fade out. |
| Sounds | `MUS-011` win stinger after quiet dip; `SFX-UI-010/011/012` pip notes; `MUS-014` chapter milestone if chapter end; no fail sound. |
| Back behaviour | Esc -> Map (progress already saved); if story-after pending, Esc skips it first. |
| Edge cases | Rapid Next double-click debounced 400 ms; if save fails -> `SCR-ERROR-01` after result with Retry/Save backup; replay preserves best pips; no Echo means pip 2/3 empty with honest label `"Find the Echo to earn this pip"`. |
| Accessibility | Pips have text labels (`"1 of 3: Complete"`, `"2 of 3: Echo found"`, `"3 of 3: Par actions and no rewinds"`); screen reader reads all; reduced motion static panel/pips; high contrast; 150% text scrolls panel if needed. |
| Analytics | `ANL-010` `level_win` (level_id, actions, par, rewinds, echo_collected, pips, first_clear), `ANL-017` `level_pip_result` (level_id, pips, category), `ANL-028` chapter_unlock (chapter, level_id). |

### `SCR-FAIL-01` — Rewind / Soft-Fail Overlay
| Field | Content |
|---|---|
| Screen ID | `SCR-FAIL-01` |
| Purpose | Recover from a void or Frayed Arc gently and fast; never punish or sell a continue. |
| Requirement IDs | `REQ-010`, `REQ-021`, `REQ-030` |
| Preconditions | `Mags` crosses `killY` or touches active Frayed Arc and win did not resolve. |
| Layout | Full-screen soft indigo overlay `#0B1020` 70%, centre 720×320 `AST-UI-006-compact`: title `"The thread slipped."`, body `"Let's rewind to the last lantern."`; progress line `"Rewinding…"`; primary `Rewind` button auto-activates at 0.35 s; secondary `Hint` (opens Hint panel while paused? Simpler: on entering fail, sim frozen, Hint opens `SCR-HINT-01` over overlay without auto-rewind; Close returns and continues rewind). No ad, purchase, life count, sad character begging. |
| Elements | `AST-UI-006`, `AST-UI-001`, `AST-UI-002`, `AST-ICO-007`, `AST-ICO-022`, `AST-UI-015` optional `"Nudge?"` after 3 rewinds. |
| States | Auto-rewind countdown 0.35 s, paused for Hint, assist offer after 3 rewinds (`"Need a nudge? [H] Hint   [Esc] Keep trying"`), reduced-motion static. |
| Actions | Rewind (primary, auto after 0.35 s) -> `SCR-GAME-01` at lantern; Hint -> `SCR-HINT-01`; Esc -> Pause (cancels auto-rewind while paused); after 3 rewinds, `Hint` or `Keep trying`. |
| Animations in/out | `ANM-UI-027` overlay in 120 ms; `ANM-MAG-011` wisp (reduced: static); out at 180 ms once restore complete. |
| Sounds | `MUS-012` soft descending two-note cue (E4–C4, 400 ms), `SFX-MAG-012`, no buzzer; music ducks −8 dB, resumes after. |
| Back behaviour | Esc opens Pause (does not discard); Rewind is default action; no quit shortcut. |
| Edge cases | Fail during story/hint impossible (sim frozen); repeated fails queue no duplicate overlays; simultaneous win+fail resolves win; Echoes persist (caption `"Echoes stay with you."`). |
| Accessibility | Text + icon, no red-only or flash; reduced motion no wisp; screen reader announces `"Rewinding to last lantern"`; 150% text; high contrast; sound-off fully clear. |
| Analytics | `ANL-011` `level_fail` (level_id, reason: void/arc, rewind_count, attempts), `ANL-013` on manual reset path. |

### `SCR-CHOICE-01` — The Last Polarity Choice
| Field | Content |
|---|---|
| Screen ID | `SCR-CHOICE-01` |
| Purpose | Present the three endings truthfully and let the player choose or step back; never pressure or preselect. |
| Requirement IDs | `REQ-017`, `REQ-023`, `REQ-020`, `REQ-018` |
| Preconditions | `LVL-04-06` engine aligned and Mags interacts with `CHOICE-DAIS`; `preChoiceSnapshot` saved. |
| Layout | 1920×1080: engine chamber background dimmed 45%; header `"The Lattice Is Listening"`; three equal 520×620 choice cards in a row, each with `AST-UI-013` sigil (pull/repel/balance), title, 2-line consequence (Body 24), unlock line; card 3 disabled if `echoCount < 24` with `"Find all 24 Memory Echoes (x/24)"` and `Memory Journal` link; no card styled as "correct"; bottom actions: `Confirm choice` (disabled until a selection; confirm dialog repeats exact ending name and `"This ending can be replayed from the ending screen."`), `Back to the engine` (secondary, returns to play at dais with state intact), `Memory Journal` (link). `Echo count x/24` visible top-right. No timer, no countdown, no purchase. |
| Elements | `AST-UI-006` invisible full layout background, `AST-UI-007` cards, `AST-UI-013` sigils, `AST-UI-001/002`, `AST-ICO-006`, `AST-ICO-021`, `AST-ICO-023/024`. |
| States | No selection, selected card (`AST-UI-017` focus/selected), balanced locked vs unlocked, confirm dialog, confirm success, Back. |
| Actions | Select card -> preview focus (`ANM-UI-029`, `SFX-UI-007`); Confirm -> dialog -> `SCR-END-01` (`ANL-026` ending_chosen; `SFX-UI-020`); Back -> `SCR-GAME-01` (`ANL-035` final_choice_back); Journal -> `SCR-JOURNAL-01`. |
| Animations in/out | `ANM-UI-008` in, `ANM-UI-029` sigil focus, `ANM-RWD-013` commit on confirm, `ANM-UI-030` ending fade. |
| Sounds | `MUS-008` at open; `MUS-009` or `MUS-010` starts on confirm after quiet dip; `SFX-UI-007/020/001/002`. |
| Back behaviour | Esc -> Back to engine at dais (no choice recorded; pre-choice snapshot intact); if confirm dialog open, Esc closes dialog. |
| Edge cases | Balanced option state recomputed on open and at confirm; 23/24 cannot confirm balanced; changing selection safe; double confirm debounced 400 ms; Alt-Tab pauses/keeps choice screen, no timeout. |
| Accessibility | Cards keyboard/gamepad focusable in order Pull→Repel→Balance; disabled card still focusable to read requirement; text labels describe consequence; no colour-only distinction (sigils + titles); 150% text wraps/scrolls; reduced motion static cards; screen reader reads full consequence and lock reason. |
| Analytics | `ANL-025` `choice_screen_open` (echo_count, balanced_unlocked, prior_endings), `ANL-026` `ending_chosen` (ending_id, echo_count, balanced_unlocked), `ANL-035` `final_choice_back`. |

### `SCR-END-01` — Ending & Epilogue
| Field | Content |
|---|---|
| Screen ID | `SCR-END-01` |
| Purpose | Deliver the chosen ending, epilogue card and warm closure; allow replaying the final choice or stopping. |
| Requirement IDs | `REQ-009`, `REQ-018`, `REQ-023`, `REQ-021` |
| Preconditions | Ending confirmed at `SCR-CHOICE-01`. |
| Layout | 1920×1080: full ending illustration `AST-END-001` (pull), `AST-END-002` (repel), `AST-END-003` (balanced); lower 420 px translucent `AST-UI-005-elev1` panel: ending title, epilogue closing lines (2 lines), short epilogue paragraph (≤45 words), `EPI-xxx` card, buttons: `Replay Final Choice` (primary if post-game; restores pre-choice snapshot), `Return to Lattice Map`, `Memory Journal`, `Main Menu`; footer `"Thank you for playing."`; no rating prompt, no ad, no purchase, no countdown. |
| Elements | `AST-END-001/002/003`, `AST-UI-005`, `AST-UI-001/002`, `AST-ICO-022/020/021/019`, `AST-UI-020` badge for new card. |
| States | First ending, replay ending (shows seen badge), post-game Echo cleanup hint (if <24: `"x Echoes are still waiting on the map."` neutral, not guilt), all Echoes found. |
| Actions | Replay Final Choice -> `SCR-CHOICE-01` with pre-choice snapshot; Return to Map -> `SCR-MAP-01` post-game; Journal -> `SCR-JOURNAL-01`; Main Menu -> `SCR-MENU-01`; Esc -> Main Menu confirm? Simpler: Esc opens confirm `"Return to Main Menu? Your ending is saved."` default Stay. |
| Animations in/out | `ANM-UI-030` ending fade, `ANM-RWD-014` epilogue closure, illustration static with very slow ambient drift (paused in reduced motion), `ANM-UI-001` in. |
| Sounds | `MUS-009` (balanced) or `MUS-010` (pull/repel) warm outro; no stinger after; `SFX-UI-001/002`. |
| Back behaviour | Esc opens `Return to Main Menu?` confirm, default Stay; ending saved before screen. |
| Edge cases | App killed during ending: `endingChosen`/`finaleCleared` saved before display; replaying ending idempotent; balanced ending text never shames other choices; closing app at epilogue safe. |
| Accessibility | Full epilogue text; illustration has alt description in Journal/caption; 150% text panel scrolls; reduced motion static illustration; screen reader reads ending title, closing lines, options; no audio-only meaning. |
| Analytics | `ANL-026` already, `ANL-027` `epilogue_viewed` (ending_id, echo_count, total_time_bucket), `ANL-036` echo_cleanup_start if Map chosen with Echoes remaining? Only if desired; we'll define `ANL-036` as `postgame_cleanup_open`. |

### `SCR-JOURNAL-01` — Memory Journal
| Field | Content |
|---|---|
| Screen ID | `SCR-JOURNAL-01` |
| Purpose | Replay seen story beats, inspect Echo lore, view ending cards and collection progress; no gameplay effect. |
| Requirement IDs | `REQ-017`, `REQ-018`, `REQ-021` |
| Preconditions | Accessible from Main Menu, Map, Pause (view-only), Result/Ending; always available from first launch. |
| Layout | 1920×1080: top tabs `AST-UI-004`: Echoes, Story, Cast, Endings, World; left 360 px chapter list (4 chapters) with `x/6 Echoes`; centre 1100×760 scrollable grid of `AST-UI-016` cards (echo/character/location/ending): empty card shows silhouette + `"Undiscovered"`; collected card shows art, title, 2-line lore, source level; right detail panel when selected: large card, `"Replay beat"` button for Story entries, `"Source: LVL-xx-yy"` with Jump to Map link (if level unlocked). Top-right: `x/24 Echoes`, `x/3 endings`; Back button. No purchases, no hints for sale, no timers. |
| Elements | `AST-UI-004`, `AST-UI-016`, `AST-UI-020`, `AST-UI-007` card frame, `AST-UI-001/002`, `AST-ICO-018/021/006/022`, `AST-UI-011` scroll bar via components. |
| States | Empty, partial, complete (24/24), new card badge, story card unseen/seen, ending locked/unlocked, locked echo detail with `"Find it in LVL-xx-yy"` (if level completed shows level name; if not yet reached `"Keep exploring"` — no spoiler name if not unlocked? Simpler show silhouette + chapter only until found). |
| Actions | Tabs -> `SFX-UI-007`; select card -> detail; Replay beat -> `SCR-STORY-01` replay overlay (non-blocking, Close returns to Journal); Jump to Map -> `SCR-MAP-01` if chapter unlocked; Back -> caller (`Menu`/`Map`/`Pause`/`Result`/`Ending`). |
| Animations in/out | `ANM-UI-028` journal open, `ANM-UI-035` list scroll, `ANM-UI-016` tab switch, card `AST-UI-016` hover/focus static in reduced motion. |
| Sounds | `MUS-002` (menu/map journal) or ducked current music when opened from Pause/Result; `SFX-UI-005/006/007/001/002`. |
| Back behaviour | Esc -> caller screen; replay overlay Esc closes overlay first. |
| Edge cases | Empty journal shows helpful text `"Memories appear here as you re-thread Ferrum."`; many cards scroll smoothly; 150% text wraps cards with scroll; card selection persists per tab; no spoilers in locked names beyond level title. |
| Accessibility | Keyboard/gamepad grid navigation with visible focus; cards have full text labels; empty cards announce `"Undiscovered Echo"`; reduced motion static; text scale 150%; captions in replay. |
| Analytics | `ANL-029` `journal_open` (source, tab, echo_count, story_seen_count). |

### `SCR-SETTINGS-01` — Settings
| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | Configure audio, video, gameplay, controls, accessibility and privacy; all changes save immediately. |
| Requirement IDs | `REQ-021`, `REQ-030`, `REQ-031`, `REQ-032` |
| Preconditions | From Main Menu or Pause. |
| Layout | 1920×1080: full-screen background `AST-WLD-001..004` dimmed 70%; centre 1280×840 `AST-UI-006`; left nav tabs `AST-UI-004`: Audio, Video, Gameplay, Controls, Accessibility, Privacy; right 900×680 panel with rows: Audio (Master, Music, SFX sliders 0–100%, Haptics toggle), Video (Fullscreen, VSync, Quality Low/Medium/High, Screen shake toggle), Gameplay (Grip mode Hold/Toggle, Aim assist Standard/Strong/Cycle only, Rewind hold 0.5/0.2 s, Tutorial tips On/Off, Assist prompt On/Off), Controls (remap grid for `CTRL-01..10` keyboard/gamepad, Reset defaults), Accessibility (Text size 100–150%, Reduced motion, High contrast, Colourblind palette Standard/Deuteranopia/Protanopia/Tritanopia? Shape backups always on; Sound-off cues always on, Subtitles always on), Privacy (Analytics consent toggle, `"Review privacy & analytics"` opens `SCR-CONSENT-01`), plus `Controls & How to Play`, `Credits & Licences`, `Back`. No Language tab (English only). |
| Elements | `AST-UI-006`, `AST-UI-004`, `AST-UI-008` toggles, `AST-UI-009` sliders, `AST-UI-001/002/003`, `AST-UI-015` toast `"Saved"`, icons `AST-ICO-010/011/012/013/014/015/016/017/018/006`. |
| States | Defaults, changed (toast + auto-save), remap listening state, conflict warning, reset-to-defaults confirm, consent status On/Off, text scale preview. |
| Actions | Change any setting -> apply immediately + save + `ANL-021`/`ANL-022`; remap -> listen for next input, conflicts swap if safe or show warning; Review privacy -> `SCR-CONSENT-01`; Controls -> `SCR-HELP-01`; Credits -> `SCR-CREDITS-01`; Back -> caller (`Menu`/`Pause`). |
| Animations in/out | `ANM-UI-008/009` popup; `ANM-UI-015/016` toggle/tab; `ANM-UI-018` slider fill live; no ambient drift while open. |
| Sounds | `SFX-UI-003/004` toggles, `SFX-UI-001/002` buttons, `SFX-UI-014` save; volume changes preview on release. |
| Back behaviour | Esc -> caller; unsaved? all auto-saved; if currently listening for remap, Esc cancels listening only. |
| Edge cases | Volume 0 does not disable UI cues (visual/text remain); remap duplicate key resolves by swap or warning; corrupt settings fall back to defaults; text scale updates live without losing focus; changing quality prompts `"Applied immediately"` no restart. |
| Accessibility | All controls keyboard/gamepad reachable; sliders step 5% and announce value; toggles labelled On/Off; 150% text scrolls panel; focus ring; no colour-only selected state; reduce motion removes transitions. |
| Analytics | `ANL-021` `settings_changed` (setting_key, value_bucket), `ANL-022` `accessibility_changed` (feature, enabled), `ANL-024` consent_changed only on consent screen. |

### `SCR-HELP-01` — Controls & How to Play
| Field | Content |
|---|---|
| Screen ID | `SCR-HELP-01` |
| Purpose | Teach controls and magnetic rules without requiring a manual; replay tutorial tips. |
| Requirement IDs | `REQ-003`, `REQ-013`, `REQ-021`, `REQ-030` |
| Preconditions | From Settings or Pause. |
| Layout | 1920×1080 dimmed background; centre 1280×820 `AST-UI-006`; left column: control table (`CTRL-01..10`) with current key/gamepad glyphs and descriptions; right column: 6 illustrated rule cards `AST-UI-014` (Move/Hop, Switch, Grip pull/push, Magnet Ride, Chain, Souls/Aura) each with `+`/`−` glyphs and 1 short line; top tabs `AST-UI-004`: Controls, Magnetic Rules, Tips; bottom buttons: `Replay tutorial tips in next room` (toggle, default on), `Back`. |
| Elements | `AST-UI-006`, `AST-UI-004`, `AST-UI-014`, `AST-UI-007` cards, `AST-ICO-003/004/005/001/002/028/029`, `AST-UI-001/002`. |
| States | Keyboard tab, gamepad glyphs auto-switch on last input device, tips replay on/off. |
| Actions | Tab switch; Back -> caller; toggle replay tips -> save. |
| Animations in/out | Tab `ANM-UI-016`, popup `ANM-UI-008/009`; static rule cards, no motion needed. |
| Sounds | `SFX-UI-007` tab, `SFX-UI-001/002`. |
| Back behaviour | Esc -> caller. |
| Edge cases | Last device changes while open updates glyphs live; 150% text scrolls; remapped keys display current bindings. |
| Accessibility | Text descriptions equal icons; focus order; screen reader reads rule lines; reduced motion static; no timed tutorial. |
| Analytics | `ANL-029`? No; `ANL-021` settings_changed for tips toggle. |

### `SCR-CONSENT-01` — Privacy & Analytics Consent
| Field | Content |
|---|---|
| Screen ID | `SCR-CONSENT-01` |
| Purpose | Obtain explicit opt-in analytics consent, explain data plainly, allow decline/withdraw as easily as accept. |
| Requirement IDs | `REQ-032`, `REQ-030`, `REQ-018` |
| Preconditions | Reached from Settings > Privacy, or Main Menu footer `"Privacy & analytics choices"`; never blocks play. |
| Layout | 1920×1080 dimmed; centre 960×720 `AST-UI-006`; title `"Help make Magnet Jam fairer?"`; 3 short plain-language bullets: `"What: anonymous room completion, rewinds, hints and settings changes."`, `"Why: balance difficulty and find confusing rooms."`, `"What never: no name, email, location, contacts, chat or advertising ID."`; retention `"Raw events kept 90 days, then deleted."`; two equal buttons: `Turn on analytics` (primary? equal width and prominence) and `Keep analytics off` (secondary but same size/contrast; default focus on `Keep analytics off` for privacy-by-default); link `"Read full privacy notice"` opens in-game text panel (no external browser in v1); `Back`; status line `"Current: Off"`. No accept-all dark pattern, no pre-ticked toggle, no nagging. |
| Elements | `AST-UI-006`, `AST-UI-001/002`, `AST-UI-008` consent toggle, `AST-ICO-018`, `AST-UI-015` confirmation toast. |
| States | Off/default, On, just-changed (`"Saved. You can change this anytime."`), offline/no processor (toggle stays off; message `"Analytics unavailable right now. Game fully playable."`). |
| Actions | Turn on -> consent saved `analytics=true`, `ANL-024` (consent_changed is allowed locally; is it an analytics event before consent? It is a consent event, exempt from opt-in gating as local/necessary; document in analytics file) -> back; Keep off -> `analytics=false`, no events, back; full notice opens in-game scroll panel; Back -> caller. |
| Animations in/out | `ANM-UI-008/009`, toggle `ANM-UI-015`. |
| Sounds | `SFX-UI-005/006`, `SFX-UI-003/004`, `SFX-UI-015` consent yes, `SFX-UI-016` consent no. |
| Back behaviour | Esc -> caller without changing current choice. |
| Edge cases | Rapid double click debounced; app killed during change -> atomic save keeps old or new; withdraw on = stops queue immediately and deletes unsent queue; offline same; child user no extra prompt. |
| Accessibility | Plain language at reading age ~10; 150% text scrolls; equal button size/prominence; focus starts `Keep analytics off`; screen reader reads notice and status; no colour-only state; captions not needed. |
| Analytics | `ANL-023` `consent_shown` local-necessary (source), `ANL-024` `consent_changed` (analytics_on: boolean, source) — consent events are local-only until consent is on; when off they are stored locally for legal audit and never sent. |

### `SCR-CREDITS-01` — Credits & Licences
| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Credit team, fonts, tools and licences; meet OFL attribution; allow review of open-source notices. |
| Requirement IDs | `REQ-033`, `REQ-031`, `REQ-021` |
| Preconditions | From Settings. |
| Layout | 1920×1080 dimmed; centre 1100×780 `AST-UI-006`; scrollable list: `Magnet Jam — The Invisible Kingdom`, design/engineering/art/audio/QA credits (placeholders for names until production), fonts `Baloo 2` and `Atkinson Hyperlegible` with `SIL OFL 1.1` notice, engine `Unity` and package notices (generated third-party notices file `ThirdPartyNotices.txt` shown via in-game scroll), tool credits, `"Made with care for curious hands."`; buttons: `Back`. No external links required; no personal contact data. |
| Elements | `AST-UI-006`, `AST-UI-011` scroll, `AST-UI-002` Back, `AST-ICO-018`. |
| States | Default, scrolled, third-party notices expanded. |
| Actions | Scroll (mouse wheel/stick/D-pad), Back -> Settings. |
| Animations in/out | `ANM-UI-008/009`, `ANM-UI-035` scroll. |
| Sounds | `SFX-UI-005/006/001/002`. |
| Back behaviour | Esc -> Settings. |
| Edge cases | Long legal text wraps; gamepad scroll works; missing fonts names show `[font]` dev fail; no external URLs loaded. |
| Accessibility | Scrollable by keyboard/gamepad; text 150%; screen reader reads headings; high contrast. |
| Analytics | `ANL-037` `credits_open` (source) — optional, consent-gated. |

### `SCR-ERROR-01` — Save / Display Error Popup
| Field | Content |
|---|---|
| Screen ID | `SCR-ERROR-01` |
| Purpose | Recover from save corruption, disk/storage failure or display/init error with plain language and safe actions. |
| Requirement IDs | `REQ-027`, `REQ-021` |
| Preconditions | Atomic save failed twice, both save+backup corrupt, config write failure, or display init failure. |
| Layout | Modal 760×420 `AST-UI-006-compact` over dimmed current screen/boot: icon `AST-ICO-025/026`, title `"We couldn't save just now"` or `"Display setting needs a reset"`; plain message (no error codes); details collapsible `"What happened?"` with sanitized local log path (no PII); buttons: `Retry` (primary), `Load backup save` (if save corrupt; secondary), `Reset display settings` (display error only), `Continue without saving this session` (only for save failure; explains risk), `Quit` (secondary); never blame player, no purchase. |
| Elements | `AST-UI-006`, `AST-UI-001/002`, `AST-ICO-025/026/018`, `AST-UI-011` details. |
| States | Save retry, backup loaded success (toast), backup failed (`Start fresh`/`Quit`), display reset success, dismissed. |
| Actions | Retry -> attempt save again; Load backup -> restore `.bak` and retry; Continue without saving -> play with warning banner persistent, no save; Quit -> exit; Reset display -> defaults 1920×1080 windowed then Back to boot. |
| Animations in/out | `ANM-UI-008/009`; no flashing. |
| Sounds | `SFX-UI-009` error (soft, 200 ms); `SFX-UI-001` buttons. |
| Back behaviour | Esc closes only if recoverable (save retry available); otherwise focus stays on safe action. |
| Edge cases | Storage full -> Retry after user frees space or Continue without saving; disk read-only -> backup/fresh; display failure during boot safe mode 1280×720 windowed; repeated save failures don't corrupt `.bak`; no PII in logs. |
| Accessibility | Plain language, 150% text, focus on Retry, screen reader announces error and options, high contrast, no colour-only error. |
| Analytics | `ANL-030` `save_error` (error_type, action_taken), `ANL-031` `error_logged` (sanitized code, build, device_class) — consent-gated. |

## 3. System UI rules

| Popup / system | Rule |
|---|---|
| Rate prompt | `N/A — no rating/store prompt in v1.0; no external store link.` If later added: never after fail/tutorial, once per 90 days, dismissible equally. |
| Consent / privacy | Off by default; two equal buttons; `Keep analytics off` initial focus; reopen from Settings; withdrawal stops events and clears unsent queue; rejecting never blocks play. |
| Parent gate | `N/A — no purchases, external links, social features, chat or UGC; no parent gate required.` If any future external link is added, parent gate required for under-13-targeted content. |
| Ad offers | `N/A — no ads.` |
| Offline / error | Friendly plain-language popup; Retry + safe fallback; never raw error codes or blame; local save works offline always. |
| Rapid taps / double click | Navigation/confirm buttons debounce ≥300 ms; result Next 400 ms; purchase/ad N/A; confirm dialogs idempotent. |
| Toast / tooltip | Never blocks input; announced to screen reader; auto-dismiss 2.4 s (reduced motion 3.0 s static); max 1 toast visible; queue cap 3, newest drops oldest non-critical. |
| Focus loss | Auto-pause, freeze simulation, duck/mute audio; resume via Resume; never lose input buffer or progress. |
| Save boundary | Autosave at Echo pickup, level result, chapter unlock, choice/ending, settings/consent change; not mid-room; Pause screen states this clearly. |

## 4. Visual identity and 2.5D look

**Five reference adjectives:** tactile, luminous, cozy-industrial, handcrafted, hopeful. **Mood:** a toy maker's workshop at magic hour, lit by warm brass lanterns and cool magnetic filaments; every surface looks touchable, with soft bevels and rounded edges rather than hard sci-fi panels.

**Six reference images in words (no external IP):**
1. A moonlit foundry atrium with chunky brass gears, round rivets and thick rounded beams, red/blue filaments running like friendly veins.
2. A floating dusk market of small lantern-lit islands connected by short glowing bridges, awnings in warm coral and teal, soft cloud sea below.
3. A quiet snowy archive among drifting shelves and pale-blue glass lenses, orange lantern light pooling on brass rails.
4. A deep engine chamber of concentric gold rings around a tiny round red-and-blue hero silhouette, with a soft warm core glow.
5. A storybook close-up of Mags: half crimson, half azure enamel body with a curved brass seam, two bright eye-lights, gentle rim light, soft contact shadow.
6. A vast sky with floating mountain shards threaded by thin braided red/blue/gold lines, a sense of held breath and connection.

**Shape language:** rounded rectangles and circles (UI radius 20 px cards / 28 px buttons / 36 px popups at 1080p), circular rivets, rounded gear teeth, capsule handles, no sharp spikes. **Line/ink:** 5 px dark ink outline `#050916` at 1080p reference on gameplay sprites and UI frames, 2 px inner contour in a darker surface tone, rounded joins. **Lighting:** one fixed faux light from **top-left at 45°** (vector `(-0.707, +0.707)`); lit edge highlight on top-left, shaded bottom-right, soft ground contact shadow. **Materials:** enamelled metal, brushed brass, frosted glass, soft rubber, woven cable. **Silhouette readability:** each character and object must read as a single dark shape at 96 px tall; polarity always includes `+` diamond or `−` hexagonal bar.

**2.5D look system (owned by `art-assets.md` §3, applied here):** fixed light direction, bevel/extrusion, 4-layer sprites, soft shadows, gradients/gloss, ink outline, slight perspective cues, texture, 3 parallax layers + foreground, pressed/raised feel, UI depth stack E0–E3, consistency guard, accessibility guard. UI uses the depth tokens from `art-assets.md` §3 (not redefined here): E0 world HUD (0 px shadow, 4 px bevel), E1 panel (8 px shadow/16 blur, 8 px bevel), E2 popup (16 px/24 blur, 12 px bevel), E3 toast/modal (24 px/32 blur, 14 px bevel). No flat unshaded final rectangles.

**World visual progression:** CH-01 Cinderworks warms from slate/teal to brass as rooms clear, then sky cracks at `LVL-01-06`; CH-02 Driftmarket islands align and lantern strings connect as bridges/cores restore; CH-03 Far Reaches constellations and shelves align as memories return; CH-04 Undercore lanterns relight around the First Engine and the ending transforms the Lattice into converging threads (pull), spaced threads (repel) or a braided many-pole lattice (balanced). See `narrative.md` §7.

**Content to avoid:** photorealism, horror/gore, sharp aggressive spikes, gambling/slot imagery, coins/cash, ads, UI text baked into images, existing IP or lookalike characters, lens-flare/over-the-top bloom that hurts readability, full-screen white flashes, cluttered HUD, dark-pattern red badges/countdowns.

## 5. Colour tokens

| Token | Hex | Use | Contrast on token pairs (measured by `tools/validate_package.py` / contrast script) |
|---|---|---|---|
| `ui.bg.deep` | `#0B1020` | App background, overlays | Primary text `#F4F7FF` 17.67:1; secondary `#B8C7E6` 11.13:1; muted `#8292B5` 6.07:1 |
| `ui.bg.sky` | `#14213D` | Panels over sky, boot | Primary 14.90:1; secondary 9.39:1; muted 5.12:1 |
| `ui.surface.low` | `#1D2B4F` | E0 HUD panels, cards | Primary 12.97:1; secondary 8.18:1; muted 4.45:1 -> **do not use muted on surface.low** (use secondary) |
| `ui.surface.mid` | `#263A66` | E1 panels, inputs | Primary 10.43:1; secondary 6.57:1 |
| `ui.surface.high` | `#324B80` | E2/E3 hover/raised edges | Primary 7.99:1; dark ink `#07101F` on accent not used here |
| `ui.accent.brass` | `#E7B24A` | Brand accent, Echoes, primary button base | Ink `#07101F` 9.85:1 |
| `ui.accent.crimson` | `#FF5A4E` | Crimson `+` polarity (with diamond glyph) | Ink `#07101F` 6.19:1 |
| `ui.accent.azure` | `#35C8FF` | Azure `−` polarity (with bar glyph) | Ink `#07101F` 9.84:1 |
| `ui.success` | `#65E0A3` | Success, checks, Echo found | Ink `#07101F` 11.56:1 |
| `ui.warning` | `#FFC857` | Warning, locked-par notice | Ink `#07101F` 12.38:1 |
| `ui.error` | `#FF7A8A` | Error text/icons | Ink `#07101F` 7.62:1 |
| `ui.text.primary` | `#F4F7FF` | Primary text | See backgrounds above |
| `ui.text.secondary` | `#B8C7E6` | Secondary text | See backgrounds above |
| `ui.text.muted` | `#8292B5` | Hints, metadata | Only on `bg.deep` (6.07:1) or `bg.sky` (5.12:1) |
| `ui.text.ink` | `#07101F` | Text on light accents | ≥6.19:1 on all accent fills |
| `ui.focus` | `#FFE27A` | Focus ring (4 px + 2 px ink) | On bg.deep 14.80:1; ink on focus 14.88:1 |
| `ui.selected` | `#FFD166` | Selected card border/fill | Ink 13.20:1 |
| `ui.pressed` | `#C98A2B` | Brass pressed fill | Pair with ink text; verify ≥4.5:1 before build |
| `ui.disabled` | `#495678` | Disabled fill; disabled text uses `#B8C7E6` at 60% + lock icon | Non-colour: lock icon + `"Locked"`/reason text; do not rely on contrast alone |
| `ui.overlay` | `#050916` | Modal scrim at 45–72% | N/A scrim |
| `ui.reward.gold` | `#FFD166` | Reward-hit step 5/6 only (see `reward-map.md`) | Never used as resting UI background |

**Colourblind-safe variant:** polarity always paired with shape (`+` diamond for Crimson, `−` bar/hex for Azure); Echo with tri-ring; goal with horseshoe/latch; lock with padlock; check with tick; warning with triangle. A colourblind palette option keeps the same shapes and slightly shifts hues/luminance (`ui.cb.azure #6FD3FF`, `ui.cb.crimson #FF7A5C`, `ui.cb.brass #F1C15A`); verify with protanopia/deuteranopia/tritanopia simulation. Reward-hit colours owned by `reward-map.md` §1 are reused, not redefined.

## 6. Typography

| Role | Family | Licence | Fallback | Weight |
|---|---|---|---|---|
| Display | **Baloo 2** (`AST-FONT-001`) | SIL OFL 1.1 | Segoe UI Bold | 700–800 |
| Body / UI | **Atkinson Hyperlegible** (`AST-FONT-002`) | SIL OFL 1.1 | Segoe UI / Arial | 400–700 |

| Style | Size (px @1080p) | Line height | Weight | Use |
|---|---|---|---|---|
| Title / Display | 64 | 76 | 800 Baloo 2 | Splash/ending title |
| H1 Heading | 40 | 48 | 700 Baloo 2 | Screen titles, room title |
| H2 Subheading | 28 | 36 | 700 Baloo 2 | Card titles, speaker name |
| Body large | 28 | 38 | 700 Atkinson | Story lines, key prompts |
| Body | 24 | 34 | 400 Atkinson | Default body, labels, hints |
| Caption | 20 | 28 | 400 Atkinson | Metadata, version, helper text (not for critical instructions below 22 px at 1080p; critical prompts use Body 24+) |
| Button | 26 | 32 | 700 Atkinson | Button labels |
| Number / counter | 32 | 36 | 700 Baloo 2 | Echo counts, pips, action numbers (tabular figures) |

Rules: body minimum 24 px at 1080p (Captions 20 px only for non-critical metadata); user text scale 100%, 125%, 150%; allow **40% text expansion** for future localization; no text baked into images; all strings in localization keys; buttons and labels use TextMeshPro auto-size only within clamp 22–36 px; number formatting uses locale separators (`1,024` en); no currency; plural keys for `echo/echoes`, `room/rooms`; no RTL at launch (documented mirroring plan in `accessibility-localization.md`).

## 7. Layout and resolution

- **Reference:** 1920×1080 landscape; CanvasScaler `Scale With Screen Size`, Match 0.5; world camera orthographic-style 16:9 safe frame with extra horizontal bleed for 21:9 (background layers extended; HUD anchored to safe area).
- **Safe area:** Canvas safe-area root with 5% side margins (96 px at 1920), 54 px top/bottom; HUD panels keep 96 px from edges; notch/system bars not applicable on PC but safe-area root kept for future.
- **Aspect ratios:** 16:9 (1920×1080, 2560×1440, 3840×2160), 16:10 (1920×1200, 2560×1600), 21:9 (2560×1080, 3440×1440), plus minimum window **1280×720** and clamped extreme 1024×768 (4:3 letterboxed with pillarboxes). UI layout matrix: **5 cases minimum**: 1280×720 (16:9 min), 1920×1080 (reference), 1920×1200 (16:10), 2560×1080 (21:9), 2560×1440 (16:9 high); plus 150% text at 1280×720 and 1920×1080.
- **Spacing scale (px @1080p):** 4, 8, 12, 16, 24, 32, 48, 64, 96. Base grid 8 px; panels use 24/32 px padding; button stacks 16 px gap; card grids 24 px gap.
- **Targets & focus:** interactive targets ≥48×48 px at 1080p (prefer 64×64 icon, 80 px button height); mouse hover + keyboard/gamepad focus; no one-hand phone reachability (`N/A — PC`); focus order follows reading order; default focus never on destructive action.
- **Overflow:** body text wraps within max width 760 px; panels with >6 rows scroll (`AST-UI-011`); buttons clamp text or wrap to 2 lines and grow vertically; 150% text tested at smallest resolution.
- **HUD safe zones:** gameplay HUD top-left, top-right, bottom-left prompts and bottom-right optional pause remain outside the central 80% playfield; no HUD element over the player's central 60% action zone. Story overlay covers bottom 300 px only when simulation is frozen.

## 8. Components

Depth tokens (UI-E0..E3) are owned by `art-assets.md` §3; every component below references them. All interactive components have `idle`, `hover/focus`, `pressed`, `disabled` where applicable, with animation IDs and SFX IDs from `animation-audio.md`. Press travel = bevel height at reference scale.

| Component | Size (px @1080p) | Radius | Padding | Depth token | Icon / label | States | Animations (`ANM`) | Sounds (`SFX`) |
|---|---|---|---|---|---|---|---|---|
| Primary button (`AST-UI-001-*`) | 448×80 (min 320×64) | 28 | 24 L/R | E1, bevel 10 px | Icon 36 px + Button 26 px Baloo/Atkinson 700, ink text on brass `#E7B24A` | default, hover, focused, pressed, disabled | `ANM-UI-010` idle, `011` focus/hover, `012` press (70 ms, +10 px down, shadow −6 px), `013` release (180 ms spring), `014` disabled | `SFX-UI-001` tap; `SFX-UI-008` locked |
| Secondary button (`AST-UI-002-*`) | 448×72 (min 320×60) | 24 | 20 L/R | E1, bevel 8 px | Icon 32 px + Button 24 px, primary text on surface.mid | default, hover, focused, pressed, disabled | same as primary (travel 8 px) | `SFX-UI-001`; `SFX-UI-002` for back |
| Icon button (`AST-UI-003-*`) | 64×64 (min 48×48) | 18 | 12 | E1, bevel 6 px | Icon 32 px; tooltip label | default, hover, focused, pressed, disabled, active (Echo Sense on) | `ANM-UI-010..014` (travel 6 px) | `SFX-UI-001/003/004` |
| Tab (`AST-UI-004-*`) | 220×60 | 18 | 16 | E0 inset 4 px | 24 px label + icon 28 px | default, selected, hover/focus, disabled | `ANM-UI-016` tab switch (140 ms) | `SFX-UI-007` |
| Toggle (`AST-UI-008-*`) | 88×48 | 24 | — | E0, knob bevel 4 px | On/Off label + check shape | on, off, focused, disabled | `ANM-UI-015` knob slide 140 ms | `SFX-UI-003` on, `SFX-UI-004` off |
| Slider (`AST-UI-009-*`) | 420×48 | 16 | 12 | E0 track inset | Track 12 px, knob 40 px | default, focused, disabled, dragging | `ANM-UI-018` fill update 80 ms | `SFX-UI-001` step tick |
| Panel frame (`AST-UI-005-*`) | 9-slice 96 px corners | 32 | 32 | E0–E3 per variant | — | elev0/elev1/elev2/elev3 | `ANM-UI-008/009` when used as popup | `SFX-UI-005/006` |
| Popup frame (`AST-UI-006-*`) | 9-slice 96 px corners; compact 960×680 | 36 | 32–40 | E2 (E3 for modal error) | Title H1 + body | default, compact, critical | `ANM-UI-008` in 160 ms, `ANM-UI-009` out 140 ms | `SFX-UI-005/006` |
| Card frame (`AST-UI-007-*`) | 360×420 (choice 520×620) | 28 | 24 | E1, bevel 6 px | Icon/sigil + H2 + Body | default, hover/focus, selected, locked, completed | `ANM-UI-011/012/013`; `ANM-UI-029` sigil focus | `SFX-UI-001/007/008` |
| Toast (`AST-UI-015-*`) | 520×72 | 22 | 20 | E3, bevel 8 px | Icon 32 px + Body 24 px | info, success, warning, error | `ANM-UI-019` in 180 ms, `ANM-UI-020` out 160 ms | `SFX-UI-001` info, `SFX-UI-009` error |
| Progress bar (`AST-UI-011-*`) | 480×12 | 6 | — | E0 inset | Fill with `+`/ring pattern on high contrast | track, fill, indeterminate (boot only) | `ANM-UI-018` fill 160 ms | none |
| Resonance pips (`AST-UI-010-*`) | 96×96 each | 50% | — | E1, bevel 8 px | Pip glyph + `+` ring / Echo tri-ring / star | empty, pip1, pip2, pip3 | `ANM-UI-017` fill 220 ms | `SFX-UI-010/011/012` |
| Badge (`AST-UI-020-*`) | 96×36 | 18 | 12 | E0 | `NEW`, `x/24`, check | new, complete, echo | `ANM-UI-010` subtle pulse (static in reduced motion) | none |
| Tooltip | max 320×auto | 16 | 12 | E3 | Body 22 px | hidden, shown | `ANM-UI-019/020` (fade only) | none |
| List item | 520×72 | 18 | 16 | E0 inset | Icon 28 px + Body 24 + chevron | default, hover/focus, selected, disabled | `ANM-UI-011/012/013` | `SFX-UI-001` |
| Map node (`AST-UI-012-*`) | 112×112 (current 136×136) | 50% | — | E1, bevel 8 px | Number + lock/check/Echo ring | locked, available, current, complete, echo_found | `ANM-UI-005` unlock; `ANM-UI-010` idle current | `SFX-UI-007/008/013` |
| Choice card / sigil (`AST-UI-013-*`) | 520×620 / sigil 128×128 | 28 | 24 | E1, bevel 10 px | `AST-UI-013` sigil + title + consequence | unselected, hover/focus, selected, locked | `ANM-UI-029` focus; `ANM-RWD-013` commit | `SFX-UI-007/020/008` |
| Story card (`AST-UI-006-compact`) | 1100×300 | 32 | 32 | E2, bevel 12 px | Speaker portrait 300 px + text | line1, line2, replay | `ANM-UI-022/021/023` | `SFX-UI-019`; speaker hums |
| Confirmation dialog | 760×420 | 36 | 32 | E2 (E3 critical) | Warning icon + title + explanation + two buttons | default, destructive-confirm | `ANM-UI-008/009` | `SFX-UI-005/006/001/002` |
| Reticle / cursor (`AST-UI-018-*`) | 72×72 | 50% | — | E1 (no shadow) | Ring + `+`/`−` glyph | cursor, grip_valid, grip_invalid | `ANM-UI-024` target lock 80 ms | `SFX-UI-001` tick; `SFX-UI-008` invalid |
| Focus ring (`AST-UI-017-*`) | 4 px border + 2 px ink, 8 px offset | matches component | — | E3 | `#FFE27A` + `#050916` | button, slider, map_node | `ANM-UI-011` 120 ms once, no infinite pulse (reduced motion static) | none |
| Tutorial prompt (`AST-UI-014-*`) | 520×80 | 24 | 20 | E2, bevel 8 px | Device glyph + 1 line ≤40 chars | move, jump, switch, grip, ride, chain, sense, hint | `ANM-UI-033` in, `ANM-UI-031` hand tap, `ANM-UI-032` arrow bounce (static in reduced motion) | `SFX-UI-017` open |
| Loading spinner | 64×64 | 50% | — | E0 | 3-dot orbit | active | `ANM-UI-004`-style orbit (static 3 dots in reduced motion) | none |
| Scroll bar/view (built from `AST-UI-011` track/fill; not a separate asset) | 12×track | 6 | — | E0 | Thumb + track | idle, dragging, hover | `ANM-UI-035` scroll bounce (capped) | `SFX-UI-001` tick |
| Consent toggle | 88×48 | 24 | — | E0 | On/Off + label | off (default), on, focused, unavailable | `ANM-UI-015` | `SFX-UI-015/016` |
| Language selector | `N/A — English-only launch; no selector.` | — | — | — | — | — | — | — |
| Currency chip / reward chest / daily gift | `N/A — no currency, chests or daily gift.` | — | — | — | — | — | — | — |

## 9. Icon and asset inventory (UI summary)

Complete asset contract rows live in `data/asset-register.csv`; full standalone prompts live in `asset-engine.md`. UI-related base assets:

| Asset ID | Name | Type | Size (px) | States / frames | Format | Atlas | Source / licence |
|---|---|---|---|---|---|---|---|
| `AST-BRAND-001` | App icon | Icon | 1024×1024 | single | PNG alpha | none | NEW — project-owned |
| `AST-BRAND-002` | Logo lockup | UI/logo | 1280×480 | single | PNG alpha | none | NEW — project-owned |
| `AST-BRAND-003` | Splash art | Illustration | 1920×1080 | single | PNG | none | NEW — project-owned |
| `AST-BRAND-004` | Title key art | Illustration | 2560×1440 | single | PNG | none | NEW — project-owned |
| `AST-UI-001` | Primary button | 9-slice UI | 512×256 per state | default, pressed, disabled, focused, hover (5) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-002` | Secondary button | 9-slice UI | 512×256 per state | same 5 | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-003` | Icon button | 9-slice UI | 256×256 per state | default, pressed, disabled, focused (4) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-004` | Tab | 9-slice UI | 512×160 per state | default, selected, disabled, focused (4) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-005` | Panel frame | 9-slice UI | 512×512 per elevation | elev0, elev1, elev2, elev3 (4) | PNG alpha | `atlas_ui_panels` | NEW |
| `AST-UI-006` | Popup frame | 9-slice UI | 1024×1024 | default, compact, critical (3) | PNG alpha | `atlas_ui_panels` | NEW |
| `AST-UI-007` | Card frame | 9-slice UI | 512×512 per state | default, locked, completed, selected (4) | PNG alpha | `atlas_ui_panels` | NEW |
| `AST-UI-008` | Toggle | UI sprite | 512×256 per state | on, off, focused, disabled (4) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-009` | Slider | UI sprite | 1024×128 / 128×128 | track, knob_default, knob_focused (3) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-010` | Resonance pip | UI sprite | 256×256 per state | empty, pip1, pip2, pip3 (4) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-011` | Progress bar | UI sprite | 1024×64 / 64×64 | track, fill (2) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-012` | Map node | UI sprite | 256×256 per state | locked, available, current, complete, echo_found (5) | PNG alpha | `atlas_ui_map` | NEW |
| `AST-UI-013` | Choice sigil | UI sprite | 256×256 per state | pull, repel, balance, locked (4) | PNG alpha | `atlas_ui_map` | NEW |
| `AST-UI-014` | Tutorial prompt glyph | UI sprite | 256×256 per state | move, jump, switch, grip, ride, chain, sense, hint (8) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-015` | Toast | 9-slice UI | 512×128 per state | info, success, warning, error (4) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-016` | Journal card | 9-slice UI | 512×512 per state | echo, character, location, ending (4) | PNG alpha | `atlas_ui_panels` | NEW |
| `AST-UI-017` | Focus ring | 9-slice UI | 256×256 per state | button, slider, map_node (3) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-018` | Reticle / cursor | UI sprite | 128×128 per state | cursor, grip_valid, grip_invalid (3) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-019` | Divider ornament | UI sprite | 512×32 | single | PNG alpha | `atlas_ui_common` | NEW |
| `AST-UI-020` | Badge | 9-slice UI | 256×96 per state | new, complete, echo (3) | PNG alpha | `atlas_ui_common` | NEW |
| `AST-ICO-001..035` | Icon set | UI icons | 128×128 each | 1 state per icon (35 rows) | PNG alpha | `atlas_ui_icons` | NEW |
| `AST-FONT-001` | Baloo 2 | Font | TTF/OTF + TMP SDF | weights 700/800 | TTF | — | SIL OFL 1.1 — sourced |
| `AST-FONT-002` | Atkinson Hyperlegible | Font | TTF/OTF + TMP SDF | weights 400/700 | TTF | — | SIL OFL 1.1 — sourced |

**Naming convention:** `ui_<area>_<name>_<state>`, `gp_<world>_<kind>_<name>_<state>`, `char_<id>_<anim>_<index>`, `vfx_<name>_<variant>`, `sfx_<area>_<name>_v<n>`, `mus_<name>_<stem>`, `spr_<char>_<anim>_<frame>`. **Atlas plan:** `atlas_ui_common` ≤2048×2048, `atlas_ui_panels` ≤2048×2048, `atlas_ui_icons` ≤1024×1024, `atlas_ui_map` ≤2048×2048, gameplay per chapter ≤2048×2048; padding 4 px, no mipmaps for UI, mipmaps allowed for world sprites; BC7/BC3 desktop compression; UI textures uncompressed or BC7 for crisp text-independent sprites (text rendered by TMP, never in atlases).

**Import standards:** sprites 2× density (render 1920×1080 reference, background panels 2048 px wide), PPU 100, pivot per asset (buttons centre, 9-slice centre, characters feet-centre, objects centre of mass), filter bilinear, sRGB, alpha premultiplied off, 9-slice borders listed per asset, color profile sRGB. **Placeholder policy:** prototype uses `TEMP-ASSET-UI-*`, `TEMP-ASSET-MAG-*`, `TEMP-ASSET-OBJ-*` coloured shapes with `+`/`−` glyphs; each has a replacement mapping in `asset-engine.md`; zero `TEMP-ASSET` may remain at beta/release.

## 10. Unity scene and prefab plan

**Scenes and load strategy:** `Boot` (persistent, loads save/settings + Addressables shared catalog) -> additive `MainMenu` (Menu, Settings, Journal, Consent, Help, Credits, Error popups as prefabs) -> additive `Map` (Lattice Map + Preview) -> additive `Gameplay` (one scene per chapter? Use `Gameplay_Chapter` scene with room root built at runtime from level data + Addressables art group; unload chapter group when leaving chapter). `Result`, `Pause`, `Hint`, `Story`, `Choice`, `Ending` are overlay prefabs/prefab roots on a dedicated `UIOverlay` canvas/scene. Boot stays loaded; transitions controlled by `UIRouter` / `GameFlow`.

**Prefab list (key):** `PF_UI_PrimaryButton`, `PF_UI_SecondaryButton`, `PF_UI_IconButton`, `PF_UI_Tab`, `PF_UI_Toggle`, `PF_UI_Slider`, `PF_UI_Panel`, `PF_UI_Popup`, `PF_UI_Card`, `PF_UI_Toast`, `PF_UI_Pip`, `PF_UI_TutorialPrompt`, `PF_UI_MapNode`, `PF_UI_StoryCard`, `PF_UI_ChoiceCard`, `PF_UI_FocusRing`, `PF_Game_Mags`, `PF_Game_LooseBody`, `PF_Game_Anchor`, `PF_Game_Chain`, `PF_Game_Lantern`, `PF_Game_Gate`, `PF_Game_PolarityGate`, `PF_Game_Echo`, `PF_Game_FrayedArc`, `PF_Soul_Lark`, `PF_Soul_Pair`, `PF_Soul_Sleeper`, `PF_Game_Tether`, `PF_Game_Reticle`, `PF_FX_Dock`, `PF_FX_Chain`, `PF_FX_Bloom`.

**Canvas structure:** `Canvas_UI` Screen Space – Camera (or Overlay) with `CanvasScaler` (Scale With Screen Size 1920×1080, Match 0.5, Reference Pixels Per Unit 100), `SafeAreaRoot`, child layers `Layer_HUD` (sorting order 10), `Layer_Screen` (20), `Layer_Popup` (30), `Layer_Modal` (40), `Layer_Toast` (50), `Layer_Fade` (60). World `Canvas_WorldHUD` (world-space prompts/focus) sorts with sprite sorting layers.

**Layer and animation hierarchy (sorting order, parallax factor, anim controller, pooling):**

| Layer | Sorting order | Parallax factor (ASM) | Animation | Pooling |
|---|---|---|---|---|
| World far | 0 | 0.15 | `ANM-WLD-*far*` loop | per room, 1 instance |
| World mid | 10 | 0.40 | `ANM-WLD-*mid*` loop | 1 |
| World near (gameplay backdrop) | 20 | 0.80 | `ANM-WLD-*near*` loop | 1 |
| Gameplay entities | 30 (sorted by y then ID) | 1.00 | object/character controllers | pooled per type (bodies 24, souls 8, FX 32) |
| Foreground | 40 | 1.20 | `ANM-WLD-*fg*` loop | 1 |
| VFX | 45 | 1.00 | `ANM-RWD-*`, `ANM-OBJ-*` | pool 96 particles/24 bursts |
| World-space HUD | 50 | 1.00 | `ANM-UI-024/033` | 12 |
| Screen HUD canvas | `Layer_HUD` 10 | 0 | UI controllers | persistent |
| Popup/Modal/Toast | 30/40/50 | 0 | UI controllers | 3 popups, 3 toasts |
| Fade | 60 | 0 | `ANM-UI-001/002` | 1 |

**Button/panel components:** every button prefab has `Button` (navigation explicit), `UIButtonAnimator` (idle shimmer via `Image` material property / separate overlay sprite; focus ring child with `ANM-UI-011`; press travel exact bevel 10/8/6 px in 60–80 ms; release spring 140–200 ms; disabled variant swaps sprite and removes interaction; locked wiggle 220 ms for locked map nodes), `AudioSource` via AudioDirector (no per-button AudioSource), `TmpText` label with font asset + fallback, `CanvasGroup` for fade; panel prefab uses 9-slice `Image` + `Shadow`/`Outline` equivalent baked in sprite plus optional `Shadow` component per art spec. Focus ring object is a child 9-slice with 4 px `#FFE27A` + 2 px `#050916` at 8 px offset.

**Folder structure:** `Assets/Art/{Branding,UI,World/CH01..CH04,Characters,Objects,VFX,Endings}`, `Assets/Audio/{Music,SFX,Stingers}`, `Assets/Data/{Levels,Strings,Config}`, `Assets/Prefabs/{UI,Gameplay,Souls,FX,Overlays}`, `Assets/Scenes/{Boot,MainMenu,Map,Gameplay_Chapter}`, `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor}`, `Assets/Tests/{EditMode,PlayMode}`, `Assets/Addressables/{Core,CH01,CH02,CH03,CH04,UIStories}`, `Assets/ThirdParty`, `Assets/Fonts`, `Documentation/`. Addressable group unload rule: unload previous chapter art/audio group when entering a new chapter after transition; keep `Core` and `UIStories` loaded; never unload shared fonts/UI atlases.

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states and edge cases (18/18).
- [x] Every interactive element has an asset ID or defined typography token.
- [x] Every component has default/pressed/disabled/focused states where applicable and a focus state for keyboard/gamepad.
- [x] 2.5D look is applied consistently via `art-assets.md` §3 tokens, no flat unshaded final rectangles.
- [x] Every background/foreground/character/button state has real `ANM` IDs per `animation-audio.md` (resolved by validator).
- [x] Reward colour-combo steps from `reward-map.md` are wired to result/pip/Echo VFX.
- [ ] All layouts pass the resolution test matrix without overlap or clipping — **HOLD** until build captures (`TC-UI-005/006`).
- [x] Text remains readable at 150% scale by layout rules; verification pending in build.
- [x] No colour-only information; polarity shapes, locks, checks and text labels specified.
- [x] All sounds, animations and analytics events use real IDs (resolved by validator).
- [x] First-launch overlays comply with ethics: optional consent only, no ads, no IAP, no purchase prompts.

**Compliance note:** UI copy avoids guilt, urgency, scarcity and purchase pressure. No ads, IAP, shop, daily gift, streak, rate prompt or notification screen exists. Consent is off by default, equally declinable, and never blocks play. All screen IDs, ANM, SFX and ANL IDs resolve through `registers/id-registry.md`.

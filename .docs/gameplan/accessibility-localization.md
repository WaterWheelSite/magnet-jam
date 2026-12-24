# Accessibility and Localization — Magnet Jam: The Invisible Kingdom

Owning module: `accessibility-and-localization.md`. Target: **WCAG 2.2 AA** for UI/information where applicable plus Windows PC accessibility good practice. Accessibility is an ethics requirement (`references/ethics.md` rule 13, `EQ-19`) and a P0/P1 release gate. UI tokens live in `screens-and-ui.md`; animation/audio alternatives in `animation-audio.md`; test IDs in `test-notes.md`.

## 1. Accessibility requirements

| ID | Area | Requirement | Measurement / acceptance criterion | Test IDs |
|---|---|---|---|---|
| `A11Y-01` | Colour and contrast | Normal text ≥ **4.5:1**; large text (≥24 px bold or ≥32 px) and essential UI/icons/gameplay boundaries ≥ **3:1**; colour is never the only signal. | Token contrast script passes every text/background and essential component pair; manual low-light/bright-light check. Ratios in `screens-and-ui.md` §5 (primary 17.67:1, secondary 11.13:1, ink on accents ≥6.19:1; muted only on deep/sky 6.07/5.12:1). | `TC-A11Y-001` |
| `A11Y-02` | Colourblind modes | Standard + colourblind-safe palette; every colour-coded gameplay element has shape/icon/pattern backup. | Protanopia, deuteranopia and tritanopia simulation: polarity still readable via `+` diamond vs `−` bar/hex; Echo tri-ring; latch horseshoe; lock padlock; check; warning triangle; chain rings. | `TC-A11Y-001` |
| `A11Y-03` | Polarity readability | Every charged entity displays an embossed `+` diamond or `−` bar (Mags body halves, crates, anchors, chain caps, gates, UI icons). | Screenshot review of all 24 levels + UI; 0 polarity entities relying on red/blue alone; greyscale test passes. | `TC-A11Y-001`, `TC-AUD-001` |
| `A11Y-04` | Sound-off play | Whole game completable with all audio muted; every critical audio cue has a visual, text or haptic substitute. | Full playthrough of 3 rooms + final choice muted; compare SFX list (`animation-audio.md` §4) for substitutes; no information lost. | `TC-A11Y-003` |
| `A11Y-05` | Reduced motion | Independent Settings toggle removes screen shake, zoom, flash, rapid motion, particle travel/trails, parallax/ambient drift, button bounce, typewriter text; replaces with static outline/icon/colour card/text. | Compare all 122 `ANM` rows and `DM` rows with mode on; no disallowed motion; timings and information preserved (`animation-audio.md` §2.5). | `TC-A11Y-004` |
| `A11Y-06` | Text size | Settings option for **100% / 125% / 150%**; at 150%, no clipping, overlap or lost actions. | Layout matrix at 1280×720 and 1920×1080 with 150% text on every screen + story + hints; all buttons reachable; scroll appears when needed. | `TC-UI-006`, `TC-A11Y-002` |
| `A11Y-07` | Screen reader and semantics | Every interactive element has a programmatic label and role; state changes are announced; all meaningful images/art have text alternatives (portraits via speaker name, ending art via title/closing lines, Echo art via title/lore). | `AccessibleLabel` component + `AccessibilityAnnouncer` live region on every control; optional OS TTS adapter reads same strings; pass on Main Menu, Settings, Hint, Consent, Result, Choice, Ending, Story. | `TC-A11Y-007` |
| `A11Y-08` | Keyboard and PC navigation | Complete play and navigation by keyboard only (mouse optional) and by gamepad; visible focus, logical tab order, no focus trap outside modals. | Full menu, tutorial, one room, Settings/Consent, Result and Choice by keyboard only and gamepad only; focus ring visible at 4 px `#FFE27A` + 2 px ink; focus returns to opener on popup close. | `TC-A11Y-005` |
| `A11Y-09` | Touch targets / pointer targets | Minimum **48×48 px at 1080p** equivalent for all interactive targets (64×64 preferred for icon buttons; 80 px primary buttons); ≥8 px spacing. | Measure every interactive bound in layout captures; fail any target below 48×48 px or overlapping hit areas. Touch/one-hand `N/A — Windows PC only`. | `TC-A11Y-002` |
| `A11Y-10` | Haptics toggle | Independent On/Off in Settings > Audio; haptics never the only feedback; default off if controller lacks rumble. | Toggle test with all 8 `HAP` patterns; verify visual/text/SFX substitutes remain. | `TC-AUD-006` |
| `A11Y-11` | High contrast | Optional High Contrast mode adds 3 px `#FFE27A`/`#F4F7FF` outlines to interactables, hazards, tether and goals, strengthens panel borders, dims background layers 15%. | Visual check in low-light and bright-light; gameplay readability with all polarity shapes; no reward/world info lost. | `TC-A11Y-001` |
| `A11Y-12` | Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; no rapid full-screen luminance shifts; respect WCAG 2.2 guidance. | Frame-by-frame review of all `ANM-RWD-*`, combo steps, milestones, story/ending; flash counter ≤3/s; step 6 uses particles/cards, not white screen. | `TC-A11Y-004` |
| `A11Y-13` | Captions and text alternatives | Story text is displayed in full; speaker name shown; critical sound cues have text/icon (e.g., `Rewinding...`, `Lark is startled`, `No magnet target`, `Chain complete`); no meaning only by sound. | Caption/key pairing audit across all SFX/MUS; story overlay text equal to audio intent; subtitles cannot be disabled for story (they are the dialogue). | `TC-A11Y-003`, `TC-AUD-005` |
| `A11Y-14` | Accessible tutorial | Tutorial follows `mechanics.md` §6, with standard, sound-off, reduced-motion and larger-text variants; skippable/replayable. | Test first 10 rooms' prompts in each mode; skip and replay; no prompt clipped at 150%. | `TC-MECH-012`, `TC-A11Y-002` |
| `A11Y-15` | Pause and exit | Pause/leave safely without losing major progress; focus loss auto-pauses; confirm before leaving mid-room. | Every screen reachable back to Pause/Map/Menu; alt-tab test; progress preserved; no focus trap. | `TC-UI-008`, `TC-MECH-011` |
| `A11Y-16` | Gameplay assists | Remappable keys/gamepad, Grip hold/toggle, aim assist Standard/Strong/Cycle-only, rewind hold 0.5 s/0.2 s, Echo Sense toggle/hold, no rapid repeated presses required, no timer. | All assists present in Settings > Gameplay/Controls; assist use never reduces pips/Echoes or triggers purchase prompt. | `TC-A11Y-005`, `TC-UI-006` |
| `A11Y-17` | Motion comfort | Camera look-ahead smoothed, no forced camera rotation, optional attach zoom disabled in reduced motion, no head-bob, no motion-only puzzle solution. | Play 3 rooms with reduced motion; compare camera; no puzzle requires seeing motion only (Echo Sense + static outlines reveal). | `TC-A11Y-004` |
| `A11Y-18` | Reading and plain language | Story lines ≤72 English chars and two lines; UI copy plain, short, non-blaming; hint text reading age ~10; no abbreviations without expansion. | Editorial pass + readability review; no banned shame phrases; string max lengths per key. | `TC-NAR-001`, `TC-UI-006` |

### 1.1 Settings controls (independence and persistence)

| Setting | Options | Default | Effect | Saved immediately |
|---|---|---|---|---|
| Master / Music / SFX volume | 0–100% step 5% | Master 80, Music 65, SFX 80 | Per-group mixer levels; 0% does not remove visual/text cues | Debounced 250 ms |
| Haptics | On/Off | On if rumble device detected, else Off | Enables/disables `HAP-001..008` only | Immediate |
| Fullscreen / VSync / Quality | On/Off; Low/Medium/High | Fullscreen On, VSync On, Medium | Video/memory/VFX tier; no gameplay rule change | Immediate |
| Screen shake | On/Off | On | Camera shake only; off by default under Reduced motion | Immediate |
| Reduced motion | On/Off | Off | Applies `animation-audio.md` §2.5 list | Immediate |
| High contrast | On/Off | Off | Adds high-contrast outlines/dims background | Immediate |
| Colourblind palette | Standard / Deuteranopia / Protanopia / Tritanopia | Standard | Adjusts polarity/UI palette with same shapes/glyphs | Immediate |
| Text size | 100% / 125% / 150% | 100% | Scales all TMP text via layout groups/auto-size clamps | Immediate |
| Grip mode | Hold / Toggle | Hold | Changes Grip input semantics only | Immediate |
| Aim assist | Standard / Strong / Cycle only | Standard | Widens selection preference/auto-target or uses cycle-only; never changes force rules | Immediate |
| Rewind hold | 0.5 s / 0.2 s | 0.5 s | Manual reset hold duration; failed auto-rewind ≤1.0 s unchanged | Immediate |
| Echo Sense mode | Hold / Toggle | Hold | Highlight activation semantics | Immediate |
| Tutorial tips / Assist prompt | On/Off each | On / On | Replay tips; quiet nudge offer after 3 rewinds | Immediate |
| Subtitles / captions | Always on for story; sound-off cues always on | On | Text equals dialogue; cues non-disableable | N/A |

All settings persisted in `save_v1.json` (`technical-plan.md` §3), reset-to-defaults requires confirm, and changes never lock content or change Echo/pip rules.

### 1.2 Screen-reader and focus implementation
- Every Button/Toggle/Slider/Card/Tab/Node has `AccessibleLabel { nameKey, role, stateKey }`; text is sourced from localization keys, not baked. Dynamic labels update on state (e.g., `"LVL-01-01 First Spark, current room, Echo 0 of 1"`).
- `AccessibilityAnnouncer` shows an optional high-contrast on-screen caption bar (bottom-center, 24 px text) for state changes and sends the same text to an optional Windows TTS adapter if the player enables it in Settings > Accessibility > `"Read interface aloud"` (off by default; if OS TTS unavailable, the option is disabled with plain explanation).
- Focus is explicit: `UIRouter` stores `lastFocused` for each popup; on close, focus returns to the opener; modal popups trap focus only inside and restore after close; disabled controls are skipped except choice cards whose lock reason must be readable (they remain focusable and announce lock text).
- Web/ARIA is `N/A — Windows PC only`; UI still follows accessible-name/role/state discipline.

## 2. Localization

### 2.1 Launch languages and fonts
- **Launch language set:** **English (`en`) only** (`DEC-012`, `ASM-014`). Reasons: small-team premium PC scope; story tone is authored in English; no localization budget at v1.0. `OQ-007` confirm; workflow is keyed so adding a language later is data-only.
- **Fonts:** `AST-FONT-001` **Baloo 2** (display, OFL 1.1) and `AST-FONT-002` **Atkinson Hyperlegible** (body, OFL 1.1); fallback `Segoe UI` / `Arial`. Latin coverage required for English + pseudo-locale; any future locale must pass glyph coverage before inclusion. Fonts are never generated; licence notices appear in `SCR-CREDITS-01` and `ThirdPartyNotices.txt`.
- **No text baked into images:** all UI, HUD, captions, story, prompt, tutorial, settings and choice text comes from Unity Localization string tables and TextMeshPro. The only text-bearing visual assets are the brand logo `AST-BRAND-002` and tagline on `STORE-12/13`; these are brand assets, reviewed separately, and not gameplay/UI instructions.

### 2.2 Keyed string architecture
- Key namespaces: `ui.*` (buttons, labels, menus), `hud.*`, `tutorial.*`, `hint.lvl_cc_nn.*`, `story.stb_nnn.line1/line2`, `story.epi_nnn.*`, `char.*` (names/roles), `level.lvl_cc_nn.title`, `settings.*`, `consent.*`, `error.*`, `credits.*`, `journal.*`, `store.*` (metadata handled by store systems).
- String table source: `data/strings/en.csv` (generated in production; columns `key,en,max_chars,context,speaker_id`), imported to Unity Localization. Story keys are generated from `narrative.md` §4/§5; max_chars 72 for story lines, 40 for tutorial prompts, 60 for buttons, 32 for short labels, 90 for choice consequences (wraps 2 lines), 200 for hint text.
- **Plural forms:** keys use ICU/Unity plural forms for `echo/echoes`, `room/rooms`, `pip/pips`, `echo_found/not_found`, `ending/endings`. No string concatenation with counts; use `"Echoes {0}/{1}"` patterns.
- **Numbers/dates:** locale-aware number formatting (`1,024` in en), no currency amounts in UI (price shown only by store), timestamps not displayed in gameplay; settings labels use whole percentages.

### 2.3 Text expansion and layout
- **Expansion allowance:** **≥40%** horizontal growth for body/button/label text and up to 2 extra wrapped lines in panels/cards; 9-slice panels grow with layout groups; scroll views appear when content exceeds panel height.
- **Pseudo-localization test:** generate `en-XA` strings by expanding ASCII with accents and adding 40% padding, e.g. `"Hold Grip to pull."` → `"Ĥöļď Ĝŕîþ ţö þûļļ. ·······"`; run layout matrix at 1280×720 and 1920×1080 at 100% and 150% text; zero clipped buttons, zero overlapped labels, all actions reachable.
- **Max lengths:** enforced per key at import; editor validator flags any English string over `max_chars`; story beats also must be ≤72 chars per line (narrative validator).
- **RTL:** `N/A — no RTL language in launch set`. Future plan: Unity Localization RTL layout mirroring, mirrored arrows/back icon, mirrored HUD safe areas, TMP RTL font fallback, and a dedicated RTL layout test pass before adding Arabic/Hebrew. No RTL claim is made for v1.0.

### 2.4 Workflow
1. Author English source strings in the keyed CSV alongside content data; validator checks keys exist for every referenced ID (`ui.*`, `story.*`, `hint.*`, `level.*`).
2. Extract missing/unused key report; fail build on missing keys, duplicate keys, empty values or over-length values.
3. Run pseudo-localization (`en-XA`) in a test build; capture layout matrix; fix clipping/overflow.
4. For future locales: translate CSV → import → in-context QA on all screens, tutorial, hints, choice, endings, store metadata → native-speaker review for tone and age-appropriateness (9+).
5. Localize store listing metadata per platform only for shipped languages (English only at launch, store text in English); no unlocalized external links.
6. Content check: no violence, gambling, ads, shame/guilt, political/religious content; age-appropriate language verified per locale before release.

## 3. Accessibility verification plan

| Test | What is verified | Evidence to store |
|---|---|---|
| `TC-A11Y-001` | Contrast tokens, colourblind simulations (protanopia/deuteranopia/tritanopia), greyscale polarity, high contrast | Contrast script output + 4 screenshots per mode in 3 rooms |
| `TC-A11Y-002` | 5-resolution matrix + 150% text + pseudo-locale + target sizes | Screenshot set at 1280×720, 1920×1080, 1920×1200, 2560×1080, 2560×1440 for every screen; bounds report |
| `TC-A11Y-003` | Sound-off playthrough with all audio muted; visual/text cue audit | Recorded muted run of `LVL-01-01`, `LVL-02-04`, `LVL-04-06`; cue checklist |
| `TC-A11Y-004` | Reduced-motion mode, screen shake/zoom/flash audit, photosensitivity ≤3 flashes/s | Side-by-side captures + frame-by-frame flash count of reward/milestone sheets |
| `TC-A11Y-005` | Keyboard-only and gamepad-only full flow; remapping; focus return; no focus trap | Input log + capture of remap persistence after restart |
| `TC-A11Y-006` | Text scale 100/125/150, pseudo-locale +40%, expansion, max lengths | Layout captures + layout validator report |
| `TC-A11Y-007` | Screen-reader labels/roles/announcer/TTS adapter; story captions | Label audit + manual pass notes (Narrator/TTS on Windows) |
| `TC-A11Y-008` | Tutorial in standard, sound-off, reduced-motion, 150% text; skip/replay | Captures of first 10 rooms' prompts in each mode |

All are **HOLD** until a build exists; design-level checks are complete, no measured pass is claimed.

## 4. Accessibility and localization acceptance criteria

- [x] Every accessibility item (`A11Y-01..18`) has a measurable acceptance criterion and a test case (`§1`, `§3`).
- [x] Sound-off playthrough and reduced-motion playthrough are in the test plan (`TC-A11Y-003`, `TC-A11Y-004`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified (`A11Y-02/03/11/12`, `TC-A11Y-001/004`).
- [x] Keyboard-only PC flow and screen-reader labels/semantics are specified (`A11Y-07/08`, `TC-A11Y-005/007`).
- [x] Launch languages (English only), fonts (OFL), RTL plan (`N/A` at launch with future plan), expansion rule (≥40%) and string-key workflow are specified (`§2`).
- [x] No text is baked into images (only brand logo/tagline exceptions; TMP renders all UI/instructions).
- [x] Settings contain independent sound, music, haptics, screen-shake and reduced-motion toggles (`§1.1`).
- [x] Target sizes and focus order are specified and measured in build tests; touch/one-hand play is `N/A — Windows PC only`.
- [ ] All measurements and playthrough tests executed on a Windows build — **HOLD** (`OQ-012`, `TC-A11Y-001..008`); no `MEASURED` claim.
- [ ] Final legal/privacy/age-rating review of accessibility and caption claims — pending `OQ-011`.

**Compliance note:** accessibility is treated as part of ethics (`EQ-19`), not an optional feature. Every assist is free, every setting is independent and reversible, and accessibility choices never change rewards, Echo eligibility, pips or ending access. No purchase prompt, ad or time pressure ever appears in an accessibility flow.

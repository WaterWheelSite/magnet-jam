# Release, Legal and Production — Magnet Jam: The Invisible Kingdom

Owning module: `release-and-legal.md` (Standard preset: checklist-level). This file covers policy use, production plan, store/launch plan, soft-launch/beta gates, 90-day post-launch plan, privacy/legal/licences/IP and risk/decision references. Platform policy rows are owned by `registers/policy-register.md`; assumptions by `registers/assumptions.md`; decisions by `registers/decision-log.md`; risks by `registers/risk-register.md`; open questions by `registers/open-questions.md`; ethics by `ethics-audit.md`.

## 1. Policy register and platform rules

All platform-specific rules live in **`registers/policy-register.md`** (`POL-001..POL-016`) with source URL, date recorded, conservative value, owner and next review date. **Live verification is pending for every row**: rows were recorded on 2026-12-24 from official policy URLs and carry `"verify current platform policy"`; the owner named in each row must re-check before the next review date.

Key conservative positions (details in the register, not repeated here):
- **Target platform:** Windows 10 22H2 / Windows 11 64-bit, DirectX 11-capable GPU, PC only (`POL-001`, `ASM-002`, `OQ-005`).
- **Store art:** conservative capsule sizes in `POL-002` must be verified against current Steamworks documentation before export; screenshots must be real gameplay captures (≥5, 1920×1080) per `POL-003`; 25-second trailer per `POL-004`.
- **Age rating:** target PEGI 3 / ESRB E via honest questionnaire; no violence, gambling, ads, IAP, UGC or online interaction; final rating `OQ-003` (`POL-005`).
- **Privacy/consent:** analytics off by default, opt-in only, no PII, reject equal to accept, withdrawal in Settings; privacy policy URL and platform data disclosure before store page (`POL-006`, `POL-012`, `POL-016`).
- **Store copy:** no guaranteed retention/revenue/addiction/medical claims (`POL-008`); no fake urgency/scarcity; no fake UI.
- **Accessibility:** WCAG 2.2 AA-aligned measurable rules (`POL-009`); only tested accessibility features advertised (`POL-013`).
- **Engine/build:** pin one Unity 6 LTS patch at bootstrap (`POL-010`, `OQ-002`); optional cloud save adapter (`POL-011`).
- **Fonts/AI:** OFL 1.1 obligations (`POL-015`); AI content disclosure/licence review if generative tools are used (`POL-014`, `OQ-009`).

When a policy changes, update the `POL` row, affected `REQ`/`TC`, store copy/assets and record a `DEC`.

## 2. Production plan and scope

### 2.1 MVP scope and cut list

**MVP (v1.0 launch = the full premium game, not a live-service shell):**
- 4 chapters × 6 rooms = **24 handcrafted levels** (`LVL-01-01..LVL-04-06`), 6 core mechanics, 4 soul behaviours, 3 endings, 24 optional Memory Echoes, 32 story beats + 3 epilogues.
- 18 screens/popups; keyboard+mouse and gamepad; remappable controls; English-only text with keyed localization architecture; 6 accessibility modes/options (reduced motion, text scale 150%, high contrast, colourblind palettes, sound-off cues, aim assist/hold-toggle).
- Premium one-time model; **no ads, IAP, subscriptions, notifications, retention loops, live ops or multiplayer** (`DEC-010`, `N/A`).
- Windows PC x64 build; local atomic save with backup/migration; opt-in PII-free analytics; no cloud dependency.

**Cut list (not in v1.0; candidates for later if approved):**
| Cut item | Reason | Revisit trigger |
|---|---|---|
| Extra playable languages (beyond English) | Small-team scope; keyed workflow keeps future localization data-only (`OQ-007`) | After launch, if demand/budget |
| Voice-over | Cost/dubbing; story beats are 2 lines, text + character hums | Not planned |
| Steam Deck / macOS / consoles / mobile | Platform QA, input, UI and policy work; `OQ-005` | Post-launch evaluation |
| Public demo / Steam Next Fest demo | Extra store/rating content; useful marketing but not required for complete game | If marketing plan supports it (`OQ-008`) |
| Photo mode, achievements, trading cards, cloud sync beyond basic save | Scope/QA; not required for core promise | Post-launch update proposal |
| Paid DLC / season pass / cosmetic store | Conflicts with complete premium promise; no paid progression | Not planned year 1 |
| Endless mode / daily puzzle / multiplayer | Not needed for story; creates retention/moderator burden | Not planned |
| Optional free "Memory Trial" bonus rooms | Nice-to-have; adds content budget and validation load | Update 1 proposal after launch data |

**Post-launch backlog (proposals only; not approved, no paid progression):**
1. **Update 1 (weeks 5–8):** accessibility/QoL patch from feedback + optional free Memory Trial (2 rooms) if production capacity allows; rollback via previous Steam depot build.
2. **Update 2 (weeks 9–12):** first additional localization pack if `OQ-007` approves, plus store metadata localization; same build/patch rollback.
3. **Update 3 (months 4–6):** free art/behind-the-scenes Journal gallery or photo mode if community feedback supports; otherwise maintenance-only. No paid DLC planned in year 1; any change is a new Decision Log entry and re-runs affected tests/ethics.

### 2.2 Definition of done

| Object | Definition of Done |
|---|---|
| Feature | Requirement IDs linked; code reviewed and merged; EditMode/PlayMode tests pass; accessible with keyboard/gamepad, reduced motion, sound-off; no new P0/P1; performance within budget; docs/traceability updated. |
| Level | `magnet-level/1` validation passes; canonical hint solution replay passes; Echo reachable; par canonical +1; manual blind play and QA run; time within ±2 min of estimate; no soft-lock; reduced-motion/text 150%/muted passes; story/music IDs resolve. |
| Screen | Layout/elements/states/back/focus/edge cases per `screens-and-ui.md`; passes 5-resolution + 150% text + pseudo-locale matrix; keyboard/gamepad only; contrast passes; no text baked; analytics/audio/animation IDs resolve. |
| Asset | Base/variant prompt in `asset-engine.md`; imported per contract; reviewed against acceptance check in target camera; licence/AI proof recorded; no `TEMP-ASSET` at beta; atlas budget met. |
| Build | CI green (package validator, content/asset validation, tests); release symbol scan clean; 10-case P0 smoke passes; size/FPS/memory budgets met; save/migration/fault tests pass; change log and artifact SHA recorded. |

### 2.3 Roles and responsibilities (RACI-style; `ASM-005` — names to be confirmed, `OQ-006`)

| Activity | Product owner | Game designer | Unity gameplay dev | Unity tools/UI dev | Art director / 2D artist | Animator/VFX | Audio designer | QA lead | Producer | Legal/privacy reviewer |
|---|---|---|---|---|---|---|---|---|---|---|
| Vision, scope, price, milestones | A/R | C | C | C | C | I | I | I | R | C |
| Mechanics, levels, story, balance | C | A/R | C | C | C | I | C | C | C | I |
| Domain/solver/save/input/audio code | I | C | A/R | C | I | I | C | C | I | I |
| UI/accessibility/content tools | I | C | C | A/R | C | I | I | C | I | I |
| Art/animation/VFX pipeline | I | C | I | C | A/R | R | I | C | C | I |
| Audio/music/haptics | I | C | I | I | C | I | A/R | C | C | I |
| Test plan, playtests, release evidence | I | C | C | C | C | C | C | A/R | C | I |
| Store copy, assets, rating, privacy, licences | A | C | I | I | R | C | C | C | R | R |
| Build/CI, release, rollback | I | I | R | C | I | I | I | C | A | I |
| Post-launch reviews/updates | A | R | C | C | C | C | C | R | R | C |

**R** = responsible, **A** = accountable (one per row), **C** = consulted, **I** = informed. Small team may combine roles, but every row keeps one accountable owner; legal/privacy review must be independent of product owner sign-off (`OQ-011`).

### 2.4 Milestones, durations and exit criteria (`ASM-022`; durations in working weeks unless noted)

| Milestone | Target timing | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| **M0 — Design baseline sign-off** | Week 0–1 | Standard design package (this repo), registers, asset prompt pack, prototype plan | Product/design/tech/art/QA/legal reviewers sign or log exceptions; scope locked; prototype pass criteria agreed | This package; `OQ-001/006/007` initial decisions |
| **M1 — Greybox prototype & Gate 4** | Week 1–3 (2-day build + 1-week playtest/analysis) | Windows greybox of 3 prototype rooms, placeholder assets, input/solver/rewind/save stub, 5-tester Round 1 notes | Gate 4 PASS (`TC-PT-001`) or REVISE with fix and retest; no P0 crashes; design update logged | Unity 6 LTS bootstrap, input map, fixed-point solver core, `OQ-004` |
| **M2 — Vertical slice** | Week 4–11 (8 weeks) | 6 polished rooms across CH-01/CH-02 incl. one Relax and one soul room; 18 screens shell; final-look art for 1 world; audio/SFX sample; save/load; content tool | Slice playable end-to-end; content validator + solver green; Round 2 testers recruited; performance within 20% of budgets; design/tech risk list shrunk | M1 pass; art/audio pipeline; SaveService; UI router; `OQ-002` pinned versions |
| **M3 — Content production** | Week 12–31 (20 weeks) | All 24 rooms, 4 world layer sets, 8 characters/endings, 122 animation sheets, 85 SFX variants, 28 music stems, 18 screens, story/strings | 24/24 levels validated and blind-played; all assets replace TEMP; all prompts generated/reviewed; localization pseudo-locale pass; P0/P1 bug count trending to 0 | M2 exit; content templates; asset batch pipeline; stable tools |
| **M4 — Beta & Round 2 playtest** | Week 32–39 (8 weeks) | Feature-complete beta; Round 2 playtest (5–8 incl. accessibility testers); tuning pass; full test suite, save/migration, 100-run determinism, 30-min soak, 5-resolution/150% text captures | Round 1/2 thresholds pass or fix/retest with ≥3 testers; 0 open P0/P1 defects; accessibility checks pass; performance/conformance evidence stored; content locked | M3 complete; QA matrix; test devices; `OQ-004`/`OQ-010` |
| **M5 — Release candidate & submission** | Week 40–43 (4 weeks) | Release candidate build; store page, capsules, 6 real screenshots, 25-s preview, copy, privacy policy, EULA/terms if required, age questionnaire, licence/third-party notices, IP check | Store assets ready; policy register re-verified; age rating submitted/approved; legal/privacy sign-off; ethics audit re-run all PASS; `TC-REL-001..003` pass; `OQ-003/011` closed | M4 complete; final art/audio; `OQ-001/008/009/011` |
| **M6 — Launch** | Week 44 | Public Windows PC release on Steam; launch-day build checks; support/FAQ ready | Launch build matches RC + hotfix only; crash/save monitoring ready; rollback depot ready; launch checklist complete | M5 approval; platform review complete |
| **M7 — Post-launch 90 days** | Weeks 45–56 | Hotfixes, tuning from evidence, optional updates 1–3 per §4, satisfaction/ethics review | No open P0/P1; rollback ready for each update; decisions logged; review response cadence met | Launch; analytics consent cohort or playtest/reviews; `OQ-005/007/008` |

Total plan ≈ 44 weeks to launch + 12 weeks post-launch, within the 12-month assumption (`ASM-022`). **No milestone has been completed at the time of this package.**

### 2.5 Work breakdown and pipelines
- **Design/content:** level authoring -> JSON export -> validator -> canonical solver -> blind play -> QA; story strings -> length/key validation -> in-context review.
- **Art/animation/VFX:** asset-engine batches 1–3 -> review in camera -> import/atlas -> animation sheets batch 4 -> frame/loop review; no asset enters without acceptance check and licence record.
- **Audio:** batch 5 SFX variants -> loudness/variant QA -> batch 6 music stems -> stem alignment/loop QA -> in-engine mix.
- **Engineering:** vertical-slice increments: boot/UI shell -> input/Mags/polarity -> Grip/solver -> anchors/chains -> souls -> save/story/ending -> analytics/accessibility. Each increment has tests and a greybox/playable end.
- **QA:** test cases maintained with requirements; smoke on every build; full regression at M2/M4/M5; defect triage daily in beta; evidence stored under `test-runs/`.
- **Localization:** English source keys -> pseudo-locale test -> future translation workflow (not in v1.0).
- **Tooling:** Python package validator/builders, Unity Level Authoring Window, Canonical Solver/Replay window, Addressables build scripts; shared `unity-publishing-pipeline` configured for Windows (see `reuse-register.csv`).
- **Communication cadence (`ASM`):** weekly design/tech stand-up, bi-weekly build review, milestone gate reviews with written decision log; change control through Decision Log; documentation change owner = producer.

### 2.6 Budget / cost assumptions (`ASM-023`; verify with vendors and actual rates)

| Cost bucket | Assumption | Amount (USD, `ASM`) | Notes |
|---|---|---:|---|
| Internal people (design, 2 Unity devs, art/animation, audio part-time, QA part-time, production) | ~6–7 FTE over ~10–11 months blended | 330,000 | Largest cost; verify salaries/contractor rates with owner (`OQ-006`) |
| Contract art/animation/audio overflow | Extra character/object/world polish + music mixing/mastering | 55,000 | Could reduce by cutting optional variants/DLC-style extras |
| QA devices, tools, software | 3 PC classes, test devices/controllers, font/audio tools, storage/CI minutes | 10,000 | Store fees separate |
| Store fees, legal, trademark/privacy review, age-rating admin | Steam direct fee, IP/trademark search, privacy policy/legal review | 15,000 | External counsel quote required (`OQ-011`) |
| Contingency | ~2.4% of total; small-team buffer | 10,000 | May need 10–15% in reality; part of risk review |
| **Total** | **Excludes paid marketing/user acquisition** | **420,000** | `ASM-023`; re-baseline if scope/team changes |

### 2.7 Build-start gate and change control
- **Build-start gate:** design baseline signed off (M0); P0/P1 design gaps closed; prototype pass criteria agreed; Unity 6 LTS patch/package versions chosen; repository access and test devices ready; IP/title risk noted with rename fallback. Any scope change after sign-off goes to Decision Log, updates affected requirements/tests/assets, and re-runs the Ethics Audit if a feature/screen/price/copy changes.
- **Risk register:** `registers/risk-register.md` has **18 active risks** with likelihood/impact/early warning/mitigation/owner; top 5: RSK-001 core flip not fun, RSK-002 Grip targeting ambiguity, RSK-003 deterministic solver/soft-lock, RSK-004 tutorial overload, RSK-007/008/009 production/art/scope. Review cadence: weekly during M1–M5; add/close via Decision Log.
- **Open questions / decisions:** 12 open questions in `registers/open-questions.md`; 18 decisions in `registers/decision-log.md`; owners and dates assigned.
- **Documentation handoff:** this repo `.docs/gameplan/` + `tools/` is the design baseline; `README.md` maps files; `GAME-DESIGN.md` is the master snapshot; any change updates owning file(s), `registers/`, `GAME-DESIGN.md`, `PROGRESS.md` and validator.

### 2.8 Documentation sign-off

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | — (assign) | Design baseline approval | Pending (`OQ-006`) | Budget/team confirm (`ASM-005/022/023`) |
| Game designer | — (assign) | Design baseline reviewed | 2026-12-24 (author) | Prototype evidence pending (`OQ-004`) |
| Tech lead | — (assign) | Technical plan reviewed | Pending | Unity patch/package pin (`OQ-002`); determinism tests pending |
| Art director | — (assign) | Art direction/prompts reviewed | Pending | AI/tool disclosure (`OQ-009`) |
| QA lead | — (assign) | Test plan reviewed | Pending | Build/playtest evidence (`OQ-012`) |
| Accessibility lead | — (assign) | Accessibility plan reviewed | Pending | Build measurements pending |
| Legal / privacy reviewer | — (assign) | Legal/privacy checklist reviewed | Pending | Trademark, policy, processor, rating (`OQ-001/003/010/011`) |
| Producer | — (assign) | Release gate owner | Pending | Full release sign-off `HOLD` |

## 3. Store and launch assets

### 3.1 Platform checklist (verify current policy before submission)

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Windows PC / Steam | `AST-BRAND-001` 1024×1024 master, downsample to required sizes; verify Steam icon/community assets (`POL-002`) | `STORE-01` main capsule 616×353, `STORE-02` small capsule 231×87, `STORE-03` header 460×215, `STORE-04` library hero 3840×1240, `STORE-05` library logo 1280×720 (verify current Steam sizes) | 6 real 1920×1080 gameplay captures (`STORE-06..11` composition guides), replace guides with build captures; ≥5 per `POL-003` | 25-second 1920×1080 30 fps trailer (`STORE-12` storyboard), real gameplay + logo/tagline; verify whether trailer required (`POL-004`) | English short/long copy below; accurate, no guarantees (`POL-008`) | Puzzle, Adventure, Indie; tags: Story Rich, Puzzle Platformer, Physics, Cute, Relaxing, Singleplayer | Target PEGI 3 / ESRB E; honest questionnaire; verify board (`POL-005`, `OQ-003`) | Steam store page setup, privacy policy URL, data disclosure, accessibility fields only if tested, age rating, build/depot, review (`POL-006/013`) |

### 3.2 Store copy and metadata (English source; owner: producer + designer + legal reviewer)

**Title:** Magnet Jam — The Invisible Kingdom

**Short description (≤300 chars):**
> Guide Mags, a tiny two-pole magnet, across floating Ferrum. Switch polarity to pull or push machines, ride magnetic rails, reunite Magnet Souls, and choose how to reconnect a drifting world. A cozy 2.5D story-puzzle adventure about closeness, distance, and the space between.

**Long description:**
> Ferrum was once held together by an invisible magnetic Lattice — a network that linked floating islands, factories, memories and the people who lived on them. When a tiny magnetic creature named Mags wakes an ancient engine beneath the abandoned Cinderworks foundry, the Lattice begins to unthread. Districts drift apart. Bridges forget their shape. Magnet Souls lose the ones they love.
>
> You are Mags: half Crimson, half Azure, and small enough to stand on a gear tooth. Your gift is simple and strange — you can switch which way you pull. Opposite poles attract. Matching poles push away. The same rule that moves a crate or a bridge also moves you, and every Magnet Soul reads the steady glow you carry.
>
> Travel four drifting regions, from lantern-lit market islands to a quiet snowy archive and the gold-ringed engine at the heart of the world. Reconnect bridges, wake a gentle sleeping machine, seat two magnets who cannot stop repelling each other, and discover why the Latticewrights chose to keep Ferrum apart. At the Last Polarity, you decide how the world will hold together — with a third way waiting for those who listen to every memory.
>
> Magnet Jam is a complete single-player 2.5D puzzle adventure with no timers, no fail pressure, no ads and no purchases after the initial game: just tactile magnetic puzzles, warm characters, and room to think.

**Feature bullets:**
- **Flip the whole room.** Switch between Crimson `+` and Azure `−` to turn a pull into a push and back again, with clear, readable feedback.
- **Magnetic movement.** Zip to rails, cling to moving anchors and release with a satisfying repel hop.
- **Chains that listen.** Grip one relay to move bridges and machines no single pull could manage.
- **Magnet Souls with their own pull.** Steady a shy bolt-bird, seat two repelling friends, wake a sleeping giant, and bring a floating city back into tune.
- **A world that visibly re-threads.** Lanterns, bridges, constellations and cities light up as you repair them.
- **A complete, calm adventure.** 24 handcrafted rooms across four chapters, 24 optional Memory Echoes, three endings, full controller/keyboard support and no ads or in-game purchases.

**What's New template:**
> `Magnet Jam — The Invisible Kingdom` v`<version>`: `<summary of fixes/updates>`. No changes to save compatibility unless stated. Thank you for playing — please report issues to `<support contact>`.

**Keywords / category / tags:** Puzzle, Adventure, Indie; Singleplayer; Story Rich, Puzzle Platformer, Physics, Cute, Relaxing, Emotional, Hand-drawn? Use "Stylized" not "Hand-drawn" (3D-rendered sprites); tags: `Singleplayer`, `Puzzle`, `Adventure`, `Story Rich`, `Puzzle Platformer`, `Physics`, `Cute`, `Relaxing`, `Stylized`, `Family Friendly`. No misleading tags such as multiplayer, RPG, horror, roguelike, achievements if none.

**Competitor differentiation (category-level, no disparaging claims):** unlike crate-pushers where the player only moves objects, Magnet Jam's core verb flips the *relationship* between Mags, loose bodies, anchors, chains and creatures; unlike physics sandboxes, it is authored, deterministic, calm and no-fail; unlike visual novels, the story is expressed through spatial repair and systemic Magnet Souls. Not a competitive/score game; no leaderboards, ads or purchases.

**Trademark / similarity summary:** working title is from the user brief (`FACT-USER`); no trademark search or exhaustive similarity search has been completed — **`HOLD`** (`OQ-001`, `OQ-011`). Name "Magnet Jam" may have existing uses; before store page, owner completes USPTO/EUIPO/UKIPO search and Steam/itch/console store search; fallback is a distinct subtitle/rename with logo/asset updates via Decision Log. No existing IP, characters, music or UI are copied; style references are described in words only (`art-assets.md` §1.2). Character/world names (`Ferrum`, `Mags`, `Rivet`, `Lark`, `Nim`, `Orla`, `Vey`, `The Unison`) require clearance.

**Localized metadata:** `N/A — English-only launch (DEC-012, ASM-014); store listing in English; future localization follows store metadata workflow.`

### 3.3 Preview video storyboard (25 s, 1920×1080, 30 fps; real gameplay + logo/tagline)

| Time | Visual (real gameplay captures unless noted) | On-screen text (localized keys / short overlay) | Audio / music | Purpose |
|---|---|---|---|---|
| 0–3 s | `LVL-01-01`: Mags flips Crimson→Azure, Grip snaps, crate reverses and docks with a bright latch; no logo yet | `"Opposite pulls. Matching pushes."` | `MUS-003` pulse + `SFX-MAG-005`, `SFX-OBJ-002`, combo notes C5-D5 | Hook in first 3 s: the relationship flip. |
| 3–8 s | Quick cuts: Lark hopping to steady Azure glow; Nim and Orla seating on Harmony Seats; echo tri-ring opening | `"Steady hands for shy sparks."` / `"Two notes, one chord."` | `MUS-004` marimba + `SFX-SOUL-003/006/008`, `SFX-OBJ-011` | Relatedness, characters, warmth. |
| 8–14 s | Anchor zip up a foundry shaft; chain bridge sliding across archive gap; Driftmarket city cores braiding and islands aligning | `"One pull moves the whole chain."` | `MUS-006` engine pulse rising, combo G5/A5, quiet dip before bloom | Variety, scale, "aha" chain. |
| 14–20 s | Sleeper wakes; Undercore engine rings; Choice Dais with three sigils glowing; brief ending illustration glimpse (no spoilers of outcomes) | `"How should a world hold together?"` | `MUS-008` swell into `MUS-006`, soft milestone swell | Stakes, mystery, autonomy; no fake urgency. |
| 20–25 s | Logo `AST-BRAND-002` on warm sky (title card), platform/rating line, release date/`"Out now"` only if true; URL/store badge if platform allows | `"MAGNET JAM — The Invisible Kingdom"` + `"Sometimes the way forward is a gentle push."` | `MUS-001` warm pad resolves; no loud stinger | Brand recall, honest call to action. |

### 3.4 Screenshot plan (6 real build captures, 1920×1080 PNG)

| Order | File name (planned) | Caption (≤60 chars) | Feature proved | Source level/capture | Crop/notes |
|---|---|---|---|---|---|
| 1 | `store_ss_01_first_pull.png` | "Switch your glow. Flip the whole room." | Polarity + Grip + HUD + Echo | `LVL-01-01` | Show Mags, tether, crate, socket, Echo ledge, HUD goal counter; no fake UI. |
| 2 | `store_ss_02_hang_time.png` | "Ride magnetic rails. Let go with a hop." | Magnet Ride + attach + repel | `LVL-01-04` | Vertical shaft, anchor and tether, Frayed Arc warning; no spoiler. |
| 3 | `store_ss_03_two_who_repel.png` | "Two notes can share a chord." | Magnet Souls + seats + resonance | `LVL-02-04` | Nim seated, Orla approaching, both glyphs visible; warm market background. |
| 4 | `store_ss_04_chain_bridges.png` | "One pull moves the whole chain." | Chain magnetism + double chain | `LVL-03-04` | Chain relay, tension bars, bridge extending, Echo ledge. |
| 5 | `store_ss_05_city_of_cores.png` | "Bring a floating city back into tune." | City Cores + world restoration scale | `LVL-02-06` | Core pairs braiding, aligned islands, lantern strings; Mags small in foreground. |
| 6 | `store_ss_06_last_polarity.png` | "At the Last Polarity, you choose." | Final choice + engine + three sigils | `LVL-04-06` | Choice Dais ready, engine cores, three sigils; no ending spoilers/fake UI. |

All six are composition guides in `asset-engine.md` (`STORE-06..11`) and **must be replaced by real final-build captures** before submission; no fabricated UI, no features not in build, no misleading captions.

### 3.5 Store asset list

| Asset | File (planned) | Dimensions / format | Size target | Locale variants | Owner | Status |
|---|---|---|---|---|---|---|
| App icon | `store_icon_1024.png` | 1024×1024 PNG | ≤2 MB | none (graphic) | Art director | Specified (`AST-BRAND-001`) |
| Main capsule | `store_capsule_main.png` | 616×353 PNG/JPG (master 1232×706; verify current) | ≤1 MB | none | Art director | Specified (`STORE-01`) |
| Small capsule | `store_capsule_small.png` | 231×87 PNG | ≤200 KB | none | Art director | Specified (`STORE-02`) |
| Header capsule | `store_header.png` | 460×215 PNG | ≤500 KB | none | Art director | Specified (`STORE-03`) |
| Library hero | `store_library_hero.png` | 3840×1240 PNG/JPG | ≤4 MB | none | Art director | Specified (`STORE-04`) |
| Library logo | `store_library_logo.png` | 1280×720 PNG alpha | ≤1 MB | none | Art director | Specified (`STORE-05`) |
| Screenshots | `store_ss_01..06_*.png` | 1920×1080 PNG | ≤3 MB each | none (English HUD) | Producer/QA | Capture required; guides `STORE-06..11` |
| Trailer | `store_trailer_25s.mp4` | 1920×1080, 30 fps, H.264/AAC, 25 s | ≤80 MB | none | Producer/editor | Storyboard `STORE-12`; capture required |
| Promo poster | `store_poster_1200x1600.png` | 1200×1600 PNG | ≤3 MB | none | Art director | Specified (`STORE-13`) |
| Short/long description | `store_copy_en.md` | text | ≤ platform limits | English | Producer | Drafted §3.2; verify limits |
| Privacy policy | `privacy_policy.md` URL | web page + in-game summary | N/A | English | Legal/privacy | Draft outline §5; publish by M5 |

## 4. Soft launch, launch and 90-day post-launch plan

### 4.1 Soft launch / closed beta (2–4 weeks; `ASM`)

For a premium single-player PC game, "soft launch" = **closed beta/Steam playtest-like cohort** before public launch (no paid acquisition, no regional price tricks). Window: **minimum 2 weeks, target 4 weeks** (weeks 32–39 overlap with M4) with 30–100 invited players or the Round 2 5–8 moderated cohort + wider closed beta if available. Metrics are consent-gated analytics + beta surveys; no ads/IAP KPIs.

| Area | Metric | Go / Tune / Fix / Stop thresholds (`ASM`) |
|---|---|---|
| Onboarding | Tutorial completion, first-room completion | Proceed if ≥85% tutorial, ≥90% first room; Tune 70–85%; Fix <70% (prompt clarity) |
| Difficulty | Attempts/win, rewinds/win, hint usage, level drop-off | Proceed if median attempts ≤1.8, rewinds ≤2, drop-off <12%; Tune if 1.8–2.5 or drop-off 12–20%; Fix >2.5, rewinds >4, drop-off >20% |
| Satisfaction | Survey enjoyment/fairness/Thank You Test, review sentiment | Proceed if fairness ≥4/5, Thank You Test ≥80% yes; Tune if 3.5–4; Fix <3.5 |
| Technical | Crash-free sessions, save errors, load/FPS budgets | Proceed if crash-free ≥99.5%, save errors <0.5%, 95% samples ≥30 FPS low-end; Fix any failure (crash/save = P0, stop rollout) |
| Accessibility | Mode usability, contrast/150% text/muted checks | Proceed if all A11Y tests pass; Fix any blocked flow before launch |
| Ethics/privacy | Consent behavior, no pre-consent events, copy/screenshots review | Proceed only if 0 open FIX and all consent tests pass; Stop if any privacy/policy breach |

**Decision:** Proceed / Tune (fix list, retest ≥3 testers) / Fix (block launch) / Stop (re-scope). Exit criteria documented in Decision Log; no launch with open P0/P1.

### 4.2 Launch / update checklist
- [ ] All store assets in required sizes/formats, real gameplay screenshots, trailer, accurate English copy; policy register re-verified (`POL-001..016`).
- [ ] Privacy policy URL live, in-game privacy summary, data disclosure, consent flow tested, age rating submitted/approved, terms/EULA if required.
- [ ] Licences/third-party notices complete and shipped; IP/trademark clearance documented; AI disclosure if applicable.
- [ ] Release candidate passes CI, package validator, 10-case P0 smoke, full regression, save/fault injection, 100-run determinism, 30-min soak, 5-resolution/150% text, muted/reduced-motion passes, release symbol scan.
- [ ] Ethics audit re-run: 0 open FIX; accessibility lead and legal/privacy sign-off recorded.
- [ ] Steam depot/rollback previous build verified; support contact/FAQ, review response plan, incident process ready.
- [ ] Launch-day build hash matches approved RC (hotfix only after approval; no unreviewed content).

### 4.3 90-day post-launch plan (weeks after launch, `ASM`)

| Window | Focus | Activities | Exit / rollback rule |
|---|---|---|---|
| Weeks 1–2 | Monitor & hotfix | Watch crash-free, save errors, focus/input issues, store reviews, support inbox; hotfix P0/P1 via Steam depot update; respond to reviews within 3 business days (`ASM`). | Any P0 data loss/purchase-free failure -> pause rollout/patch immediately; rollback to previous depot if hotfix regresses. |
| Weeks 3–4 | Tune from evidence | Use opt-in analytics + reviews + playtest feedback to tune room clarity/par/hint visibility; no added pressure or monetisation; update via patch. | Changes A/B tested only with consent and guardrails; rollback on fairness/drop-off decline >2 pts. |
| Weeks 5–8 | Update 1 (optional free QoL/Memory Trial) | Accessibility/quality fixes; if capacity allows, 2 free Memory Trial rooms designed/validated with same pipeline; localization pack if approved. | Feature-flag/rollback via previous depot; retest save migration, content validator, all P0 smoke, ethics; no paid progression. |
| Weeks 9–12 | Update 2 + satisfaction review | Second localization/QoL update if approved; review Thank You Test/store rating/review sentiment; publish post-launch report; decide whether Update 3 is warranted. | Rollback ready; if satisfaction/ethics warning signs, fix design, do not add retention pressure. |
| Months 4–6 (backlog) | Update 3 (only if approved) | Optional free art/Journal gallery/photo mode or maintenance-only. | New Decision Log, design/test/ethics pass, no paid DLC year 1. |

**Kill switches/rollback:** every update ships via Steam depot with the previous build kept ready; analytics adapter and cloud adapter can be disabled locally/remote if causing issues; content changes ship as new builds (no remote live content). Review response cadence: 3 business days; incident process per §5.7.

## 5. Legal, privacy and compliance

### 5.1 Ethics and policy summary
- `ethics-audit.md`: **111 rows, all PASS at design stage, 0 open FIX**; no ads, IAP, subscriptions, notifications, daily rewards, streaks, loot boxes, gambling look-alikes, pay-to-win or paywalled completion exist (`DEC-010`). Release-candidate re-audit required before submission (`OQ-012`).
- Compliance sign-off owner: Legal/privacy reviewer + producer; both approvals required at M5 (`OQ-011`).

### 5.2 Age rating and content descriptors
- **Target audience:** 9+ family-friendly, core 13–35 (`ASM-004`). **Target rating:** PEGI 3 / ESRB E; final board rating via honest questionnaire (`OQ-003`, `POL-005`). If gentle peril triggers PEGI 7/ESRB E10+, accept and update store metadata; no content change needed unless rating requires.
- **Content descriptors prep (verify current board):** Violence — none; Blood/Gore — none; Language — none; Sexual content — none; Gambling — none; Drugs/alcohol — none; Horror/fear — gentle cartoon peril (falling into cloud void, soft Frayed Arc rewind, huge calm machine, buried eye pressure); Ads — none; In-app purchases — none; Users interact/online — none; UGC — none; Data collection — optional opt-in analytics only.
- **Child-directed considerations:** no purchase, external links, social features, chat, ads, notifications or account; no personal data requested; analytics off by default; no behavioural advertising. If platform/legal classifies as child-directed, analytics remains off unless a guardian process is approved (`OQ-010`).

### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis (if analytics enabled) | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save (`save_v1.json` + `.bak`) | Progress, settings, Echoes, endings, controls | Yes — to play | Local storage/contract necessity (game functionality) | Player device only | No one (local; optional platform cloud if enabled by player) | Until deleted/uninstalled | Delete save in support/settings? (provide Reset Save in Settings with confirm) or uninstall | Local-necessary | No PII; safe for children |
| Local settings/consent audit | Remember volume/accessibility/consent choice | Yes | Local storage/consent record | Player device only | No one | Until save deleted | Reset save/uninstall | Local-necessary (`ANL-023/024`) | No PII |
| Pseudonymous `profile_id` (random UUID) | Deduplicate events/session counts if analytics enabled | Optional (analytics) | Consent | Generated locally, not derived from hardware | Analytics processor only if enabled | 90 days raw; aggregate 24 months | Reset profile/delete request; overwritten with new UUID | Analytics | Minimal; no child tracking |
| Analytics gameplay events (`ANL-001..038`) | Difficulty/fairness/funnel/technical health | Optional | Consent | In-game interactions | Analytics processor only if enabled (DPA; `OQ-010`) | Raw 90 days; aggregate ≤24 months | Withdrawal clears unsent queue; deletion request/support; processor deletion per DPA | Analytics/Technical | Off by default; no behavioural targeting |
| Sanitized local logs | Diagnose errors on device | Yes (local only) | Legitimate interest/game functionality (local) | Game runtime | No one unless player opts in and manually exports sanitized support bundle | 3 files × 2 MB rotating; local | Overwritten/deleted on uninstall | Local-necessary | No PII/paths/tokens; safe |
| Cloud save copy (optional, if platform cloud enabled) | Restore progress on another PC | Optional | Contract/game functionality | Local save | Platform cloud service | Until player deletes/overwrites | Platform account/save management; local uninstall guidance | Local-necessary (opt-out if platform allows) | No PII beyond platform account |
| Support emails (if player contacts) | Answer support request | Optional | Consent/contract | Player message | Support inbox only | ≤12 months | Delete on request | Support-necessary | Guardian contact for minors; not collected in-game |

**No other data collected:** no name, email (unless player emails support), account, precise location, contacts, photos, camera, microphone, advertising ID, device serial, IP stored by game, or free-text in analytics. **Privacy policy outline (publish URL before store page; owner legal/privacy reviewer):** who we are; what is collected (local save, optional opt-in analytics, local logs, optional cloud); why; legal basis; retention; where processed (processor details once chosen, `OQ-010`); rights (access, deletion, correction, portability, withdraw consent, lodge complaint); children (no personal data from children; analytics off by default; guardian contact); third parties (no ads, no data sale; analytics processor only with DPA); international transfers; security; changes; contact; effective date. **Regional review:** GDPR/UK GDPR, CCPA/CPRA, COPPA/GDPR-K, platform data-safety/portal privacy rules to be verified with legal review before enabling analytics (`OQ-010`, `OQ-011`). **Consent flow:** `SCR-CONSENT-01` equal buttons, default off, withdrawal in Settings, unsent queue cleared; described in `analytics-privacy.md` §1.

### 5.4 Ad and IAP disclosures
**The game contains no ads and no in-app purchases.** One-time purchase includes the full 24-room game, all endings, Echoes, hints and accessibility features. No subscriptions, loot boxes, paid randomness, battle pass or DLC in year 1. Store copy states this plainly. Refunds/support follow Steam policy and are handled honestly (`POL-007`). There is no purchase prompt, restore flow, parent gate for purchases or ad offer (`N/A — no ads/IAP`).

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `AST-FONT-001` | Baloo 2 | Google Fonts / Ek Type (verify copyright) | Font | SIL OFL 1.1 | Yes | Retain copyright/licence notice; no endorsement claim | Allowed under OFL (reserved name rules apply) | `POL-015`; download licence.txt with font package | Pending download check (`OQ-009/011`) |
| `AST-FONT-002` | Atkinson Hyperlegible | Google Fonts / Braille Institute (verify) | Font | SIL OFL 1.1 | Yes | Retain notice | Allowed under OFL | `POL-015`; licence.txt | Pending download check |
| `PKG-UNITY-01` | Unity 6 LTS Editor + runtime | Unity Technologies | Engine/tool | Unity Companion License / Unity Terms of Service | Yes, under Unity terms | Per Unity terms | Under Unity terms | Unity 6 LTS licence files with install; `POL-010` | At bootstrap (`OQ-002`) |
| `PKG-UNITY-02` | URP, Input System, TextMeshPro/UGUI, Localization, Addressables, Test Framework | Unity Technologies | Unity packages | Unity Companion License | Yes | Per Unity terms | Under Unity terms | Package licence files / `ThirdPartyNotices.txt` | At bootstrap (`OQ-002`) |
| `PKG-NEWTON-01` | Newtonsoft Json for Unity | James Newton-King / Unity package | Code package | MIT | Yes | Copyright notice in notices file | Allowed | MIT licence in package | At bootstrap (`OQ-002`) |
| `ART-MAGNET-01` | All Magnet Jam art, sprites, UI, VFX, animation sheets (`AST-*`, `ANM-*`) | Project-owned/commissioned for WaterWheelSite/magnet-jam | Art | Project-owned; contractor IP assignment required | Yes | No (project-owned) | Allowed | `reuse-register.csv`, `DEC-017`; contracts to be signed | Before asset kickoff (`OQ-009/011`) |
| `AUDIO-MAGNET-01` | All Magnet Jam SFX and music (`SFX-*`, `MUS-*`) | Project-owned/commissioned (or licensed library per row) | Audio | Project-owned / per-asset licence | Yes | As per contract; no third-party music without licence | As per contract | Contracts/licences stored; `OQ-009` | Before audio production |
| `TOOL-PY-01` | Python 3.10+ stdlib package tools | Project-owned scripts; Python Software Foundation licence for interpreter | Tool | PSF licence (interpreter); project-owned scripts | Yes | Not required in game | Scripts project-owned | Standard library only; no third-party pip packages | 2026-12-24 |
| `PIPE-ORG-01` | `unity-publishing-pipeline` / `game-dev-unity-skills` | WaterWheelSite internal | Build pipeline/reference | Internal ownership — verify with owner | Internal use | No | Per internal repo | `reuse-register.csv` `ORG-PIPE-01`/`ORG-SKILLS-01` | Review at M1 (`OQ-006`) |
| `STORE-MAGNET-01` | Store assets (`STORE-*`), screenshots, trailer | Project-owned; real build captures | Marketing | Project-owned; no stock logos/music | Yes (on store) | No | Allowed | `STORE-*` prompts and captures | Before submission |
| `AI-DISCLOSURE-01` | Any generative-AI-assisted outputs (if used) | To be recorded per tool/asset | Disclosure | Per tool terms + platform policy | Verify | Per platform | Per tool | Tool/licence log; Steam AI disclosure (`POL-014`) | Before asset generation (`OQ-009`) |

**Font verification:** before build, download `Baloo 2` and `Atkinson Hyperlegible` from official Google Fonts repositories, store the `OFL.txt`, confirm copyright holder names for the notices file, and update this table with verification date. No unlicensed fonts or sound-alike music may be used.

### 5.6 IP clearance and originality
- **Trademark/name search:** **HOLD** (`OQ-001`) — complete knockout search for "Magnet Jam", "The Invisible Kingdom", character/world names in relevant classes (9, 16, 28, 41) + storefront/Steam/console/mobile similarity search before store page; record findings; rename/logo fallback ready.
- **Mechanics/art/audio originality:** all mechanics are common magnetic/puzzle concepts expressed in original rules, characters, story and art; no existing game assets, music, code or UI copied. Style reference images are described in words only (`art-assets.md` §1.2), not copied screenshots. Names and lore originate in user brief (`Ferrum`, `Mags`, Magnet Souls) plus new original names (`DEC-014`).
- **Contractor IP:** every commissioned artist/animator/audio contributor signs IP assignment + warranty of originality; no third-party assets without licence proof; AI tool use per `OQ-009`.
- **Similarity check:** before launch, compare store page/icon/logo/trailer to top games in puzzle-adventure category; record result; adjust if confusingly similar.

### 5.7 Terms, support and incident handling
- **Terms/EULA:** EULA/terms outline if platform requires: licence grant for personal use, no reverse engineering beyond law, no warranty, limitation of liability, governing law, refunds per platform, privacy link, children's notice, changes. Owner legal reviewer; publish with store page.
- **Support:** support contact email/Steam community hub FAQ (English); FAQ covers controls, save location, reset save, controller issues, accessibility options, known issues, refunds. Response cadence 3 business days (`ASM`). No in-game account/registration required.
- **Security:** no secrets in client; save validation; no PII in logs; no unnecessary OS permissions; no kernel drivers/anti-cheat (none needed).
- **Incident process (privacy/purchase/ad-policy/save):** detect (telemetry/support/reviews) -> disable affected feature via kill switch/rollback build -> notify producer/owner and legal/privacy reviewer within 1 business day -> contain (patch/depot rollback/analytics off) -> fix and test -> document in Decision Log and, if personal data affected, notify per applicable law/regulator/processor DPA -> publish support note if needed. Save data loss is always P0 -> immediate hotfix/rollback, preserve `.bak`.

## 6. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source URL, recorded date, conservative value, owner and next review date (`registers/policy-register.md`; live re-verification explicitly pending).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per target platform (§3; screenshots/trailer must be real captures).
- [x] Soft-launch/closed-beta plan has 2–4 week window, metrics and go/tune/fix/stop gates marked `ASM` (§4.1).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and an 18-row risk register exist (§2; `registers/risk-register.md`).
- [x] Age rating, privacy policy/data inventory, consent, children's rules and disclosures specified (§5.1–5.4).
- [x] Every third-party asset/package anticipated is in the licence register (§5.5; verification dates/owners set).
- [x] Trademark and similarity check plan is defined — **actual search `HOLD`** (`OQ-001`).
- [x] 90-day post-launch plan has rollback/kill switches and review cadence (§4.3).
- [x] Legal/privacy sign-off owner and date are recorded as pending — `HOLD` (`OQ-011`); not claimed as signed.
- [x] No store copy violates `references/ethics.md` rule 15 (no guaranteed retention, revenue, addiction or medical claims).
- [ ] Final store assets, rating, privacy policy URL, trademark search, licences and legal sign-off completed — **HOLD** (`OQ-001/003/009/010/011`).

**Compliance note:** this is a complete premium game with no ads, purchases, subscriptions, paid randomness, live ops or retention pressure. All store and legal copy must remain truthful, non-manipulative and evidence-based; no launch claim is made until the checklist and sign-offs above are actually completed.

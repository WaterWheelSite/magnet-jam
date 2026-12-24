# Technical Plan — Magnet Jam: The Invisible Kingdom

Owning module: `unity-engineering.md`. Architecture, save, determinism, performance, platform adaptation, build/CI, debug strip and coding standards. Mechanics rules live in `mechanics.md`; simulation owns force math and update order in `simulation.md`; UI/scene prefab detail in `screens-and-ui.md` §10; release/legal in `release-legal.md`.

## 1. Technical baseline

| Item | Decision | Exact version / rule | Reason | Owner |
|---|---|---|---|---|
| Engine | Unity **6 LTS** | `6000.0.x` LTS; exact patch pinned at project bootstrap and recorded in `BUILD.md` (`OQ-002`); no floating "latest" | Stability, 2D URP support, console-free PC-first build | Tech lead |
| Render pipeline | **URP with 2D Renderer** | Package version aligned to pinned Unity 6 LTS; 2D Renderer, 2D Lights (max 4 active per room), no HDRP | Layered 2.5D sprites, 2D lights and sorting | Tech lead |
| Scripting backend | **IL2CPP** | Windows x64, .NET Standard 2.1, C# 9 as supported by Unity 6 LTS | Performance, stripping, release hardening | Tech lead |
| Minimum OS | Windows 10 22H2 / Windows 11, 64-bit | DirectX 11-capable GPU, 8 GB RAM minimum, 1080p display; verify current platform policy (`POL-001`) | Target PC audience | Producer / tech lead |
| Input | Unity **Input System** package | Version pinned at bootstrap; action maps for keyboard+mouse and gamepad, runtime rebinding, device glyph auto-switch | Remapping, gamepad parity, accessibility | Gameplay dev |
| UI text | **TextMeshPro / UGUI** | Fonts `AST-FONT-001/002` as dynamic SDF assets with fallbacks | Crisp scalable text, pseudo-localization | UI dev |
| 2D tools | SpriteRenderer, SpriteAtlas, URP 2D Lights | No runtime 3D meshes; no skeletal rigs; sprite sheets + transform/particle composition | 2.5D look with deterministic 2D logic | Art/tech |
| Data format | ScriptableObjects for authored data; schema-versioned JSON export for validation/solver; JSON save | `magnet-level/1`; `save_v1.json`; source-of-truth authoring in ScriptableObjects, JSON validator catches drift | Designer workflow and testability (`DEC-013`) | Tech lead / designer |
| Serialization | `com.unity.nuget.newtonsoft-json` (MIT) for save/content JSON | Version pinned at bootstrap; no `JsonUtility` limitations for dictionaries/lists | Stable versioned JSON | Tech lead |
| Testing | Unity **Test Framework** | Version pinned at bootstrap; EditMode + PlayMode test assemblies | Automated regression | QA lead |
| Localization | Unity **Localization** package | Version pinned at bootstrap; English launch + pseudo-locale test | Keyed strings, future locales data-only | UI dev |
| Content loading | Unity **Addressables** | Version pinned at bootstrap; groups Core, UIStories, CH01..CH04 | Chapter-scoped load/unload, memory control | Tech lead |
| Audio | Unity AudioSource + AudioMixer (no third-party audio middleware) | 48 kHz source, Ogg/Vorbis music, ADPCM/PCM SFX | Simple, reliable mix groups | Audio dev |
| Version control | Git + Git LFS | `main` protected; feature branches; `.gitattributes` for PSD/KRA/PNG/WAV/MP4; LFS files tracked | Team workflow and reproducible assets | Producer |
| Color space | Linear | sRGB textures, sRGB UI color tokens | Consistent 2D lighting and palette | Art/tech |

Exact package versions are pinned in `Packages/manifest.json` and `Packages/packages-lock.json` at bootstrap (`OQ-002`); this document records the version *policy*, not a claim that a project exists.

## 2. Architecture and key systems

### 2.1 Layers and assemblies

| Layer / assembly | Responsibilities | Must not |
|---|---|---|
| `Game.Domain` | Polarity rule, fixed-point types, force math, TetherBody/RailBody/TrackChain/ClusterChain rules, goal evaluator, soul FSM tables/state machines, progression/Echo rules, pip calculation, ending unlock logic | Reference UnityEngine, UI, audio, IO or platform APIs |
| `Game.Application` | `LevelRuntime`, `SimulationLoop` orchestration, `StoryDirector`, `HintService`, `SaveCoordinator`, `CheckpointService`, `AnalyticsGate`, use-case interfaces | Hard-wire SDKs or UI components |
| `Game.Infrastructure` | Save file IO, JSON serialization, Addressables loader adapter, local settings, analytics adapter, logging/error handling, input device detection, optional cloud-save adapter | Contain gameplay rules |
| `Game.Presentation` | Input adapter, `MagsView`, `SheetAnimator`, camera controller, VFX pool, UI views/router, audio director, haptics facade, reticle/tether rendering | Write solver state or decide win/fail |
| `Game.Content` | LevelDefinition/Chapter ScriptableObjects, string tables, tuning constants, content validation attributes | Contain mutable runtime state |
| `Game.EditorTools` | Level Authoring Window, JSON exporter/importer, content validator, canonical replay tool, asset/prompt checks, build scripts | Ship in player builds |
| `Game.Tests.EditMode` / `Game.Tests.PlayMode` | Domain tests, solver golden replays, FSM tests, save fault injection, UI/navigation smoke, level load/validator, scene integration | Require network or real platform services |

Dependency direction: `Presentation -> Application -> Domain`; `Infrastructure -> Application`; `Content -> Domain`. Domain has zero Unity dependencies so rule tests are fast and deterministic. Scene objects are thin views; they never own puzzle truth.

### 2.2 Scene loading and content flow

- **Persistent `Boot` scene:** `GameBootstrap` creates `InputRouter`, `SaveService`, `AudioDirector`, `UIRouter`, `AddressablesLoader`, `AnalyticsGate`, `ErrorHandler`, shared font/UI atlases and `GameFlow` state machine.
- **Additive scenes:** `MainMenu` (menu + Journal/Settings/Consent/Help/Credits/Error overlay prefabs), `Map` (Lattice Map + Preview), `Gameplay_Chapter` (room root built at runtime from level data + chapter Addressables art group), `UIOverlay` (Story/Pause/Hint/Result/Fail/Choice/Ending prefab roots on dedicated canvases).
- **Loading thresholds:** room load from Map/Next shows no spinner if under 250 ms; over 250 ms uses in-place progress on Preview/Result fade; chapter transition uses `ANM-UI-001/002` crossfade and `MUS-014` chapter stinger.
- **Addressables groups:** `Core` (fonts, shared UI atlases, icons, common objects, core SFX), `UIStories` (story cards, endings, character art), `CH01`, `CH02`, `CH03`, `CH04` (level assets, chapter world layers, chapter music stems, level-specific object/soul art). Unload the previous chapter group when the next chapter's transition completes; keep `Core`/`UIStories` loaded.
- **No per-frame allocations in hot paths:** solver arrays preallocated; events struct/static buffers; `SheetAnimator` reads precomputed frame tables; no LINQ in `Tick`; string concatenation only in non-gameplay UI. `OnDestroy`/unsubscribe rules for every event subscription.

### 2.3 Key system table

| System ID | System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|---|
| `SYS-01` | InputRouter & rebinding | Read keyboard/mouse/gamepad, map to `InputIntent` per tick, device glyph switch, runtime rebinding, focus loss gating | `InputIntent PollTick()`, `Rebind(action, binding)`, `OnDeviceChanged` | Missing controller falls back to keyboard/mouse; disconnect clears held inputs; no input during pause/story | Input matrix tests, synthetic intent injection (`TC-MECH-002`, `TC-A11Y-005`) |
| `SYS-02` | Mags controller | Walk/run/hop, coyote/buffer, attach carry, switch-release launch, reset hold | `Step(intent, world)`; outputs `MagsState` | Collision clamp prevents out-of-bounds; no state stuck; pause freezes | EditMode movement cases, PlayMode greybox (`TC-MECH-006`) |
| `SYS-03` | Polarity & Aura | Crimson/Azure state, switch lockout, passive 3.0 m Aura signal, Echo Sense highlight set | `Switch()`, `Current`, `AuraSignal`, `OnSwitch` | Switch blocked in Null Field or during lockout returns soft invalid; Aura always readable | Rule tests (`TC-STATE`), `TC-AI-001`, `TC-MECH-015`) |
| `SYS-04` | Grip targeter / tether | Eligibility (range 6.0 m, 120° cone, LOS), deterministic tie-break, aim bias/cycle, break grace, tether state | `ScanTargets()`, `LockTarget()`, `Release()`, `TargetChanged` | No target = soft dim + no action; target lost = 0.20 s strain then break; no auto-retarget | Target matrix tests (`TC-MECH-004/005`, `TC-SIM-003`) |
| `SYS-05` | Fixed-point magnetic solver | Force/impulse, gravity, integration, static collision sweep, body-body separation, settle, dock snap, state hash | `Step(intent)`, `Snapshot()`, `Restore()`, `Hash()` | Deterministic clamps; invalid overlap resolved by mass-weighted separation; solver never throws | Golden replays, 100-run determinism (`TC-SIM-001..007`) |
| `SYS-06` | Chain / socket / circuit graph | TrackChain/ClusterChain movement, clamps, relay charging, circuit acyclicity, socket latches, bridge activation | `GripChain()`, `Step()`, `IsActive(goalId)`, `OnLock` | Uncharged chain not grip-eligible; cycle rejected at load; clamp stops safely | Chain/bridge tests (`TC-SIM-005`, `TC-LVL-006`) |
| `SYS-07` | Soul FSM runtime | Lark, Nim & Orla, Sleeper, City Cores deterministic state machines, perches/seats, state change events | `Tick(aura, world)`, `State`, `Snapshot()`, `OnStateChanged` | Missing perch/seat config rejected by validator; blocked soul waits, no teleport; no RNG | FSM scenario tests (`TC-AI-001..006`) |
| `SYS-08` | Level runtime, goals, checkpoints | Load/validate level, tick orchestration order, goal evaluation, win/fail priority, checkpoint snapshot/restore, action/rewind counters | `Load(levelId)`, `Tick()`, `RestartCheckpoint()`, `OnWin/OnFail/OnEcho` | Invalid level rejected before `ST-PLAY`; snapshot restores last valid lantern; rewind ≤1.0 s | Level tests, replay smoke (`TC-MECH-008..011`, `TC-LVL-002`) |
| `SYS-09` | Save & progress | Versioned profile, atomic write + `.bak`, migration, Echo/pip/chapter/ending/settings/consent persistence, validation/clamps | `Load()`, `Save(reason)`, `Migrate()`, `RestoreBackup()` | On write failure retries once, then keeps last good save and raises `SCR-ERROR-01`; no partial file becomes main | Fault injection, migration tests (`TC-SAVE-001..005`) |
| `SYS-10` | Story & ending director | Story beat scheduling (before/mid/after), skip/seen flags, ending choice gating, epilogue/Replay Final Choice state | `PlayBeat(stbId)`, `OpenChoice()`, `CommitEnding(id)`, `ReplayChoice()` | Missing string key fails validator; final choice re-checked at confirm; no choice = no state change | Narrative flow tests (`TC-NAR-001..004`, `TC-UI-009`) |
| `SYS-11` | UI router & accessibility presenter | Screen/popup stack, focus/back, debounce, layout safe-area, text scale 100-150%, high contrast, reduced-motion flag, glyphs | `Push(screen)`, `Pop()`, `Focus(target)`, `ApplyAccessibility()` | Missing controller focus falls to first button; rapid input debounced; popup stack never loses parent | UI automation + manual matrix (`TC-UI-001..009`, `TC-A11Y-002`) |
| `SYS-12` | Audio director & haptics facade | `MUS`/`SFX` routing, variants, pitch ladder, quiet dip, ducking, focus handling, sound-off cues, haptics toggle | `PlaySfx(id)`, `PlayMusic(id)`, `Duck(reason)`, `OnFocusLost/Gained`, `SetHaptics` | Missing clip logs once in dev and stays silent in release; audio focus loss mutes; game never depends on audio | Audio QA + loudness meter (`TC-AUD-004..006`, `TC-A11Y-003`) |
| `SYS-13` | Analytics & consent gate | Event schema allowlist, consent state (off by default), gated queue cap 100, dedupe, offline flush, withdrawal clears queue | `Track(event)`, `SetConsent(bool)`, `Flush()`, `Withdraw()` | Before consent: zero events emitted; offline queues; processor unavailable drops oldest and keeps playable | Recorder adapter tests (`TC-ANL-001..003`) |
| `SYS-14` | Content validator, hints & replay tools | Validate `magnet-level/1`, references, circuits, hints, Echo/par proof; expose hint tiers; golden replay/seed log tooling (dev/tests) | `Validate(level)`, `GetHint(level, step, tier)`, `Replay(inputLog)` | Invalid data blocks play; hint always from validated `hintSolution`; replay tool dev-only | Package validator + Unity solver (`TC-LVL-005/006`, `TC-AUD-006`) |
| `SYS-15` | Addressables / content loader | Chapter groups, async load with cancellation, reference counting, unload, missing-content fallback | `LoadChapter(ch)`, `LoadCore()`, `UnloadChapter(ch)`, `OnLoadProgress` | Failed group load shows `SCR-ERROR-01` Retry; previous chapter unloaded; no partial play | Load/unload smoke, memory profile (`TC-PERF-003`) |
| `SYS-16` | Camera & presentation | Side-view framing, look-ahead, room bounds, optional attach zoom, shake (cap 4 px), reduced-motion suppression, blob shadows | `Follow(target)`, `FrameRoom(bounds)`, `Shake(step, ms)`, `SetReducedMotion(bool)` | Never clips playfield; shake disabled in reduced motion; camera never drives logic | Visual/reduced-motion tests (`TC-AUD-003`, `TC-A11Y-004`) |
| `SYS-17` | Error handling, logging & feature flags | Sanitized local logs (no PII/paths), friendly error mapping, safe mode display reset, local kill switches for analytics/cloud, crash-free local counters | `Report(code, context)`, `ShowError(type)`, `FeatureFlag(name)` | Analytics/cloud kill switch defaults off; error popup always offers Retry/safe fallback; release hides codes | Error tests, log scan (`TC-UI-008`, `TC-SAVE-003`) |

### 2.4 Component map (`CMP-*`)

| Component ID | Component | System | Responsibility |
|---|---|---|---|
| `CMP-01` | `InputRouter` | `SYS-01` | Device polling, intent mapping, rebinding, glyph switch |
| `CMP-02` | `MagsMotor` | `SYS-02` | Move/jump/attach/carry/launch state |
| `CMP-03` | `PolarityAura` | `SYS-03` | Polarity state, lockout, Aura signal, Echo Sense set |
| `CMP-04` | `GripTargeter` | `SYS-04` | Eligibility cone/range/LOS, tie-break, tether lock/release/break |
| `CMP-05` | `ForceSolver` | `SYS-05` | Fixed-point force/impulse math |
| `CMP-06` | `KinematicStepper` | `SYS-05` | Integration, collision sweeps, separation, settle, dock, hash |
| `CMP-07` | `ChainCircuitSolver` | `SYS-06` | TrackChain/ClusterChain, clamps, sockets, circuit charging |
| `CMP-08` | `SoulBrainFSM` | `SYS-07` | Lark/Nim/Orla/Sleeper/City Cores deterministic behaviours |
| `CMP-09` | `LevelGoalEvaluator` | `SYS-08` | Goal/gate evaluation and win/fail priority |
| `CMP-10` | `CheckpointRewind` | `SYS-08` | Snapshot capture, restore, rewind counters |
| `CMP-11` | `SaveService` | `SYS-09` | Atomic save, backup, migration, validation |
| `CMP-12` | `LevelLoaderValidator` | `SYS-08`, `SYS-14` | Level load, structural/reference/circuit validation |
| `CMP-13` | `HintService` | `SYS-14` | Free hint tiers sourced from validated hintSolution |
| `CMP-14` | `StoryDirector` | `SYS-10` | Story beat scheduling, seen/skip flags, dialogue state |
| `CMP-15` | `UIRouter` | `SYS-11` | Screen/popup stack, focus, back, debounce, layout safe-area |
| `CMP-16` | `AccessibilityPresenter` | `SYS-11` | Text scale, high contrast, colourblind palette, reduced-motion, labels/announcer |
| `CMP-17` | `AudioDirector` | `SYS-12` | SFX/MUS routing, variants, pitch ladder, ducking, focus, haptics facade |
| `CMP-18` | `AnalyticsGate` | `SYS-13` | Consent gate, schema allowlist, queue, dedupe, withdrawal |
| `CMP-19` | `EchoCollectionService` | `SYS-08`, `SYS-09` | Echo trigger, unique set, immediate save, 24/24 derivation |
| `CMP-20` | `EndingResolver` | `SYS-10` | Choice gating, ending confirmation, epilogue/Replay Final Choice state |
| `CMP-21` | `AddressablesLoader` | `SYS-15` | Chapter group load/unload, reference counts, load progress |
| `CMP-22` | `CameraPresentation` | `SYS-16` | Framing, look-ahead, attach zoom, capped shake, blob shadows |
| `CMP-23` | `ErrorDiagnostics` | `SYS-17` | Sanitized logging, error mapping, feature flags, safe mode |
| `CMP-24` | `ContentAuthoringValidator` | `SYS-14` | Editor authoring/export/validation window and canonical replay |
| `CMP-25` | `DebugCheatOverlay` (dev only) | `SYS-17` | F9 QA overlays/cheats, stripped from release |
| `CMP-26` | `LocalizationProvider` | `SYS-11` | String-table lookup, pseudo-locale, plural/number formatting, font fallback |
| `CMP-27` | `ReleaseChecklist` | `SYS-17` | Production/release checklist, policy/licence/store evidence tracker |
| `CMP-28` | `QAEvidenceHarness` | `SYS-14` | Test run logs, captures, playtest notes index, traceability evidence links |

### 2.5 Determinism plan

The full model is owned by `simulation.md`; engineering commitments:
- **Fixed-point solver:** 64-bit signed fixed-point positions/velocities at **1/1024 m** units, 120 Hz fixed tick, no floats in solver, deterministic integer sqrt/normalize, ascending numeric EntityId iteration, no `UnityEngine.Random`, no time/clock/platform branches. All goal-critical motion uses `TetherBody`, `RailBody`, `TrackChain` or `ClusterChain`; Unity Physics2D is cosmetic-only and cannot touch goals/souls/checkpoints/save.
- **Tolerance policy:** logical end state and fixed-point state hash must match exactly across runs (expected 100/100); presentation float interpolation may vary visually only. Where a fixed-point vector could differ by implementation, integer math removes it; no tolerance is accepted for goal outcomes. Position deltas measured in presentation must be ≤0.05 m.
- **Test proof required:** 100 repeated runs of `LVL-01-01` and the 3-room greybox on at least two PC classes, plus replay at 30/60/144 FPS presentation; a failure blocks content scale (`TC-SIM-006`, `TC-SIM-007`). At the time of this design package, this test is **HOLD** — not yet run.
- **Seeded randomness:** there is no gameplay RNG. Variant selection for audio uses a separate presentation-only bag seed derived from a non-gameplay counter; it never enters solver hash or outcomes.
- **Replay log (dev/tests):** store `{levelId, schemaVersion, tickIntentLog[], solverHash}` for QA bug reports; logs contain no PII and are not collected in release.

### 2.6 Error handling, logging and privacy
- All logs use a sanitized logger (`[MJ][Area][Code]`), never tokens, file paths, user names, hardware IDs or save contents. Local log file rotates at 2 MB, max 3 files, not uploaded unless the player opts into analytics and a sanitized support bundle is explicitly requested.
- User-facing errors map internal codes to plain language with Retry/safe fallback; raw codes only in dev builds.
- No secrets in the client; no network required for gameplay; analytics adapter is the only optional network path and is disabled until opt-in.

## 3. Save system

### 3.1 What is saved
`save_v1.json` (UTF-8, max 64 KB) fields:
- `schemaVersion` (int, current 1), `saveSequence` (monotonic int, conflict resolution), `lastSavedUtc` (ISO timestamp, informational only).
- `settings`: master/music/sfx volumes (0-100), haptics, fullscreen, vsync, quality preset (`Low/Medium/High`), screenShake, reducedMotion, highContrast, colorblindPalette (`Standard/Deuteranopia/Protanopia/Tritanopia`), textScale (`100/125/150`), gripMode (`Hold/Toggle`), aimAssist (`Standard/Strong/CycleOnly`), rewindHold (`0.5/0.2`), tutorialTips, assistPrompt, subtitleSize.
- `controls`: keyboard and gamepad binding overrides (action → binding id); versioned.
- `consent`: `analytics` (default false), `consentVersion`, `decidedAt` (local timestamp), `consentSource`.
- `progress`: `chapterUnlocked` (1..4), `levelsCompleted` (stable IDs), `pips` (levelId → 0..3 best), `echoesCollected` (set of `ECHO-NN`), `seenBeats` (set of STB/EPI IDs), `journalCards` (set), `tutorialComplete`, `tutorialSkipped`, `assistPromptSeen` (per-level), `endingChosen` (`none/pull/repel/balanced`), `endingsSeen` (set), `finaleCleared` (bool; enables Replay Final Choice), `lastSelectedLevel`.
- No mid-room puzzle state, no coordinates, no PII, no purchase data (none exists), no clock-based unlocks.

### 3.2 When saved
Immediate atomic save after: Echo pickup, level result, chapter unlock, ending confirm, consent change, control remap confirmation. Debounced 250 ms save after: volume sliders, accessibility toggles, gameplay options. Pause does **not** save mid-room state; Pause displays `"Progress saves at room end and Echo pickup."` App focus loss flushes any pending debounced settings save.

### 3.3 Atomic write, backup and corruption recovery
1. Serialize to memory and compute a SHA-256 checksum over canonical JSON; write `save_v1.tmp` with checksum envelope; flush and close.
2. Copy existing valid `save_v1.json` to `save_v1.bak` (if valid); replace `save_v1.json` with `save_v1.tmp` via atomic file replace; keep `.bak` until next successful save.
3. On boot: validate checksum/schema of `save_v1.json`; if invalid, try `save_v1.bak`; if backup valid, load it, rename corrupt file to `save_v1.corrupt` (max 1 kept) and notify with a soft toast `"Recovered your last safe save."`; if both invalid, show `SCR-ERROR-01` with `Load backup save` (if any), `Start fresh`, `Quit`.
4. Storage full/write failure: retry once; on second failure do not touch existing good save, keep session playable in memory, show `SCR-ERROR-01` with `Retry` / `Continue without saving this session` / `Quit`.
5. Kill-mid-write simulation: because `.tmp` is never read as main and main is replaced atomically, the old main or new main is valid; tests inject failures at every write step.

### 3.4 Versioning and migration example
- `schemaVersion` integer; migration chain `V1 -> V2 -> ...`; each migration pure and tested with fixture files.
- **Example (preview v0 → v1 launch):** preview saves stored `echoCount: int` only. `MigrateV0ToV1` maps count to `echoesCollected` using the first `n` Echo IDs in level order, adds empty `endingsSeen`, `endingsSeen`, `finaleCleared=false`, `consent.analytics=false`, keeps `pips`/`levelsCompleted`; writes new v1 file, leaves old file copy as `.bak`. After launch, a future `V1ToV2` (e.g., adding a new setting) only adds defaults and never drops Echo/pip/ending fields.
- Loader clamps `chapterUnlocked` 1..4, pips 0..3, echoes to valid unique IDs 0..24, ending enum, volumes 0..100; unknown fields ignored; unknown Echo/level IDs dropped. Save tamper cannot grant paid content (none exists) or code execution.

### 3.5 Offline, clock and cloud
- **Offline:** fully playable; local save is authoritative. No network call blocks load/save/play.
- **Clock manipulation:** no streaks, daily rewards, energy or offline earnings exist; timestamps are informational and ignored for unlocks. Changing the Windows clock has no effect on progression.
- **Reinstall:** local save is removed unless the player uses an optional platform cloud backup; store restore not applicable (no IAP). A fresh install starts a new game; no paid content is lost (everything is unlocked by play).
- **Cloud (optional):** through `ICloudSaveAdapter` (platform function); compare `saveSequence`; newer valid save wins; loser saved as `.conflict.bak`; offline continues locally and syncs on next launch. Disabled if unavailable.

### 3.6 Save tests
`TC-SAVE-001` atomic write/read; `TC-SAVE-002` Echo/level/chapter persistence; `TC-SAVE-003` corrupted main + good backup, both corrupt, storage full/read-only, kill mid-write; `TC-SAVE-004` rewind/checkpoint doesn't alter Echo/pips; `TC-SAVE-005` migration fixtures, rapid saves, clock forward/back no effect, focus-loss flush. All are **HOLD** until a build exists.

## 4. Performance budgets (`ASM`; validate in `TC-PERF-001..004`)

| Metric | Low-end PC (Iris Xe / GTX 1050, 8 GB, Low preset, 1080p) | Mid PC (GTX 1660, 16 GB, Medium, 1080p) | High PC (RTX 3060+, 16 GB, High, 1440p) | WebGL desktop / mobile | Notes |
|---|---|---|---|---|---|
| Target FPS | **60 target, never below 30** | 60 | 60 | `N/A — Windows PC only v1.0` | 30 FPS floor mandatory on low-end. |
| Frame time p99 | ≤33 ms | ≤20 ms | ≤16.7 ms | N/A | Profiler in busiest rooms (`LVL-02-06`, `LVL-04-06`). |
| Draw calls | ≤120 | ≤180 | ≤240 | N/A | SRP Batcher + sprite atlases; no dynamic 2D lights beyond 4. |
| Working memory | ≤1.8 GB | ≤2.5 GB | ≤3.5 GB | N/A | Includes 900 MB texture + 120 MB audio budget. |
| Initial download / build size | ≤1.5 GB | ≤1.5 GB | ≤1.5 GB | N/A | Verify store limits (`POL-001`); audio ≤120 MB. |
| Cold start to Main Menu | ≤6 s | ≤4 s | ≤3 s | N/A | Boot + Core load; no network wait. |
| Level load from Preview/Next | ≤2.5 s | ≤1.5 s | ≤1.0 s | N/A | Chapter art group warm; fade covers up to 250 ms without spinner. |
| Restart / rewind to control | ≤1.0 s | ≤1.0 s | ≤1.0 s | N/A | Owned by `mechanics.md` §8; `TC-MECH-010`. |
| GC allocation in gameplay | ≤0.2 KB/frame | ≤0.2 KB/frame | ≤0.2 KB/frame | N/A | Zero allocations in solver tick; pooled VFX/events. |
| Texture / audio memory | ≤900 MB / ≤120 MB | ≤1.2 GB / ≤120 MB | ≤1.5 GB / ≤120 MB | N/A | Unload previous chapter at chapter switch. |
| 30-minute soak | No leaks, stable FPS, memory growth <5% | Same | Same | N/A | Required before release; `TC-PERF-003`. |
| Battery/heat | N/A — desktop PC (laptops: `"Balanced"` power, measure heat in soak) | Same | Same | N/A | Note thermal throttling if observed. |

**Memory-warning and context loss:** PC low-memory warning logs sanitized event, unloads unused chapter assets and lowers VFX/ambient tier; WebGL context loss is `N/A — not a WebGL target`. **Quality presets:** Low reduces 2D lights to 2, disables post-processing beyond tone/gamma, uses half-rate ambient updates, caps particles 48; Medium default; High enables full 4 lights, higher particle cap 96 and 1440p-friendly texture sampling. No gameplay rule changes across presets.

## 5. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows 10 22H2 / 11 64-bit (Steam) | Windows x64 IL2CPP standalone, ZIP/depot ≤1.5 GB | 15–25 min sessions; 3–4 h full game | None — full game; no ads/IAP/retention | Keyboard+mouse, XInput/gamepad, remapping, device glyph switch | N/A — no ads | Local save in `persistentDataPath`; optional cloud adapter; focus loss auto-pause/mute; Alt-Tab, multi-monitor, exclusive/windowed fullscreen; controller hot-plug; offline full play. |
| Steam Deck / Linux / macOS / consoles / mobile | `N/A — not v1.0 targets (OQ-005)` | — | — | — | — | Re-evaluate post-launch; UI/tech/release sections must be updated first. |

**Lifecycle handling:** focus loss/minimise -> `ST-PAUSED` within 1 frame, simulation accumulator stopped, audio ducked then muted, debounced save flushed; focus regain -> audio restored, Pause remains until Resume; display resolution change -> Canvas safe-area/background bleed refresh; controller disconnect -> clear held inputs, show `"Controller disconnected — press any key"` toast; no progress loss. Fullscreen/windowed toggle applies immediately and saves setting. Multi-monitor negative coordinates are supported by windowed mode.

## 6. Build, CI, release and rollback

### 6.1 Build configuration and artifact naming
- **Profiles:** `Windows64_Dev` (Development Build, script debugging off, F9 cheat gate enabled under `DEVELOPMENT_BUILD`), `Windows64_Release` (non-development, IL2CPP, strip engine code, managed stripping Medium/High as validated, no cheat symbols).
- **Versioning:** SemVer `v<major>.<minor>.<patch>+<buildNumber>`; PlayerSettings bundleVersion `0.1.0.<buildNumber>`; artifact `magnet-jam-win64-v<semver>+<build>.zip` with `.sha256`; build metadata embedded in `BuildInfo` asset.
- **Signing:** Windows code-signing certificate handled outside repo (secret store/CI); keystore/pfx never committed; `.gitignore` excludes `*.pfx`, `*.p12`, `*.keystore`, `*.jks`.
- **Third-party notices:** `ThirdPartyNotices.txt` generated from licence register and shown in `SCR-CREDITS-01`.

### 6.2 CI pipeline
Compose with the shared `unity-publishing-pipeline` (configured for a Windows PC profile, `DEC-017`) or equivalent CI steps:
1. Checkout + Git LFS pull; verify commit/build metadata.
2. `python tools/validate_package.py` (package docs, IDs, prompt coverage, JSON level samples, traceability).
3. Unity batchmode compile + EditMode tests (`Game.Tests.EditMode`): rule table, solver golden replays, FSM, save, progression, content validator, hint provider, analytics gate.
4. PlayMode smoke (`Game.Tests.PlayMode`): Boot->Menu->Map->Preview->Gameplay->Pause->Result flow, rewind, story skip, choice, save/load, accessibility toggles, 10-case P0 regression smoke.
5. Content validation: every level data file, circuit acyclicity, hint solution, Echo/par proof, string keys (pseudo-locale), all asset IDs resolve.
6. Asset validation: Addressables build, missing reference scan, atlas/duplicate sprite check, sheet frame count, audio clip presence, no `TEMP-ASSET` in release.
7. IL2CPP `Windows64_Release` build; size check; release symbol scan (no `DEBUG_CHEATS`, no `CheatMenu`, no `F9` handler); launch smoke on CI runner (headless or windowed) for 5 minutes.
8. Upload artifact + SHA-256 + test/log evidence; deploy to Steam beta branch via release owner; rollback via previous Steam depot build.
- **CI gates:** fail on compile error, any P0 test failure, package validator error, missing asset/level validation, size >1.5 GB, release symbol scan hit, crash on launch smoke. Warnings triaged but not blocking unless P0/P1.

### 6.3 Release and rollback
- **Staged rollout:** internal -> closed beta (5–8 testers) -> Steam demo optional/cut list -> launch. No live-ops or remote content service; chapter content ships in build; rollback = previous depot build via Steam partner tools. Local save schema is forward-compatible; rolling back a build with newer save schema triggers migration refusal? Policy: keep save schema v1 across launch; if future schema v2 shipped, keep v1 reader compatibility for at least one update.
- **Kill switches (local/feature flags):** analytics adapter (default off until consent; remote kill switch optional), cloud save adapter, experimental camera/VFX options; no gameplay features are ad- or purchase-gated. A content bug hotfix ships via new build; rollback restores previous build.
- **Post-launch 90-day plan:** owned by `release-legal.md` §4.

### 6.4 Debug / cheat menu and release strip list
- **Access:** `F9` toggles `CheatOverlay` only when `DEVELOPMENT_BUILD` or `UNITY_EDITOR` and `DEBUG_CHEATS` is defined; separate `DebugCheatGate` assembly/file excluded from release; no tilde console, no remote commands, no shipped cheat codes.
- **Cheats (dev only):** noclip/god (ignore void/arc), jump to level (`LVL-` selector), unlock all chapters, grant all Echoes / clear Echoes, set polarity Crimson/Azure, force win / force rewind, teleport to checkpoint, teleport to target entity, freeze solver, time scale 0.25-2.0, show target cone/LOS/force vectors/chain s/state hash, record/playback input log, open any screen (`SCR-*`), trigger ending (`EPI-*`), simulate save corruption/storage failure.
- **Release strip list:** `CheatOverlay`, `DebugHud`, `DebugCheatGate`, `SolverInspector`, `StateHashWidget`, `InputReplayRecorder` UI, `Level Authoring Window`, `Canonical Replay Window`, test-only cheat input map, all `#if DEBUG_CHEATS` blocks, raw error codes in UI, verbose stack traces. CI release symbol scan + manual check (`TC-REL-002`) confirms absence. No cheats are exposed to players (single-player premium, no leaderboards).

## 7. Coding standards and hygiene

- **Namespaces:** `MagnetJam.Domain`, `MagnetJam.Application`, `MagnetJam.Infrastructure`, `MagnetJam.Presentation`, `MagnetJam.Content`, `MagnetJam.EditorTools`, `MagnetJam.Tests.*`.
- **Style:** C# conventions (PascalCase types/methods, camelCase locals, `_camelCase` private fields or auto-properties), file-scoped namespaces where supported, nullable reference annotations enabled in new assemblies at bootstrap, no regions, no magic numbers in solver (all constants in `TuningConfig` ScriptableObject/domain const with `ASM` references), no unused assets/scripts, no commented-out code, one short comment only where a non-obvious invariant matters.
- **Hot-path rules:** no LINQ, no `foreach` over interfaces allocating, no string formatting, no `GetComponent` in tick, no `FindObjectOfType`, no coroutines per body; preallocate and pool. Events unsubscribed in `OnDisable`/`OnDestroy`.
- **Errors/logging:** domain returns result/error codes, never throws for player-recoverable states; infrastructure catches IO/platform exceptions at boundary and maps to `SCR-ERROR-01`; no PII in logs; log levels `Dev/Info/Warn/Error` with release Info+ only.
- **Data-driven content:** stable IDs; no display names as keys; constants exposed only where designers tune; validators on import and at build; ScriptableObjects validated before Addressables build.
- **Git workflow:** `main` protected; feature branches `feat/<short>`, `fix/<short>`; conventional commits; PR with checklist (tests, content validation, performance note, accessibility impact, ethics impact); no direct commits of secrets/keys; Git LFS rules in `.gitattributes`; architecture decisions recorded in `registers/decision-log.md`.
- **Third-party list (versions pinned at bootstrap; verify licences in licence register):** Unity 6 LTS + URP, Input System, TextMeshPro/UGUI, Localization, Addressables, Test Framework, Newtonsoft Json (MIT), Burst/Collections only if Unity dependencies require (not planned directly). No ad SDK, analytics SDK, IAP SDK, notification SDK or network backend in client. Python 3.10+ stdlib only for package tools (no pip install). Fonts OFL 1.1.
- **Prohibited:** vendor names in docs/code where not required; hard-coded text strings in scenes; PII collection; runtime code generation/eval; hidden network calls; auto-update outside platform store; cheat features in release.

## 8. Technical acceptance criteria

- [x] Unity version policy, render pipeline, packages, scripting backend and reproducible build steps recorded (`§1`, `§6`).
- [x] Every system has responsibilities, interface/events, failure/offline behaviour and test hooks (`§2.3`, `SYS-01..17`).
- [x] Optional services (analytics, cloud) sit behind interfaces, work offline, fail gracefully; core gameplay never depends on them (`§2.3`, `§3.5`).
- [x] Save is atomic with backup, version number and migration; clock manipulation has no effect (`§3`).
- [x] Physics determinism approach is honest and testable (`§2.4`, `simulation.md` §11); no cross-device float claim.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size, GC and 30-minute soak (`§4`).
- [x] Platform adaptation table covers the Windows PC target; policy entries exist (`POL-001..016`).
- [x] Debug/cheat menu listed and proof strip defined (`§6.4`); actual strip verified in CI at build time (pending build).
- [x] Multiplayer/network: `N/A — single-player offline game; not requested`; no networking designed.
- [ ] Build, tests, determinism, performance, soak, save fault injection and symbol strip executed on a real player — **HOLD** until build exists (`OQ-012`, `TC-SAVE-*`, `TC-PERF-*`, `TC-REL-002`).

**Compliance note:** analytics and cloud are opt-in/optional and gated; no PII, no vendor lock-in, no secrets in client. Save privacy is minimal (no personal data). No ad/IAP/notification SDKs exist in the baseline. All version numbers marked "pinned at bootstrap" are assumptions to verify before build (`OQ-002`), not claims.

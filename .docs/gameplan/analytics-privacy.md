# Analytics and Privacy — Magnet Jam: The Invisible Kingdom

Owning module: `analytics-and-privacy.md`. Analytics are **optional, opt-in, PII-free, vendor-abstract and disabled by default** (`ASM-015`, `OQ-010`). The game is fully playable offline with analytics declined. No ad personalisation, advertising ID, account, location, contacts, camera, microphone, free text or cross-site tracking exists. No vendor or SDK is named anywhere.

## 1. Principles and privacy

- **Question-first collection:** each event answers a stated design question (Did the player understand the room? Where do they rewind or quit? Is the third ending earned fairly? Is the build healthy?). No event is collected "just in case".
- **No PII:** no name, email, account ID, IP address (not stored by the game; any transport processor's connection metadata is covered by the processor contract and `OQ-010`), precise location, contacts, photos, microphone, camera, advertising ID, device serial, hardware fingerprint or free-text content. Events use a random local `profile_id` (UUID v4 generated on first launch, reset with save/delete) and a per-session `session_id`; these are pseudonymous technical identifiers, never linked to a person.
- **Consent is real:** analytics default is **off**. `SCR-CONSENT-01` presents equal-prominence `Turn on analytics` and `Keep analytics off`, with initial focus on **Keep analytics off**. Rejecting or withdrawing keeps every feature and takes effect immediately. `ANL-023`/`ANL-024` consent events are stored **locally only** and never transmitted when analytics is off (legal audit trail); once analytics is on, `ANL-024` may also be sent. No other event is queued or sent before opt-in.
- **Withdrawal:** Settings > Privacy > turn off immediately stops capture and transmission and deletes any unsent queue. Data already sent is subject to the retention period; deletion/support path in privacy policy and `release-legal.md` §5.
- **Child protection:** the game targets 9+; no age/account is requested, no behavioural advertising exists, analytics is off by default. If a child enables analytics, only the minimal pseudonymous gameplay events in §2 are collected; no targeted content, social features or profiling.
- **Offline queue:** cap **100** events (FIFO); when full, drop the oldest non-critical events (performance samples first, then low-priority funnel repeats); each event has a dedupe key; timestamps use monotonic session counter plus UTC; retry with exponential backoff (5 s, 20 s, 60 s, max 5 attempts then drop oldest); no capture when storage is full (local flag). Gameplay never waits on network; flush runs on idle/main menu only.
- **Event names:** `snake_case`, versioned `v1`, stable; routed through `IAnalyticsAdapter` (`SYS-13`) with a schema allowlist; unknown events/params are rejected in dev and dropped in release. No vendor-specific code in gameplay.
- **Logs:** sanitized local logs only; no PII, tokens, full file paths; error events include sanitized error code/area/build/device class only.
- **Warning-sign rule:** if a KPI warning threshold is crossed, **fix the design** (room, tutorial, clarity, hint, performance, accessibility). Never respond by adding pressure, timers, ads, purchases, notifications or grind.

## 2. Event schema (`ANL-001..ANL-038`)

Consent categories: **Analytics** = gated by opt-in; **Technical** = gated by opt-in in this design (stays local-only if declined); **Necessary-local** = stored locally for consent audit, never transmitted while analytics is off. Offline allowed = queued when opted in.

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | Application start | `build:string req`, `platform:string req`, `session_id:string req` | Analytics | Yes | `app_open:{session_id}` | Session volume and version adoption. |
| `ANL-002` | `first_open` | 1 | First launch with no save | `profile_id:string req`, `build:string req` | Analytics | Yes | `first_open:{profile_id}` | Onboarding funnel start. |
| `ANL-003` | `session_start` | 1 | New session after boot | `session_id:string req`, `source:enum(app_icon,steam,return) req` | Analytics | Yes | `session_start:{session_id}` | Session count and return rate. |
| `ANL-004` | `session_end` | 1 | Session closes/returns to menu-collection end | `session_id:string req`, `reason:enum(level_complete,session_goal,user_quit,app_backgrounded,error) req`, `duration_bucket:enum(<5m,5-15m,15-30m,30-60m,>60m) req` | Analytics | Yes | `session_end:{session_id}:{reason}` | Session length, stopping points; detect overly long/frustrating sessions. |
| `ANL-005` | `tutorial_step` | 1 | Tutorial prompt shown/advanced | `level_id:string req`, `step_id:string req`, `prompt_id:string req`, `device:enum(kbm,gamepad) req` | Analytics | Yes | `tutorial_step:{session_id}:{level_id}:{step_id}` | Tutorial drop-off and clarity. |
| `ANL-006` | `tutorial_complete` | 1 | Tutorial flag set (finish or skip) | `level_id:string req`, `minutes_bucket:enum(<1m,1-2m,2-4m,>4m) req` | Analytics | Yes | `tutorial_complete:{profile_id}:{level_id}` | Onboarding completion rate. |
| `ANL-007` | `tutorial_skip` | 1 | Player skips tutorial | `level_id:string req`, `step_id:string req` | Analytics | Yes | `tutorial_skip:{session_id}:{level_id}:{step_id}` | Whether tips are too slow/confusing. |
| `ANL-008` | `level_preview_open` | 1 | Room Preview opens | `level_id:string req`, `chapter:string req`, `echo_owned:bool req`, `best_pips:int req`, `source:enum(map,next) req` | Analytics | Yes | `level_preview_open:{session_id}:{level_id}:{seq}` | Level funnel and replay intent. |
| `ANL-009` | `level_start` | 1 | First playable tick after story-before | `level_id:string req`, `chapter:string req`, `attempt_index:int req`, `echo_owned:bool req` | Analytics | Yes | `level_start:{session_id}:{level_id}:{attempt_index}:{seq}` | Level attempts, entry-to-win funnel. |
| `ANL-010` | `level_win` | 1 | Result accepted/entered | `level_id:string req`, `actions:int req`, `par:int req`, `rewinds:int req`, `echo_collected:bool req`, `pips:int(1-3) req`, `first_clear:bool req`, `hint_tier_used:enum(none,nudge,next,show) req`, `duration_bucket:enum(<2m,2-5m,5-8m,8-12m,>12m) req` | Analytics | Yes | `level_win:{profile_id}:{level_id}:{first_clear}` | Difficulty curve, pip fairness, hint reliance. |
| `ANL-011` | `level_fail` | 1 | Void/Arc rewind trigger | `level_id:string req`, `reason:enum(void,arc) req`, `attempts:int req`, `rewinds:int req` | Analytics | Yes | `level_fail:{session_id}:{level_id}:{seq}` | Frustration/fairness; hazard readability. |
| `ANL-012` | `level_quit` | 1 | Leave mid-room via Pause/Map/quit | `level_id:string req`, `goals_ratio_bucket:enum(0,1-49,50-99,100) req`, `reason:enum(map,menu,quit) req` | Analytics | Yes | `level_quit:{session_id}:{level_id}:{seq}` | Drop-off points; level length/quit analysis. |
| `ANL-013` | `checkpoint_rewind` | 1 | Manual reset confirmed | `level_id:string req`, `rewinds:int req`, `goals_ratio_bucket:enum(0,1-49,50-99) req` | Analytics | Yes | `checkpoint_rewind:{session_id}:{level_id}:{seq}` | Confusion vs. experiment; assist timing. |
| `ANL-014` | `hint_open` | 1 | Hint panel opens | `level_id:string req`, `source:enum(gameplay,pause,assist) req`, `step_index:int req` | Analytics | Yes | `hint_open:{session_id}:{level_id}:{step_index}:{seq}` | Where hints are needed and whether free assist works. |
| `ANL-015` | `hint_step_shown` | 1 | Hint tier content shown | `level_id:string req`, `step_index:int req`, `tier:enum(nudge,next,show) req` | Analytics | Yes | `hint_step_shown:{session_id}:{level_id}:{step_index}:{tier}` | Which hint tiers are sufficient; clarity tuning. |
| `ANL-016` | `echo_collect` | 1 | Echo pickup | `echo_id:string req`, `level_id:string req`, `total_echoes:int req`, `first_time:bool req` | Analytics | Yes | `echo_collect:{profile_id}:{echo_id}` | Echo visibility/discoverability, third-ending fairness. |
| `ANL-017` | `level_pip_result` | 1 | Result pips evaluated | `level_id:string req`, `pips:int(1-3) req`, `category:enum(complete,echo,par,clean) req` | Analytics | Yes | `level_pip_result:{profile_id}:{level_id}:{pips}` | Optional mastery calibration (par fairness). |
| `ANL-018` | `story_beat_shown` | 1 | Story beat overlay opens | `beat_id:string req`, `level_id:string req`, `slot:enum(before,mid,after,ending) req` | Analytics | Yes | `story_beat_shown:{session_id}:{beat_id}` | Story pacing/engagement; skip correlation. |
| `ANL-019` | `story_beat_skipped` | 1 | Skip used | `beat_id:string req`, `line_index:int req` | Analytics | Yes | `story_beat_skipped:{session_id}:{beat_id}` | Story length/clarity tuning (never punish skipping). |
| `ANL-020` | `pause_open` | 1 | Pause opens | `level_id:string req`, `reason:enum(user,focus_loss) req` | Analytics | Yes | `pause_open:{session_id}:{level_id}:{seq}` | Interruptions, focus-loss rate. |
| `ANL-021` | `settings_changed` | 1 | Setting changed | `setting_key:string req`, `value_bucket:string req` | Analytics | Yes | `settings_changed:{session_id}:{setting_key}:{seq}` | Usability; volume/quality distributions; no sensitive raw values. |
| `ANL-022` | `accessibility_changed` | 1 | Accessibility option changed | `feature:enum(reduced_motion,high_contrast,colorblind,text_scale,haptics,grip_mode,aim_assist,rewind_hold,echo_sense_mode) req`, `value_bucket:string req` | Analytics | Yes | `accessibility_changed:{session_id}:{feature}:{seq}` | Discoverability/use of accessibility; never used to gate content. |
| `ANL-023` | `consent_shown` | 1 | Consent screen shown | `source:enum(menu_footer,settings) req`, `analytics_state:bool req` | Necessary-local | No | `consent_shown:{session_id}:{seq}` | Count consent exposures locally; sent only if consent already on. |
| `ANL-024` | `consent_changed` | 1 | Consent accepted/withdrawn | `analytics_on:bool req`, `source:enum(menu_footer,settings) req`, `consent_version:int req` | Necessary-local | No | `consent_changed:{profile_id}:{seq}` | Legal audit locally; queued/sent only when turning on or already on; immediate stop on off. |
| `ANL-025` | `choice_screen_open` | 1 | Final choice screen opens | `echo_count:int req`, `balanced_unlocked:bool req`, `endings_seen_count:int req` | Analytics | Yes | `choice_screen_open:{session_id}:{seq}` | Third-ending reachability and choice funnel. |
| `ANL-026` | `ending_chosen` | 1 | Ending confirmation | `ending_id:enum(pull,repel,balanced) req`, `echo_count:int req`, `balanced_unlocked:bool req`, `replay:bool req` | Analytics | Yes | `ending_chosen:{profile_id}:{ending_id}:{replay}:{seq}` | Ending distribution, fairness of third option. |
| `ANL-027` | `epilogue_viewed` | 1 | Ending screen appears | `ending_id:enum(pull,repel,balanced) req`, `echo_count:int req`, `total_time_bucket:enum(<1h,1-2h,2-3h,3-4h,>4h) req` | Analytics | Yes | `epilogue_viewed:{session_id}:{ending_id}:{seq}` | Completion and closure experience. |
| `ANL-028` | `chapter_unlock` | 1 | Chapter unlocked at result | `chapter:string req`, `level_id:string req`, `echo_count:int req` | Analytics | Yes | `chapter_unlock:{profile_id}:{chapter}` | Chapter funnel. |
| `ANL-029` | `journal_open` | 1 | Journal opens | `source:enum(menu,map,pause,result,ending) req`, `tab:enum(echoes,story,cast,endings,world) req`, `echo_count:int req`, `story_seen_count:int req` | Analytics | Yes | `journal_open:{session_id}:{tab}:{seq}` | Collection/story engagement. |
| `ANL-030` | `save_error` | 1 | Save error popup | `error_type:enum(write_failed,storage_full,corrupt_main,bak_used) req`, `action_taken:enum(retry,load_backup,continue_without_saving,quit,reset_display) req` | Technical | Yes | `save_error:{session_id}:{seq}` | Save health; trust risk. |
| `ANL-031` | `error_logged` | 1 | Sanitized error boundary | `error_code:string req`, `area:enum(save,content,audio,input,ui,platform) req`, `build:string req`, `device_class:enum(low,mid,high) req` | Technical | Yes | `error_logged:{session_id}:{error_code}:{seq}` | Technical health; no stack/PII/paths. |
| `ANL-032` | `performance_sample` | 1 | Every 5 minutes in gameplay | `fps_bucket:enum(<30,30-45,45-59,60+) req`, `frame_time_p99_bucket:string req`, `memory_mb_bucket:string req`, `level_id:string req` | Technical | Yes | `performance_sample:{session_id}:{sample_index}` | Low-end performance monitoring; not a per-frame event. |
| `ANL-033` | `app_backgrounded` | 1 | Window loses focus/minimises | `screen:enum(menu,map,preview,gameplay,pause,story,result,choice,ending) req`, `in_gameplay:bool req` | Analytics | Yes | `app_backgrounded:{session_id}:{seq}` | Focus-loss frequency; pause reliability. |
| `ANL-034` | `app_resumed` | 1 | Window regains focus | `screen:string req`, `paused_duration_bucket:enum(<30s,30s-5m,5-30m,>30m) req` | Analytics | Yes | `app_resumed:{session_id}:{seq}` | Interruption behavior; no re-engagement targeting. |
| `ANL-035` | `final_choice_back` | 1 | Player leaves choice screen | `echo_count:int req`, `balanced_unlocked:bool req` | Analytics | Yes | `final_choice_back:{session_id}:{seq}` | Choice anxiety/clarity; never treated as failure. |
| `ANL-036` | `postgame_cleanup_open` | 1 | Post-game Map opened for Echo cleanup | `echo_count:int req`, `endings_seen_count:int req` | Analytics | Yes | `postgame_cleanup_open:{profile_id}:{seq}` | Echo cleanup and third-ending recovery. |
| `ANL-037` | `credits_open` | 1 | Credits screen opens | `source:enum(settings,endings) req` | Analytics | Yes | `credits_open:{session_id}:{seq}` | Credits/licence visibility. |
| `ANL-038` | `menu_action` | 1 | Main menu action selected | `action:enum(continue,new_game,journal,settings,quit,consent) req`, `has_save:bool req` | Analytics | Yes | `menu_action:{session_id}:{seq}` | Menu/usability funnel. |

**Event rules:** every event is fired through `SYS-13` only after consent (except local-necessary `ANL-023/024`); parameters are typed and allowlisted; no free-text fields; dedupe keys prevent double-fire on retries/restarts; events never contain save contents or personal data; `session_end` is emitted once per session (on quit/menu-collection end/backgrounding threshold 30 s; if resumed within 30 s, the session continues and no duplicate end is sent). Local necessary consent events are stored in a tiny local audit file (not uploaded) and purged on profile deletion.

## 3. Funnels and healthy-engagement KPIs

All targets are `ASM` hypotheses to validate with opt-in data and playtests; none is a promise of retention or revenue.

| KPI ID | KPI | Formula | Segment / window | Target range (`ASM`) | Why it matters / decision |
|---|---|---|---|---|---|
| `KPI-01` | Tutorial completion | `tutorial_complete / first_open` (or first `level_start` cohort) | New profiles, first session | ≥85% complete or skip-to-play without drop-off | Confusing onboarding -> simplify prompts/steps. |
| `KPI-02` | First room completion | `level_win{level=LVL-01-01,first_clear}` / `level_start{LVL-01-01}` | New profiles, day 1 | ≥90% | Core loop comprehension and first-minute fun. |
| `KPI-03` | Chapter 1 completion | `level_win{LVL-01-06,first_clear}` / `first_open` | New profiles, first 7 days | 60–80% | Hook/story/engine retention within a session. |
| `KPI-04` | Full-game completion | `level_win{LVL-04-06,first_clear}` / `first_open` | Profiles, first 30 days | 35–55% | Premium narrative completion and value; low = pacing/length issue. |
| `KPI-05` | Chapter funnel drop-off | `level_quit` + no later `level_start` per level / `level_start` per level | Per level, 7 days | Median level drop-off <12%; warning >20% above chapter median | Identify confusing/long/unfair rooms; tune level, not pressure. |
| `KPI-06` | Attempts per win | Mean `level_start` per first `level_win` per level | Per level, 7 days | Median 1.2–1.8; warning >2.5 on non-Expert or >3.5 on Expert | Fairness and hint clarity. |
| `KPI-07` | Rewinds per win | Mean `level_fail` + `checkpoint_rewind` per `level_win` | Per level, 7 days | Median ≤2; warning >4 | Hazard/controls/solution clarity. |
| `KPI-08` | Hint usage | `hint_open` / `level_start` per level | Per level, 7 days | 15–45%; warning >65% or <3% | Clarity vs. hint prominence; never penalize. |
| `KPI-09` | Echo discovery | `echo_collect{first_time}` / `level_win` per level | Per level, 7 days | 55–80%; third-ending unlock 20–40% | Optional exploration appeal; warning <35% (<40% if hidden too well). |
| `KPI-10` | Third pip (perfect) rate | `level_pip_result{pips=3}` / `level_win` | Per level, 7 days | 15–40% (Expert 10–30%) | Par fairness; warning <5% (too tight) or >70% (too loose). |
| `KPI-11` | Session length distribution | Bucketed `session_end.duration_bucket` | All sessions | Median 15–30 min; peak 15–30; >60 min share <15% | Natural stopping points; long-session warning if enjoyment/fairness drops. |
| `KPI-12` | Levels per session | `level_win` count per session | All sessions | Median 2–4 | Pacing; too few = friction, too many = overlong rooms. |
| `KPI-13` | Day-1 / Day-7 / Day-30 return (voluntary) | Profiles with `session_start` on day N / profiles with day-0 session | Opt-in cohort, 30 days | D1 25–40%, D7 12–25%, D30 5–15% (validate in playtest; no pressure features) | Organic affection, not streak pressure. If low, improve room quality/clarity, not notifications. |
| `KPI-14` | Thank You Test (playtest) | % testers answering "glad I played and spent" yes | Round 2, 5–8 testers | ≥80% yes | Core ethical satisfaction. |
| `KPI-15` | Perceived fairness (playtest) | Median 1–5 | Round 1/2 | ≥4 | Fairness; failures trigger design fixes. |
| `KPI-16` | Accessibility option adoption | `accessibility_changed` users / active profiles | 30 days | 8–25% (discoverability check, not a target to maximize) | Ensure settings are findable; warning <3% suggests buried UI. |
| `KPI-17` | Crash-free sessions | (sessions without crash) / sessions | 30 days | ≥99.5% | Technical quality gate. |
| `KPI-18` | Save error rate | `save_error` / sessions | 30 days | <0.5% | Player trust; any data loss is P0 regardless. |
| `KPI-19` | Performance budget compliance | % `performance_sample` with fps_bucket >=30 and memory under budget | Per device class, 30 days | ≥95% low-end samples ≥30 FPS | Performance/soak evidence. |
| `KPI-20` | Analytics queue health | dropped events / queued events | 30 days | <1% | Offline queue and flush reliability. |

**Healthy engagement warning signs (from `modules/retention.md`):** long sessions with falling enjoyment/fairness ratings; rage-quit spikes/uninstalls after a specific room; reviews mentioning "unfair", "greedy", "ads everywhere" (no ads exist — investigate misattribution/bugs), "confusing"; players saying they felt compelled or guilty; hint usage near 100% in a room. **Response:** design/content fix, never added pressure or monetisation.

## 4. Decision rules and warning thresholds

| KPI | Warning threshold (`ASM`) | Likely cause | Design action | Owner | Review cadence |
|---|---|---|---|---|---|
| `KPI-01` Tutorial completion | <75% | Too many prompts; text too long; control confusion | Shorten prompts, merge steps, improve glyphs, add practice | Game designer | Weekly during beta |
| `KPI-02` First room completion | <80% | Target/portal unclear; grab rule not understood | Inspect video/notes; simplify `LVL-01-01`; enlarge hints | Designer/UX | Weekly |
| `KPI-05` Level drop-off | >20% above chapter median | Room too long, confusing layout, unfair hazards | Review duration/rewinds/hint timing; simplify or split room; retest | Level designer | Weekly |
| `KPI-06` Attempts per win | >2.5 (non-Expert) or >3.5 (Expert) | Unclear goal, harsh timing, unclear polarity | Adjust par/timing/layout; add visual cue; re-run Round 2 | Level designer | Weekly |
| `KPI-07` Rewinds per win | >4 | Hazard timing, controls, unfair fall | Review capture; tune coyote/attach tolerance; add safe practice or checkpoint | Designer/tech | Weekly |
| `KPI-08` Hint usage | >65% in a room | Clarity issue or goal not understood | Rewrite room goal, improve Echo Sense, fix hint tiers | Designer | Weekly |
| `KPI-09` Echo discovery | <40% | Echo hidden without a fair visual cue | Add visual thread/landmark; show Echo Sense reach; do not paywall | Level designer | Bi-weekly |
| `KPI-10` Third pip rate | <5% or >70% | Par too tight/loose | Recompute canonical actions; adjust par grace; never sell pips | Level designer | Bi-weekly |
| `KPI-11` Session length | >60 min share ≥25% or median >40 min | Rooms too long; stopping points unclear | Check room duration; strengthen result closure; no timers | Designer | Bi-weekly |
| `KPI-15` Fairness | Median <4/5 | Unfair room/targeting/controls | Fix by room; retest with new testers | Designer/QA | Each playtest |
| `KPI-17` Crash-free | <99.5% | Engine/runtime defect | Hotfix; block release if crash on core flow | Tech lead | Daily during beta |
| `KPI-18` Save error | ≥0.5% or any data loss | IO/atomic write defect | P0 hotfix; verify backup recovery; pause analytics | Tech lead | Daily |
| `KPI-19` Perf compliance | <95% ≥30 FPS low-end | VFX/particles/lights memory | Lower Low preset caps, pooling, unload assets; profile | Tech lead | Each build |

## 5. Technical health, experimentation and safeguards

- **Technical health tracked:** crash-free sessions, startup time bucket, level load time, frame-rate bucket, memory-warning events, save failures, analytics queue drops, offline flush failures, controller disconnect frequency. Logs are sanitized; no PII/tokens/paths.
- **Feature flags / kill switches:** local config flags for `analytics_enabled` (default off until consent), `cloud_save_enabled` (default on if platform supports; failure falls back local), `experimental_camera` (off), `low_spec_auto_tier` (on); remote kill switch only for analytics adapter (if any remote config is ever added, default off and consent-gated). Gameplay content is local; no remote difficulty or offer flags.
- **Experiments:** only presentation, tutorial wording/flow, hint presentation, reward feedback calibration and accessibility defaults may be A/B tested, **after** consent and with review. **Never** test manipulative pressure, pay-to-win (none), hidden costs, fake scarcity, near-miss deception, streak pressure or difficulty spikes. Each experiment pre-states hypothesis, primary metric, guardrail metrics (fairness, drop-off, Thank You Test, crash/save rates), sample-size rationale and rollback trigger (e.g., any guardrail decline >2 percentage points or any P0). Results recorded in Decision Log; no experiment ships without a rollback path.
- **No ad health tracking:** no ads exist; ad funnel KPIs `N/A — no ads (DEC-010)`. **No purchase funnel:** no IAP; purchase KPIs `N/A — no IAP`.
- **Data retention and rights:** if analytics is enabled, raw events kept **90 days** then deleted/aggregated; aggregate reports kept up to 24 months without identifiers; `profile_id` reset with save deletion; in-game `"What we collect"` notice plus privacy policy link/summary; deletion/support contact in privacy policy; withdrawal stops future collection and clears queue. Retention periods finalised with processor in `OQ-010`/`OQ-011`.
- **International/regional:** GDPR/UK GDPR/CCPA/CPRA/COPPA/GDPR-K review required before enabling analytics; processor DPA and transfer mechanism must be in place; no analytics in regions where legal review says not to launch it. `OQ-010`.
- **Child-directed mode:** no age field is collected; if product is configured as child-directed (age rating E/PEGI 3 + legal decision), analytics defaults off and cannot be turned on without guardian/age-appropriate process; no behavioural advertising or remarketing; no social/external links/purchases. `OQ-003`.

## 6. Acceptance criteria

- [x] Event schema covers required tracking with version, parameters, consent category, offline rule, dedupe key and purpose (`ANL-001..038`).
- [x] No event fires before required consent; reject equals accept; withdrawal stops events and clears queue (`§1`, `REQ-032`).
- [x] Events are `snake_case`, versioned and routed through an abstract wrapper (`SYS-13`).
- [x] Funnels and KPIs have formulas, targets marked `ASM` and decision rules (`§3`–`§4`).
- [x] Technical health events and log sanitization are specified (`§5`, `ANL-030..032`).
- [x] Experiments have guardrails and rollback; no manipulative tests (`§5`).
- [x] Warning-sign rule is explicit: fix the design, not pressure/ads (`§1`, `§4`).
- [x] No ad or IAP funnels exist (`N/A — no ads, no IAP`).
- [ ] Consent gate, event schema, queue cap and withdrawal are verified in a build — **HOLD** (`TC-ANL-001..003`).
- [ ] Privacy policy, processor, retention and regional review signed off — pending `OQ-010`, `OQ-011`.

**Compliance note:** analytics are a tool for making the game fairer and clearer, not for extracting attention or money. No PII, no ads, no purchases, no notifications, no dark-pattern experiments. Declining consent leaves the entire game intact, including the third ending and all accessibility features.

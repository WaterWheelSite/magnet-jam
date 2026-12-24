"""Visual, font and store asset specification for Magnet Jam."""

ASSETS = []

UI_PAL = "Palette: deep indigo #0B1020, sky #14213D, surface low #1D2B4F, surface mid #263A66, surface high #324B80, brass #E7B24A, pale gold #FFE9A8, azure #35C8FF, crimson #FF5A4E, ink #050916, primary text #F4F7FF, focus #FFE27A."
UNIVERSAL_AVOID = "No baked UI text (TMP renders text), no photorealism, no horror/gore, no gambling or slot imagery, no coins/cash, no existing IP or lookalike characters, no logos/watermarks/signatures, no extra limbs, no cropped subject, no off-palette colours, no full-screen white flash, no 3D scene perspective or camera lens."

def add(id, name, category, purpose, representation, fmt, size, pivot, imp, variants, base_prompt, palette, used_in, acceptance, avoid=UNIVERSAL_AVOID, slicing="N/A — single sprite", sorting="Per screens-and-ui.md §10", composition="Centred single subject, full silhouette inside 88% safe area, transparent background", licence="NEW — project-owned (WaterWheelSite/magnet-jam)", source="NEW — generated/commissioned for Magnet Jam"):
    # variants: list of (suffix_or_None, descriptor)
    ASSETS.append(dict(id=id, name=name, category=category, purpose=purpose, representation=representation, format=fmt,
                       size=size, pivot=pivot, import_settings=imp, variants=variants, base_prompt=base_prompt,
                       palette=palette, used_in=used_in, acceptance=acceptance, avoid=avoid, slicing=slicing,
                       sorting=sorting, composition=composition, licence=licence, source=source, dimension="2.5D"))

# ---------------------------------------------------------------- Branding (4)
add("AST-BRAND-001","Magnet Jam app icon","Branding","Windows/Steam app icon and shortcut","ui","PNG","1024x1024 px, opaque square","centre","sRGB, PNG-32 opaque, no mipmaps, icon import 1024, downsample to 256/128/64/48/32",
    [(None,"single icon")],
    "App icon: Mags's round head peeking over a rounded brass horseshoe magnet, half Crimson #FF5A4E and half Azure #35C8FF split by a curved brass seam, two bright eye-lights and a tiny antenna spark, set in a rounded-square deep indigo #0B1020 tile with subtle concentric Lattice thread rings and soft gold glow; no lettering.",
    UI_PAL,"Windows app icon, Steam client, STORE-06..13","Reads clearly at 32 px; + and − halves distinguishable by shape and colour; no text; rounded square fills 100% with safe 8% margin; edges crisp.")
add("AST-BRAND-002","Logo lockup — Magnet Jam: The Invisible Kingdom","Branding","Title logo on splash, menu, store, credits","ui","PNG","1280x480 px, transparent PNG","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, no atlas",
    [(None,"single wordmark lockup")],
    "Brand logo lockup: chunky rounded storybook lettering 'MAGNET JAM' in pale gold #FFE9A8 with brass #E7B24A bevel, dark ink #050916 outline and soft shadow, a small rounded horseshoe magnet with red/blue poles tucked into the 'J', subtitle 'THE INVISIBLE KINGDOM' in smaller Atkinson-like clean caps in #F4F7FF; text is the approved brand wordmark (the only text-bearing visual asset).",
    UI_PAL,"SCR-BOOT-01, SCR-MENU-01, STORE-01..05, STORE-13","Exact spelling 'MAGNET JAM' and 'THE INVISIBLE KINGDOM'; legible at 560 px wide; transparent corners; brass bevel + ink outline + soft shadow present.")
add("AST-BRAND-003","Splash key illustration","Branding","Boot/splash background art","ui","PNG","1920x1080 px, opaque PNG","centre","sRGB, PNG-32, bilinear, no mipmaps, background no atlas",
    [(None,"single splash illustration")],
    "Splash illustration: tiny Mags standing on a rounded brass foundry catwalk at lower third, looking up at a vast floating sky-city of brass islands threaded by glowing red and blue Lattice filaments under a dusk indigo sky, soft lantern glow, cloud sea below, no text, warm and hopeful storybook mood, huge sense of scale with Mags still readable at 96 px.",
    UI_PAL,"SCR-BOOT-01","Mags silhouette readable at 96 px; palette matches tokens; no text; 16:9 safe composition; no letterboxing; no watermark.")
add("AST-BRAND-004","Title key art","Branding","Key art for store/press, composited behind logo separately","ui","PNG","2560x1440 px, opaque PNG","centre","sRGB, PNG-32, bilinear, mipmaps optional, no atlas",
    [(None,"single key art illustration")],
    "Title key art: Mags in the foreground on a floating brass gear, one hand pulling a smiling shy Lark close with a warm Azure tether while the other hand repels a huge rounded metal counterweight toward a broken bridge, with Nim and Orla seated on small floating seats behind, Rivet pointing from a lantern catwalk, Vey watching from an archive tower, and the colossal First Engine rings glowing in the distant Undercore; red/blue threads weave the floating islands together, no text; leave clean negative space in upper-left third for logo lockup.",
    UI_PAL,"Store key art, press kit, STORE-04, STORE-13","All five cast silhouettes identifiable; Mags is focal point; upper-left third readable for logo overlay; palette and 2.5D look consistent; no text.")

# ---------------------------------------------------------------- UI (20 base, 77 outputs)
add("AST-UI-001","Primary button","UI","Primary actions on all screens","ui","PNG","512x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 96 px",
    [("default","default raised state"),("pressed","pressed state translated downward by the 10 px bevel with shrunk shadow and dimmed highlight"),("disabled","disabled state desaturated slate-blue fill #495678 with muted brass rim and no gloss"),("focused","focused state with 4 px #FFE27A focus ring plus 2 px #050916 outer ink at 8 px offset"),("hover","hover state lifted 2 px with brighter top rim and soft glow")],
    "Chunky rounded primary button frame in brushed brass #E7B24A with pale gold #FFE9A8 top-left highlight, dark brass #C98A2B bottom lip, 10 px raised bevel, four-layer build, empty centre for TextMeshPro label (no baked text).",
    UI_PAL,"All screens primary buttons; SCR-MENU-01..SCR-END-01","96 px corner-safe 9-slice; 10 px bevel visible; 4 states distinguishable without colour; transparent outside rounded corners; no text; focus ring clear.")
add("AST-UI-002","Secondary button","UI","Secondary actions and Back buttons","ui","PNG","512x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 96 px",
    [("default","default raised state"),("pressed","pressed state translated downward by the 8 px bevel"),("disabled","disabled state dim slate surface with lock-friendly rim"),("focused","focused state with 4 px #FFE27A ring + 2 px ink at 8 px offset"),("hover","hover state lifted 2 px, brighter edge")],
    "Chunky rounded secondary button frame in surface mid #263A66 with thin brass #E7B24A top-left rim, deep ink #050916 bottom lip, 8 px raised bevel, four-layer build, empty centre for label.",
    UI_PAL,"All screens secondary/back buttons; SCR-PAUSE-01, SCR-PRE-01","96 px 9-slice; 8 px bevel; text area high contrast (primary text 10.43:1 on surface mid); no baked text; disabled uses icon+reason too.")
add("AST-UI-003","Icon button","UI","Pause, hint, Echo Sense, back and icon-only controls","ui","PNG","256x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 48 px",
    [("default","default raised icon well"),("pressed","pressed state translated down by 6 px bevel"),("disabled","disabled state dimmed without gloss"),("focused","focused state with 4 px #FFE27A ring + 2 px ink")],
    "Rounded square icon button frame in surface low #1D2B4F with brass #E7B24A rim, 6 px raised bevel, soft inner circular well for a separately drawn icon, empty centre (no icon baked).",
    UI_PAL,"SCR-GAME-01 HUD, SCR-PAUSE-01, SCR-MAP-01, SCR-JOURNAL-01","48 px 9-slice; 6 px bevel; circular icon well clean; no icon/text baked; focus ring visible.")
add("AST-UI-004","Tab","UI","Settings, Journal, Map chapter and Help tabs","ui","PNG","512x160 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 48 px",
    [("default","default unselected pill"),("selected","selected pill with brass underline bar and raised 2 px top rim"),("disabled","disabled locked tab with slate fill and lock-friendly rim"),("focused","focused state with 4 px #FFE27A ring + 2 px ink")],
    "Rounded pill tab frame in surface low #1D2B4F with subtle brass top-left highlight, 4 px inset well, empty centre for TMP label and 28 px icon; selected variant adds a chunky brass underline bar with pale gold highlight.",
    UI_PAL,"SCR-MAP-01, SCR-SETTINGS-01, SCR-JOURNAL-01, SCR-HELP-01, SCR-HINT-01","9-slice corners 48 px; selected state visible by shape (underline) not colour only; no baked text; transparent outside.")
add("AST-UI-005","Panel frame","UI","HUD, menu, result, ending and popup panels — 4 elevation tokens E0–E3","ui","PNG","512x512 px per elevation","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_panels, 9-slice border 128 px",
    [("elev0","E0 world HUD panel: 4 px bevel, 0 px shadow, 0 px border"),("elev1","E1 panel: 8 px bevel, soft shadow offset +4/+8 px blur 16 px 35% #050916, 2 px brass rim"),("elev2","E2 popup: 12 px bevel, shadow +8/+16 px blur 24 px 40% #050916, 3 px brass rim"),("elev3","E3 modal/toast: 14 px bevel, shadow +12/+24 px blur 32 px 45% #050916, 4 px brass rim")],
    "Chunky rounded panel frame in surface low #1D2B4F to surface mid #263A66 vertical 3-stop gradient, top-left lit highlight, bottom-right shaded lip, ink outline, four-layer build, empty centre for content; each elevation variant uses the same family with increasing bevel and shadow.",
    UI_PAL,"All screens panels and popups","Elevation tokens match art-assets.md §3 (E0–E3); 128 px 9-slice safe; transparent outside rounded corners; no text; no flat unshaded fill.")
add("AST-UI-006","Popup frame","UI","Story, preview, pause, hint, result, settings, choice, consent and error popups","ui","PNG","1024x1024 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_panels, 9-slice border 160 px",
    [("default","default E2 popup frame with rounded chunky corners and small brass corner rivets"),("compact","compact-width visual variant: same frame family, tighter corner ornaments and slimmer rim, still E2"),("critical","E3 critical modal frame for save/display errors with slightly stronger ink outline and deeper shadow, no red-only warning")],
    "Chunky rounded popup frame, deep surface mid #263A66 gradient, pale brass inner rim, top-left highlight and bottom-right shade, four-layer build, empty centre for content, small rounded corner rivet shapes.",
    UI_PAL,"SCR-STORY-01, SCR-PRE-01, SCR-PAUSE-01, SCR-HINT-01, SCR-RESULT-01, SCR-FAIL-01, SCR-SETTINGS-01, SCR-CHOICE-01, SCR-CONSENT-01, SCR-ERROR-01","160 px 9-slice safe; E2/E3 shadow present; no text; transparent corners; critical variant not distinguishable by colour alone (icon+title in layout).")
add("AST-UI-007","Card frame","UI","Journal cards and choice cards","ui","PNG","512x512 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_panels, 9-slice border 96 px",
    [("default","default raised card"),("locked","locked card with slate desaturation, brass padlock corner ornament and dashed inner rim"),("completed","completed card with small brass check corner ornament and warm rim light"),("selected","selected card with 4 px #FFD166 selected border and lifted 6 px shadow")],
    "Rounded storybook card frame on surface low #1D2B4F with soft vertical gradient, 6 px raised bevel, brass corner pins, empty centre for illustration/text, four-layer build.",
    UI_PAL,"SCR-JOURNAL-01, SCR-CHOICE-01, SCR-HELP-01","96 px 9-slice safe; states distinguished by lock/check/border shapes; no text baked; corner ornaments not cropped.")
add("AST-UI-008","Toggle","UI","Settings and consent switches","ui","PNG","512x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 48 px",
    [("on","toggle on with brass-gold track, knob right, check glyph extruded on knob"),("off","toggle off with slate track, knob left, bar glyph on knob"),("focused","off-state with 4 px #FFE27A focus ring + 2 px ink around whole toggle"),("disabled","disabled toggle in dim slate with lock-friendly rim and no gloss")],
    "Chunky pill toggle track with rounded 4 px bevel, 40 px circular knob with top-left highlight, small check (on) or bar (off) glyph embossed on knob; no text.",
    UI_PAL,"SCR-SETTINGS-01, SCR-CONSENT-01","On/off read by knob position + check/bar glyph, not colour; 48 px 9-slice; transparent outside; focus ring clear.")
add("AST-UI-009","Slider","UI","Volume and accessibility sliders","ui","PNG","1024x128 px track; 128x128 px knobs","centre (track) / centre (knob)","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice track 32 px",
    [("track","slider track: inset rounded rail in surface low with brass fill guide and end ticks"),("knob_default","default 40 px rounded brass knob with pale gold top-left highlight and ink bottom lip"),("knob_focused","focused knob with 4 px #FFE27A ring + 2 px ink at 6 px offset, slightly raised")],
    "Rounded slider rail with inset 4 px channel, subtle tick notches every 10%, four-layer build; knob is a chunky rounded brass disc with lit top-left edge and soft shadow.",
    UI_PAL,"SCR-SETTINGS-01","Track/fill contrast ≥3:1; knob 40 px visible on track; focused ring clear; no text/numbers baked.")
add("AST-UI-010","Resonance pip","UI","Result pips and optional mastery display","ui","PNG","256x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, no 9-slice",
    [("empty","empty pip socket: soft inset brass ring with dim star outline"),("pip1","first pip: small filled brass-gold centre with single ring and star glyph"),("pip2","second pip: Echo tri-ring badge with warm gold lens and small star"),("pip3","third pip: full gold star-seal with three-orbit brass ring and sparkle")],
    "Round resonance pip medal, chunky 8 px bevel, layered socket/body/highlight/rim, escalating from empty socket to full star-seal; no text.",
    UI_PAL,"SCR-PRE-01, SCR-PAUSE-01, SCR-RESULT-01, SCR-JOURNAL-01","Three pip levels distinguishable by shape (ring/tri-ring/star-seal) not colour only; empty pip clearly distinct; no text; readable at 48 px.")
add("AST-UI-011","Progress bar","UI","Boot loading, sliders, scrollbars","ui","PNG","1024x64 px per state","bottom-left (fill 9-slice centre)","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, track 9-slice 32 px",
    [("track","rounded inset progress track in surface low with ink inner shadow"),("fill","rounded progress fill in brass-gold gradient with top-left highlight and subtle diagonal pattern for high contrast")],
    "Chunky rounded progress rail and fill, 3-stop brass gradient, top-left highlight, bottom-right lip, subtle pattern so progress reads without colour; no text.",
    UI_PAL,"SCR-BOOT-01, SCR-SETTINGS-01, scrollbars","Track/fill contrast ≥3:1; pattern visible; 9-slice ends not stretched; no text.")
add("AST-UI-012","Map node","UI","Lattice Map room nodes","ui","PNG","256x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_map, no 9-slice",
    [("locked","locked node: slate disc with padlock glyph and dashed outer ring"),("available","available node: raised brass-rimmed disc with room number well and open ring"),("current","current node: larger double brass-gold ring with Mags ear shape and soft glow"),("complete","complete node: brass-gold disc with embossed check horseshoe"),("echo_found","complete node plus small Echo tri-ring badge at upper-right")],
    "Map node medallion in chunky rounded disc form, four-layer build, layered ring/bevel/glow, centre well for number; states use glyphs (lock, open ring, double ring, check, tri-ring) plus colour.",
    UI_PAL,"SCR-MAP-01","Node states readable at 64 px by shape+glyph; locked padlock clear; Echo badge not colour-only; no text baked; transparent outside.")
add("AST-UI-013","Choice sigil","UI","Final choice cards and ending alignment","ui","PNG","256x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_map, no 9-slice",
    [("pull","One Pull sigil: three brass-gold thread arcs converging on one warm centre, rounded horseshoe-funnel form"),("repel","Many Repels sigil: three blue-and-brass thread arcs pushing outward into spaced orbits with a calm gap at centre"),("balance","A Lattice of Many Poles sigil: three braided alternating crimson/azure/gold threads forming a stable many-pole triangle"),("locked","locked sigil: slate silhouette of the braided sigil with padlock glyph and dim ring")],
    "Three rounded interlocking thread sigils, 10 px bevel, four-layer build, embossed brass emblem style, each clearly different by shape (converge, space outward, braid); no text.",
    UI_PAL,"SCR-MAP-01, SCR-CHOICE-01, SCR-END-01","Sigils distinguishable in greyscale by direction/shape; locked shows padlock; no text; crisp at 64 px.")
add("AST-UI-014","Tutorial prompt glyph","UI","Tutorial/tip prompts for movement, switch, grip, ride, chain, sense, hint","ui","PNG","256x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, no 9-slice",
    [("move","move glyph: rounded left/right arrows around a small Mags footprint dot"),("jump","jump glyph: Mags dot bouncing over a rounded arc with up arrow"),("switch","switch glyph: two stacked polarity badges, Crimson + diamond and Azure − bar, with a curved swap arrow"),("grip","grip glyph: Mags hand emitting a rounded tether ring to a small crate with + and − signs"),("ride","ride glyph: small Mags dot zipping along a brass rail to an anchor plate"),("chain","chain glyph: three linked rounded rings with a directional pull arrow"),("sense","sense glyph: concentric sonar rings around an eye/lens with tri-ring Echo motif"),("hint","hint glyph: rounded question-mark-like lantern shape with a soft sparkle, no readable letter")],
    "Rounded icon-style tutorial glyphs, thick friendly shapes, 6 px bevel, top-left highlight, ink outline, distinct silhouettes; no words.",
    UI_PAL,"SCR-GAME-01 tutorial prompts, SCR-HINT-01, SCR-HELP-01, SCR-PRE-01","Each glyph distinct in greyscale at 32 px; + diamond/− bar included where polarity matters; no baked words; transparent background.")
add("AST-UI-015","Toast","UI","Non-blocking info/success/warning/error toasts","ui","PNG","512x128 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 64 px",
    [("info","info toast: surface mid pill with brass rim, small info/ring icon well at left, empty text area"),("success","success toast: same pill with mint #65E0A3 check icon well and subtle warm rim"),("warning","warning toast: same pill with amber #FFC857 triangle icon well"),("error","error toast: same pill with coral #FF7A8A soft alert icon well, no red-only dependence")],
    "Compact rounded toast pill, 8 px bevel, layered body/highlight/shadow/rim, circular icon well at left, empty text area (TMP), no words.",
    UI_PAL,"All screens toasts","States differ by icon shape + colour; 64 px 9-slice; no baked text; readable on busy backgrounds.")
add("AST-UI-016","Journal card","UI","Memory Journal card frames by category","ui","PNG","512x512 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_panels, 9-slice border 96 px",
    [("echo","Echo journal card: warm brass-gold border with tri-ring emblem in top-right corner and pale inner illustration well"),("character","Character journal card: cool azure-brass border with small two-dot face emblem in top-left corner"),("location","Location journal card: slate-blue border with tiny floating-island silhouette emblem in bottom-right corner"),("ending","Ending journal card: braided three-colour border with three-orbit emblem at top centre")],
    "Rounded storybook collectible card frame with 6 px bevel, layered highlight and shadow, small category emblem, empty inner illustration well and empty text area, no words.",
    UI_PAL,"SCR-JOURNAL-01, SCR-CHOICE-01 (reference)","96 px 9-slice; category emblems distinct; no baked text; selected/locked handled by AST-UI-007 overlay.")
add("AST-UI-017","Focus ring","UI","Keyboard/gamepad focus indicator overlay","ui","PNG","256x256 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 48 px",
    [("button","focus ring for buttons: 4 px #FFE27A rounded ring with 2 px #050916 outer ink at 8 px offset, transparent centre"),("slider","focus ring for slider knobs: compact 4 px #FFE27A ring + 2 px ink, circular, transparent centre"),("map_node","focus ring for map nodes: chunky 4 px #FFE27A ring + 2 px ink, circular, transparent centre")],
    "High-contrast rounded focus ring overlay, separate #FFE27A inner stroke and #050916 outer stroke, no fill, no glow animation; transparent centre.",
    UI_PAL,"All screens keyboard/gamepad focus","Visible on both dark and light surfaces; contrast #FFE27A vs #0B1020 14.80:1; 9-slice corners clean; no fill.")
add("AST-UI-018","Reticle and cursor","UI","Mouse cursor and Magnet Grip target reticle","ui","PNG","128x128 px per state","centre (cursor hotspot at tip, reticle centre)","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, no 9-slice",
    [("cursor","mouse cursor: rounded brass pointer with pale gold highlight and ink outline, hotspot top-left"),("grip_valid","Grip valid reticle: rounded brass-gold ring with small + diamond and − bar notches and centre dot"),("grip_invalid","Grip invalid reticle: dim slate ring with small bar slash and hollow centre, no red-only signal")],
    "Friendly rounded reticle icons, 6 px bevel, crisp ink outline, distinct shapes for pointer/valid/invalid, no words.",
    UI_PAL,"SCR-GAME-01, all mouse screens","Cursor hotspot clear at 32 px; valid vs invalid distinguished by ring completeness + glyph; no text; transparent background.")
add("AST-UI-019","Divider ornament","UI","Menu/journal/settings decorative divider","ui","PNG","512x32 px, transparent PNG","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice horizontal 24 px",
    [(None,"single divider ornament")],
    "Thin rounded brass divider with a small central tri-ring Echo motif and tiny end rivets, pale gold top highlight, ink underside, no text.",
    UI_PAL,"SCR-MENU-01, SCR-JOURNAL-01, SCR-SETTINGS-01","Reads at 24 px height; seamless horizontal stretch; transparent outside; no text.")
add("AST-UI-020","Badge","UI","NEW, complete and Echo count badges","ui","PNG","256x96 px per state","centre","sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_common, 9-slice border 32 px",
    [("new","NEW badge: warm coral-brass pill with small star burst icon well at left, empty text area"),("complete","complete badge: mint-brass pill with check icon well"),("echo","Echo count badge: brass pill with tri-ring icon well and empty numeric area")],
    "Small rounded badge pill, 4 px bevel, top-left highlight, ink outline, icon well at left and empty text area, no baked words.",
    UI_PAL,"SCR-MENU-01, SCR-MAP-01, SCR-RESULT-01, SCR-JOURNAL-01, SCR-END-01","32 px 9-slice; states distinct by icon shape; no text baked; legible on panels.")

# ---------------------------------------------------------------- Icons (35 single)
ICON_DEFS = [
 ("AST-ICO-001","Polarity Crimson icon","Rounded Crimson #FF5A4E diamond with embossed white-gold plus sign and dark ink outline"),
 ("AST-ICO-002","Polarity Azure icon","Rounded Azure #35C8FF hexagon with embossed pale bar/minus sign and dark ink outline"),
 ("AST-ICO-003","Switch polarity icon","Two stacked rounded polarity badges (Crimson + diamond, Azure − bar) with a curved brass swap arrow"),
 ("AST-ICO-004","Magnet Grip icon","Rounded Mags hand emitting a short brass tether to a small crate with + and − signs"),
 ("AST-ICO-005","Jump icon","Small Mags dot with a rounded spring arc and upward arrow"),
 ("AST-ICO-006","Memory Echo icon","Brass-rimmed tri-ring lens with warm gold core and tiny azure/crimson inner arcs"),
 ("AST-ICO-007","Hint icon","Rounded brass question-mark-like lantern with a small sparkle, not a readable letter"),
 ("AST-ICO-008","Resonance Lantern icon","Rounded brass lantern with warm amber glass and tiny halo ring"),
 ("AST-ICO-009","Save icon","Rounded brass floppy-less bookmark/check disc with ink outline"),
 ("AST-ICO-010","Settings icon","Rounded brass gear with three teeth and a soft blue centre dot"),
 ("AST-ICO-011","Sound icon","Rounded brass speaker cone with two curved sound arcs"),
 ("AST-ICO-012","Music icon","Rounded brass beamed eighth-note pair with pale gold highlight"),
 ("AST-ICO-013","Haptics icon","Rounded brass controller-like oval with two small vibration arcs"),
 ("AST-ICO-014","Reduced motion icon","Rounded leaf/wind shape with a calm horizontal bar and small pause dots, meaning less motion"),
 ("AST-ICO-015","High contrast icon","Half dark/half pale circle with a chunky brass border and a lens dot"),
 ("AST-ICO-016","Text size icon","Two stacked rounded letter-block shapes (small and large) in brass and pale gold, abstract, no readable word"),
 ("AST-ICO-017","Controls icon","Rounded brass gamepad/keyboard hybrid shape with d-pad and two dot buttons"),
 ("AST-ICO-018","Back icon","Rounded left-pointing brass arrow with soft pale-gold top highlight"),
 ("AST-ICO-019","Home/Main Menu icon","Rounded brass house/gear hybrid with warm amber door light"),
 ("AST-ICO-020","Map icon","Folded rounded map tile with a small brass path and island dot"),
 ("AST-ICO-021","Journal icon","Rounded open-book shape with brass corner pins and a small Echo tri-ring on the cover"),
 ("AST-ICO-022","Replay icon","Circular rounded brass arrow with a small play triangle, soft highlights"),
 ("AST-ICO-023","Lock icon","Rounded brass padlock with keyhole dot and ink outline"),
 ("AST-ICO-024","Check icon","Rounded mint-and-brass check mark inside a soft circle, no colour-only meaning"),
 ("AST-ICO-025","Warning icon","Rounded amber triangle with exclamation bar and dot, soft friendly corners"),
 ("AST-ICO-026","Error icon","Rounded coral alert circle with a gentle broken-thread glyph, not harsh"),
 ("AST-ICO-027","Star/Resonance icon","Rounded five-point brass-gold star with top-left highlight and ink outline"),
 ("AST-ICO-028","Chain icon","Three linked rounded brass rings with a tiny + and − notch"),
 ("AST-ICO-029","Magnet Soul icon","Rounded heart-like horseshoe with two small eye dots and red/blue tips"),
 ("AST-ICO-030","First Engine icon","Concentric rounded brass engine rings with a warm amber core"),
 ("AST-ICO-031","Ending One Pull sigil icon","Three brass-gold arcs converging to one warm centre in a rounded ring"),
 ("AST-ICO-032","Ending Many Repels sigil icon","Three blue-and-brass arcs pushing outward to spaced rounded orbits"),
 ("AST-ICO-033","Ending Balanced sigil icon","Braided crimson/azure/gold three-thread triangle in a rounded brass ring"),
 ("AST-ICO-034","Continue icon","Rounded brass play arrow with pale gold highlight and small Mags dot"),
 ("AST-ICO-035","Skip icon","Two rounded brass forward chevrons with a small soft horizontal bar"),
]
for iid, iname, idesc in ICON_DEFS:
    add(iid, iname, "Icon", f"Icon used in HUD/menus/controls ({iname})", "ui", "PNG", "128x128 px, transparent PNG", "centre",
        "sRGB, PNG-32 alpha, bilinear, no mipmaps, atlas atlas_ui_icons, no 9-slice", [(None,"single icon")],
        f"Rounded app icon glyph: {idesc}. Chunky toy-like shape, 4-layer build (soft shadow, body, top-left highlight, rim), 4 px brass/gold bevel, 3 px ink #050916 outline; no text.",
        UI_PAL, "HUD, menus, controls, hints", "Readable at 24 px; distinct silhouette; no text; transparent corners; matches UI palette and 2.5D light.")

# ---------------------------------------------------------------- Characters (8 base, 29 outputs)
add("AST-CHAR-001","Mags — character sprite set","Character","Mags poses and expression anchors for gameplay, menus, Journal","rendered_sprite","PNG","512x512 px per pose","bottom-centre (feet)",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, pivot bottom-centre, atlas atlas_chars_core",
    [("idle","idle pose: Mags standing alert, antenna spark bright, gentle smile, polarity seam glowing neutral-balanced"),("action","action pose: braced with one magnetic hand extended as if holding a tether, seam bright, determined friendly eyes"),("celebrate","celebrate pose: tiny hop with arms up, antenna sparkles, both halves glowing warmly"),("rewind","rewind pose: soft half-dissolved wisp posture, eyes closed peacefully, thin brass thread trailing")],
    "Mags, the tiny magnetic protagonist: palm-sized round creature, body split vertically by a curved brass seam into Crimson #FF5A4E (left) and Azure #35C8FF (right) enamelled halves, two big bright eye-lights, stubby magnetic hands and feet, small spring antenna with a spark tip, brass rivets; cute, brave, appealing, simplified toy-like proportions (head/body merged as one round form). Emphasise the + diamond on the crimson half and − bar on the azure half as embedded enamel glyphs so the sprite reads without colour.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, brass #E7B24A, pale gold #FFE9A8, ink #050916, eye-light #FFF7E0, deep indigo shadow #14213D.",
    "Gameplay, SCR-MENU-01, SCR-JOURNAL-01, SCR-STORY-01, SCR-END-01","Silhouette reads at 96 px; + diamond and − bar visible on body halves; eyes friendly; no extra limbs; transparent background; brass seam continuous; top-left highlight and bottom-right shade.")
add("AST-CHAR-002","Rivet — character sprite set","Character","Guide/caretaker Rivet for story beats, Journal","rendered_sprite","PNG","512x512 px per pose","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_core",
    [("idle","idle pose: Rivet hovering with one drooping wing, lantern eye warm, toolbox satchel settled"),("talk","talk pose: Rivet lifting a small wrench, lens bright, apron bobbing, friendly explanation"),("worry","worry pose: Rivet's wing tucked, lens dimmer, small nervous tap on a loose rivet"),("warm","warm pose: lens curved into a smile, wing lifted, soft amber glow around shoulders")],
    "Rivet, the old foundry caretaker: bent brass dragonfly-like robot, rounded barrel body with riveted apron, one large warm amber lantern eye #FFD166, one slightly drooping wing and one perky wing, thin clockwork arms, small toolbox satchel, chunky rounded shapes, kind and dry-humoured posture.",
    "Palette: brass #E7B24A, copper #C98A2B, amber #FFD166, slate #324B80, ink #050916, pale gold #FFE9A8.",
    "SCR-MENU-01, SCR-STORY-01, SCR-JOURNAL-01, SCR-END-01","Silhouette distinct from Mags at 96 px; one lantern eye readable; drooping wing consistent in every pose; transparent background; no text.")
add("AST-CHAR-003","Lark — character sprite set","Character","Shy bolt-bird Magnet Soul poses for gameplay, story, Journal","rendered_sprite","PNG","384x384 px per pose","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_core",
    [("perch","perch pose: Lark sitting upright, head tilted, tail hinged down, chest glowing softly"),("curious","curious pose: leaning toward viewer, one foot lifted, chest bright, head tilted further"),("startled","startled pose: wings flared, eyes wide, tail feathers spread, shock-ready posture"),("follow","follow pose: wings mid-flap, body stretched forward, happy open beak, chest trailing a small glow"),("happy","happy pose: wings open, little hop, chest radiating warm ring shape")],
    "Lark, the shy metallic bird Magnet Soul: small round bird with brass-and-enamel feathers, blue glass chest #35C8FF, hinged tail feathers, tiny magnet feet, small + diamond on left wing tip and − bar on right wing tip as enamel marks, bright friendly eyes, rounded toy-like silhouette.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, blue glass chest #35C8FF, azure deep #1C5FB8, crimson accent #FF5A4E, ink #050916.",
    "LVL-01-03, LVL-02-03, SCR-STORY-01, SCR-JOURNAL-01, SCR-END-01","Reads at 72 px; startle pose distinct by wing spread; chest glow visible; +/− wing marks present; transparent background; no extra legs/wings.")
add("AST-CHAR-004","Nim — character sprite set","Character","Nim (Crimson pair soul) poses for gameplay, story, Journal","rendered_sprite","PNG","384x384 px per pose","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_core",
    [("idle","idle pose: Nim bouncing on spring feet, Crest high, waving"),("called","called pose: Nim leaning forward mid-hop, crest pointing ahead, eager smile"),("seated","seated pose: Nim settled on seat, spring feet tucked, crest upright, calm smile"),("joy","joy pose: Nim mid-bounce with arms up, crest sparkling, huge smile")],
    "Nim, one half of the repelling pair: round brass-orange #FF8A5B body with chunky Crimson #FF5A4E + diamond crest embedded on forehead and chest, bouncy coil-spring feet, small warm seams, round cheerful eyes, springy toy-like proportions.",
    "Palette: brass-orange #FF8A5B, crimson #FF5A4E, pale gold #FFE9A8, brass #E7B24A, ink #050916.",
    "LVL-02-04, LVL-04-03, SCR-STORY-01, SCR-JOURNAL-01, SCR-END-01","Silhouette clearly rounder and shorter than Orla; + diamond crest visible; transparent; no extra limbs.")
add("AST-CHAR-005","Orla — character sprite set","Character","Orla (Azure pair soul) poses for gameplay, story, Journal","rendered_sprite","PNG","384x384 px per pose","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_core",
    [("idle","idle pose: Orla standing tall, arms folded, reserved half-smile"),("called","called pose: Orla walking forward with arms unfolding, crest steady, attentive"),("seated","seated pose: Orla seated upright, hands resting, calm eyes, soft blue glow"),("joy","joy pose: Orla giving a small warm nod, crest lifting, gentle rare smile")],
    "Orla, the other half of the repelling pair: taller blue-steel #4A7BD0 body with chunky Azure #35C8FF − hexagonal bar crest embedded on forehead and chest, smooth slate-blue boots/feet, small cool seams, calm half-lidded eyes, elegant rounded toy-like proportions.",
    "Palette: blue-steel #4A7BD0, azure #35C8FF, pale frost #B8C7E6, brass #E7B24A, ink #050916.",
    "LVL-02-04, LVL-04-03, SCR-STORY-01, SCR-JOURNAL-01, SCR-END-01","Silhouette clearly taller/straighter than Nim; − bar crest visible; transparent; reserved expression consistent.")
add("AST-CHAR-006","Archivist Vey — character sprite set","Character","Keeper Vey poses for story beats, Journal","rendered_sprite","PNG","512x512 px per pose","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_core",
    [("idle","idle pose: Vey standing with lantern-key staff planted, four lens collar slowly turning, coat ribbons drifting"),("talk","talk pose: one lens rotating toward viewer, ribbon hand gesturing precisely, staff glowing softly"),("stern","stern pose: lenses narrowed to slits, staff cool blue-grey glow, straight shoulders"),("soften","soften pose: staff lowered, lenses round and open, ribbon hand extended gently")],
    "Archivist Vey, last Latticewright custodian: tall thin clockwork archivist, slate-blue long coat with brass buttons, four small brass lens-eyes on a rotating collar around a calm face, long ribbon-like arms, tall lantern-key staff with a glass ring top, poised, tired-but-kind, not villainous, chunky rounded storybook shapes.",
    "Palette: slate-blue #324B80, deep indigo #1D2B4F, brass #E7B24A, lens frost #B8C7E6, lantern glow #FFD166, ink #050916.",
    "LVL-03-06, SCR-STORY-01, SCR-JOURNAL-01, SCR-END-01","Tall elegant silhouette distinct from Rivet; four lenses readable; staff not a weapon (no blade/point); transparent; no extra arms.")
add("AST-CHAR-007","The Sleeper — character sprite set","Character","Colossal sleeping machine states","rendered_sprite","PNG","1024x1024 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_large",
    [("dormant","dormant state: Sleeper curled asleep, two shutter eyes closed, four dark empty chest sockets, slow gentle dust"),("waking","waking state: shutter eyes opening halfway, chest sockets filling with warm gold, shoulders lifting, friendly stretch"),("awake","awake state: Sleeper sitting upright, four lit gold sockets, warm smiling shutter eyes, one gear shoulder turning, welcoming")],
    "The Sleeper, a colossal friendly dormant machine: huge rounded brass-and-slate body, riveted chest with four circular component sockets, two shutter-like eyes, thick gentle arms, gear shoulders, moss-free clean toy-like industrial design, read as a sleepy gentle giant (not a monster, no teeth, no claws, no weapons).",
    "Palette: brass #E7B24A, bronze #C98A2B, slate #324B80, deep indigo #1D2B4F, warm gold #FFD166/#FFE9A8, ink #050916.",
    "LVL-03-05, SCR-JOURNAL-01","Friendly giant silhouette; four chest sockets visible; no teeth/claws/weapons; transparent; readable at 256 px.")
add("AST-CHAR-008","The Unison — distant entity art","Character","Distant sleeping pressure in endings/Undercore","rendered_sprite","PNG","1024x1024 px, transparent PNG","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_chars_large",
    [(None,"single abstract eye-like pressure")],
    "The Unison as a vast abstract sleeping pressure: a giant half-lidded eye-like form made of concentric indigo #1D2B4F, deep amber #E7B24A and soft gold #FFD166 rings, calm and ancient, with gentle radial symmetry and faint thread-like lashes; not a creature face, no teeth, no monster features, no malice.",
    "Palette: deep indigo #1D2B4F, amber #E7B24A, pale gold #FFD166, blue-black #0B1020.",
    "LVL-04-06 background pulse, SCR-END-01 EPI-001/003","Abstract and calm, not monstrous; radial symmetry; transparent corners; reads at 256 px; no text.")

# ---------------------------------------------------------------- Endings (3)
add("AST-END-001","Ending illustration — One Pull (Reconnect Everything)","Ending","SCR-END-01 full illustration for EPI-001","rendered_sprite","PNG","2560x1440 px, opaque PNG","centre","sRGB, PNG-32, bilinear, mipmaps optional, no atlas, no 9-slice",
    [(None,"single ending illustration")],
    "Ending illustration One Pull: all Ferrum islands drawn into one dazzling warm gold-white continent around the First Engine, every Lattice thread converging at a single glowing hub, lanterns blazing, tiny Mags silhouette at centre holding hands with Rivet and Lark, friends close together; in the deep below, one enormous calm eye of The Unison just begins to open amid amber rings; beautiful, awe-filled, slightly bittersweet, no text.",
    "Palette: warm gold #FFD166, pale gold #FFE9A8, brass #E7B24A, Crimson #FF5A4E, Azure #35C8FF, deep indigo #0B1020, ink #050916.",
    "SCR-END-01 EPI-001, STORE-06..13","Matching epilogue tone (whole but single-eyed); all threads visibly converge; Mags readable; no text; 16:9 safe.")
add("AST-END-002","Ending illustration — Many Repels (Preserve Separation)","Ending","SCR-END-01 full illustration for EPI-002","rendered_sprite","PNG","2560x1440 px, opaque PNG","centre","sRGB, PNG-32, bilinear, mipmaps optional, no atlas, no 9-slice",
    [(None,"single ending illustration")],
    "Ending illustration Many Repels: Ferrum's four regions orbiting peacefully apart in the dusk sky, each island lit with warm lanterns and connected only by gentle, respectful red and blue arcs with clear spaces between them; Mags stands on a small bridge with Lark, while Rivet, Nim, Orla and Vey wave from separate nearby islands; the deep below is quiet and dark, the Unison eye closed; calm, safe, a little lonely, dignified, no text.",
    "Palette: dusk indigo #0B1020/#14213D, slate #324B80, brass #E7B24A, warm lantern #FFD166, Crimson #FF5A4E, Azure #35C8FF.",
    "SCR-END-01 EPI-002, STORE-06..13","Regions visibly separated with lit lanterns; arcs spaced not converging; friends on separate islands; Unison asleep; no text.")
add("AST-END-003","Ending illustration — A Lattice of Many Poles (Balanced Chord)","Ending","SCR-END-01 full illustration for EPI-003","rendered_sprite","PNG","2560x1440 px, opaque PNG","centre","sRGB, PNG-32, bilinear, mipmaps optional, no atlas, no 9-slice",
    [(None,"single ending illustration")],
    "Ending illustration A Lattice of Many Poles: all Ferrum regions linked by a gorgeous braided Lattice of alternating Crimson #FF5A4E, Azure #35C8FF and warm gold #FFD166 threads forming paired chords, each island keeping its own shape and space while communities travel along small bridges; Mags, Rivet, Lark, Nim, Orla and Vey stand together on a shared round bridge; below, The Unison sleeps under a calm woven gold-and-blue seal, eye closed; hopeful, communal, balanced, no text.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, warm gold #FFD166/#FFE9A8, brass #E7B24A, deep indigo #0B1020, ink #050916.",
    "SCR-END-01 EPI-003, STORE-06..13","Braided many-pole pattern visible; islands distinct yet connected; Unison asleep sealed; all friends present; no text.")

# ---------------------------------------------------------------- Objects (19 base, 55 outputs)
def obj(id, name, purpose, fmt, size, pivot, imp, variants, base_prompt, palette, used_in, acceptance, composition="Centred single gameplay object, full silhouette inside 88% safe area, transparent background"):
    add(id, name, "Object", purpose, "rendered_sprite", fmt, size, pivot, imp, variants, base_prompt, palette, used_in, acceptance, composition=composition)

obj("AST-OBJ-001","Loose Charged Body (crate/counterweight)","Loose magnetic bodies OBJ-001 in gameplay","PNG","256x256 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite per state, atlas atlas_objects_CH* (per chapter)",
    [("crimson","Crimson variant: enamel #FF5A4E face with embossed + diamond glyph and brass rivets"),("azure","Azure variant: enamel #35C8FF face with embossed − bar glyph and brass rivets"),("docked","Docked/latched variant: body settled onto a small rounded horseshoe socket with a check glyph, glow calm")],
    "Chunky rounded cube power crate / counterweight with thick brass corner rivets, rounded bevel edges, enamel polarity face, friendly toy-box proportions, top-left highlight and bottom-right shade; polarity face carries a large embossed + diamond or − bar glyph so the crate reads as magnetic without colour; no text.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, brass #E7B24A, pale gold #FFE9A8, ink #050916, slate #263A66.",
    "LVL-* BODY-* objects, SCR-PRE-01","+ diamond / − bar glyph clearly embossed; silhouette distinct from background; 2.5D bevel and soft shadow; transparent; no text.")
obj("AST-OBJ-002","Magnetic Anchor / Surface","Anchor OBJ-002 for Magnet Ride","PNG","256x256 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("crimson_idle","Crimson anchor plate, idle: enamel Crimson #FF5A4E face, + diamond glyph, calm ring"),("crimson_active","Crimson anchor plate, active: glow ring lit, + diamond bright, ready target ring"),("azure_idle","Azure anchor plate, idle: enamel Azure #35C8FF face, − bar glyph, calm ring"),("azure_active","Azure anchor plate, active: glow ring lit, − bar bright, ready target ring")],
    "Chunky rounded magnetic anchor plate / zip node, wall-mountable brass housing with large enamel polarity face (Crimson + diamond or Azure − bar), four brass rivets, rounded target ring notch, soft inner glow when active; friendly industrial toy design; no text.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, brass #E7B24A, pale gold #FFE9A8, ink #050916.",
    "LVL-01-04 anchors, LVL-02-05 moving platforms, LVL-03-01/06, LVL-04-* ","Polarity glyph embossed; active vs idle visible by ring/glow + shape; wall plate reads sideways/any orientation; transparent; no text.")
obj("AST-OBJ-003","Conduit Chain relay node","Chain and bridge nodes OBJ-003/005","PNG","256x256 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("slack","Slack chain relay: dim brass node with open link ring and small plug glyph"),("charged","Charged relay: lit link rings, warm brass glow, ready pull arrow embossed"),("moving","Moving relay: link arcs trailing, tension bars on both sides, ring turned to show motion"),("locked","Locked/clamped relay: chunky latch closed, horseshoe link and check glyph, calm glow")],
    "Chunky rounded chain relay node for magnetic chains and bridges: brass-and-slate circular hub with three linked-ring glyphs, a relay handle ring on top, enamel polarity cap (Crimson or Azure) and chunky latch teeth; readable as part of a linked system; no text.",
    "Palette: brass #E7B24A, bronze #C98A2B, slate #324B80, Crimson #FF5A4E, Azure #35C8FF, ink #050916.",
    "LVL-01-06, LVL-02-04, LVL-03-02/04, LVL-04-* ","States distinct by link/latch shapes; reads as chain node at 64 px; target cap visible; transparent; no text.")
obj("AST-OBJ-004","Dock Socket / Goal Latch","Goal socket OBJ-004","PNG","256x256 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("empty","Empty socket: rounded recessed horseshoe plate with brass rim, dashed empty bay and dim glyph"),("occupied","Occupied socket: crate seated but latch not yet closed, half-glow"),("latched","Latched socket: horseshoe clamp closed, warm gold check-horseshoe glyph, soft glow, locked look")],
    "Chunky rounded floor dock socket shaped like a friendly brass horseshoe plate with an inset bay for a crate, polarity glyph guide, two latch arms and rounded corner rivets; empty/occupied/latched states read by latch arm and check shape, not colour; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, surface #263A66, mint #65E0A3, ink #050916.",
    "LVL-* socket goals, DM-003","Empty vs latched obvious by latch + check; fits crate footprint; transparent; no text.")
obj("AST-OBJ-005","Resolution Bridge Segment","TrackChain bridge segment OBJ-005","PNG","512x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("folded","Folded bridge segment: compact rounded brass-and-slate bridge module stacked like an accordion with link rings"),("extending","Extending bridge segment: segments unfolding horizontally with link arcs, partial walk surface, dust puffs"),("bridged","Bridged segment: full rounded walkable bridge plank with brass edge rails, linked-ring connections at both ends and a horseshoe check")],
    "Chunky rounded modular bridge segment for a magnetic chain bridge: brass-framed slate plank with rounded rivets, linked-ring connectors at each end and a walkable top with shallow bevel; friendly toy construction; no text.",
    "Palette: surface #263A66, brass #E7B24A, pale gold #FFE9A8, Azure #35C8FF, Crimson #FF5A4E, ink #050916.",
    "LVL-01-06, LVL-02-01/04, LVL-03-02/04","Folded/extended/bridged shapes clear; walkable top flat and continuous when bridged; transparent; no text.", composition="Side-view module centred horizontally, flat bottom aligned to baseline for track placement, transparent background")
obj("AST-OBJ-006","Core Pair Node","City core pair node OBJ-006","PNG","384x384 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH2",
    [("crimson_free","Crimson core node free: floating brass-rimmed core with + diamond face and soft ring"),("azure_free","Azure core node free: floating brass-rimmed core with − bar face and soft ring"),("paired","Paired state: two opposite cores linked by a small braided brass arc, + and − facing inward"),("seated","Seated state: pair locked onto two adjacent rounded seat pads with a warm braided chord and check glyph")],
    "Floating rounded core node for the floating city's magnetic heart: translucent glass-and-brass orb with a bright polarity core (+ diamond or − bar) inside a chunky rounded shell and soft ring halo; paired state shows two cores connected by a short braided arc; no text.",
    "Palette: brass #E7B24A, glass #FFD166, Crimson #FF5A4E, Azure #35C8FF, surface #263A66, ink #050916.",
    "LVL-02-06, LVL-04-03/05","Core glyph visible at 48 px; paired/seated states show connection; transparent; no text.")
obj("AST-OBJ-007","Resonance Lantern (checkpoint)","Checkpoint lantern OBJ-007","PNG","256x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("unlit","Unlit lantern: rounded brass post lantern with frosted blue-grey glass and sleepy flame-shape"),("lit","Lit lantern: warm amber-gold glow, tiny halo ring, lit flame shape, friendly safety beacon"),("echo_pulse","Echo pulse: lit lantern with a small Echo tri-ring shimmer in the glass and 3 soft motes")],
    "Chunky rounded checkpoint lantern: short brass post, wide friendly lantern housing with frosted glass, little cap and base rivets, warm gold light when lit; magical-cozy not gothic; no text.",
    "Palette: brass #E7B24A, bronze #C98A2B, frosted glass #8292B5, warm amber #FFD166, pale gold #FFE9A8, ink #050916.",
    "LVL-* checkpoints, DM-016 comfort","Unlit/lit read by flame+glow halo; readable at 48 px; transparent; no text.")
obj("AST-OBJ-008","Resonance Gate (exit)","Goal gate OBJ-008","PNG","384x384 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("dormant","Dormant gate: rounded brass arch with closed horseshoe door, dim slate panel, small requirement sockets along top"),("awake","Awake gate: open horseshoe arch, warm gold light inside, requirement sockets lit, gentle ring halo"),("entered","Entered gate: bright soft gold silhouette of Mags stepping through, arch glowing, celebratory star ring")],
    "Chunky rounded exit arch in the form of a friendly horseshoe magnet: brass pillars with rounded rivets, slate inner door with curved seam, little socket glyph row on top showing required goals; waking opens a warm gold opening; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, surface #324B80, ink #050916.",
    "LVL-* gates, DM-007","Awake vs dormant obvious at 64 px; arch reads as horseshoe magnet; transparent; no text.")
obj("AST-OBJ-009","Memory Echo (collectible)","Optional Echo collectible OBJ-009","PNG","256x256 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("hidden","Hidden/unrevealed Echo: faint tri-ring silhouette in frosted brass, soft closed lens, barely glowing"),("revealed","Revealed Echo: open brass tri-ring lens with warm gold core #FFD166 and azure/crimson inner arcs, ready to collect"),("collected","Collected Echo: small open tri-ring glyph card with check sparkle, calm glow")],
    "Memory Echo collectible: floating brass-rimmed tri-ring lens like a small compass/eye, translucent warm gold core with tiny azure and crimson arcs nested inside, friendly magical object, no face; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, warm gold #FFD166, Azure #35C8FF, Crimson #FF5A4E, ink #050916.",
    "LVL-* ECHO-01..24, SCR-JOURNAL-01","Tri-ring shape readable at 32 px; hidden vs revealed clear; transparent; no text.")
obj("AST-OBJ-010","Frayed Arc (hazard)","Soft-fail hazard OBJ-010","PNG","256x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH*",
    [("idle","Idle Frayed Arc: two rounded brass posts with a thin dim arc and calm triangle glyph"),("warning","Warning Frayed Arc: arc bends, amber triangle glyph pulses brighter with tick marks, 0.4 s tell"),("pulse","Pulse/active Frayed Arc: bright coral-and-amber arc jumping between posts, rounded zigzag shape, clear pattern, never a full-screen flash")],
    "Frayed Arc hazard: two chunky rounded brass-and-slate posts connected by a soft zigzag electrical arc, friendly rounded shapes, a clear triangle warning glyph on the posts, bright but not horror; no spikes, no fire, no text.",
    "Palette: brass #E7B24A, slate #324B80, amber #FFC857, coral #FF7A8A, pale gold #FFE9A8, ink #050916.",
    "LVL-01-04, LVL-02-06, LVL-03-01/06, LVL-04-*","Warning vs active clear by arc shape + triangle; no full-screen flash; transparent; no text.")
obj("AST-OBJ-011","Polarity Lock Gate","Polarity barrier OBJ-011","PNG","256x384 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH4",
    [("crimson_solid","Crimson-locked gate: rounded doorway membrane of Crimson #FF5A4E energy with a large + diamond sigil, solid shimmer, blocks Azure Mags"),("azure_solid","Azure-locked gate: rounded doorway membrane of Azure #35C8FF energy with a large − bar sigil, solid shimmer, blocks Crimson Mags"),("neutral_open","Open/passable state: membrane split in the middle into two soft curtains, sigil dim, clear path through")],
    "Polarity Lock Gate: tall rounded doorway frame in chunky brass and slate, filled with a gentle patterned energy membrane carrying a large + diamond or − bar sigil; open state splits like soft curtains; friendly toy force-field, not a sci-fi laser wall; no text.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, brass #E7B24A, surface #324B80, ink #050916.",
    "LVL-04-01/03/05/06","+ diamond / − bar sigil large and readable; open vs closed obvious; transparent; no text.")
obj("AST-OBJ-012","Sleeper Component","Four missing Sleeper parts OBJ-012","PNG","256x256 px per state","centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH3",
    [("cmp_a","Component A: rounded brass gear-heart with Crimson + diamond key notch and warm pin"),("cmp_b","Component B: rounded slate-blue piston-bell with Azure − bar key notch and spring"),("cmp_c","Component C: rounded brass coil-lens with Crimson + diamond key notch and glass ring"),("cmp_d","Component D: rounded bronze counterweight-petal with Azure − bar key notch and friendly rivet pattern")],
    "Chunky rounded missing machine component for the Sleeper, each piece a friendly toy-like mechanical part (gear-heart, piston-bell, coil-lens, counterweight-petal) with brass rivets, one polarity key-notch (+ diamond or − bar), warm highlights, clearly part of a gentle giant; no text.",
    "Palette: brass #E7B24A, bronze #C98A2B, slate #324B80, Crimson #FF5A4E, Azure #35C8FF, pale gold #FFE9A8, ink #050916.",
    "LVL-03-05","Each component distinct silhouette; key-notch polarity glyph visible; fits 128 px; transparent; no text.")
obj("AST-OBJ-013","Harmony Seat","Pair soul seat OBJ-013","PNG","256x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH2",
    [("empty","Empty Harmony Seat: small rounded brass-rimmed floor pad with a gentle key-slot glyph, empty and inviting"),("occupied","Occupied seat: pad glowing softly under a seated soul silhouette, key-slot filled, calm ring"),("resonant","Resonant pair state: two adjacent seats linked by a warm braided chord/note glyph, both lit, check emblem")],
    "Chunky rounded floor seat pad for a Magnet Soul: brass rim, soft indigo cushion, a musical chord glyph embossed on the front like two linked notes, friendly low profile so characters sit on top; no text.",
    "Palette: brass #E7B24A, indigo #263A66, warm gold #FFD166, Azure #35C8FF, Crimson #FF5A4E, ink #050916.",
    "LVL-02-04, LVL-04-03","Seat top clean for character sprite overlap; chord glyph visible; resonant pair state linked; transparent; no text.")
obj("AST-OBJ-014","Cloud Cradle","Relax safety catch band OBJ-014","PNG","512x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH1",
    [("idle","Idle Cloud Cradle: soft rounded cloud-bumper band with brass trim and gentle sleeping face-less puff"),("catching","Catching state: soft cloud cup gently lifting a tiny Mags silhouette, warm safety ring, kind and cushiony")],
    "Soft rounded cloud-sea safety cradle: puffy layered cloud band with brass trim and a gentle cushion bowl shape, warm and welcoming like a toy cloud, not scary; no face, no text.",
    "Palette: cloud #B8C7E6, pale frost #F4F7FF, sky #324B80, brass #E7B24A, ink #050916.",
    "LVL-01-05, LVL-02-05, LVL-03-03, LVL-04-04","Cloud reads as soft safe catcher; transparent; no text.")
obj("AST-OBJ-015","Moving Magnetic Platform","Moving anchor platform OBJ-015","PNG","384x128 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH2",
    [("crimson","Crimson moving platform: rounded brass-framed rail platform with Crimson enamel side panel and + diamond glyph"),("azure","Azure moving platform: rounded brass-framed rail platform with Azure enamel side panel and − bar glyph")],
    "Chunky rounded moving platform on a brass rail, wide safe top surface, rounded bumper ends, polarity enamel panel on the side with + diamond or − bar glyph, small rail wheels; toy-like and sturdy; no text.",
    "Palette: brass #E7B24A, surface #263A66, Crimson #FF5A4E, Azure #35C8FF, ink #050916.",
    "LVL-02-05","Top surface flat and wide enough for Mags; polarity glyph side-visible; transparent; no text.")
obj("AST-OBJ-016","Shy Perch Switch","Lark goal perch OBJ-016","PNG","192x192 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH1",
    [("empty","Empty perch switch: rounded brass perch bar on a little stand with a dim horseshoe switch glyph"),("occupied","Occupied perch: perch glowing softly with a small Lark silhouette and lit note-ring, switch closed with check")],
    "Chunky rounded bird perch switch for Lark: short brass stand, smooth rounded perch bar, a small horseshoe switch emblem on the base that lights when occupied, friendly and light; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, Azure #35C8FF, surface #263A66, ink #050916.",
    "LVL-01-03, LVL-02-03, LVL-04-03","Perch bar clean for Lark sprite; occupied state clear by note-ring/check; transparent; no text.")
obj("AST-OBJ-017","Null Field","Field suppressor zone OBJ-017","PNG","512x512 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bijlinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH3".replace("bijlinear","bilinear"),
    [("active","Active Null Field dome: translucent cool grey-blue dome with soft concentric field rings, a rounded crossed-magnet glyph at front and calm boundary rim"),("suppressed","Suppressed state: dome with dim rings and small inactive magnet glyph, boundary rim still readable")],
    "Soft rounded Null Field dome: translucent frosted grey-blue bubble with gentle concentric ripple lines, chunky brass boundary posts with a rounded crossed-magnet glyph (magnet with a soft diagonal band) meaning magnetism is paused; calm, not a prison; no text.",
    "Palette: frost #B8C7E6, slate #324B80, deep indigo #1D2B4F, brass #E7B24A, ink #050916.",
    "LVL-03-06","Dome translucent so Mags/objects remain readable; crossed-magnet glyph clear; transparent outside; no text.", composition="Side-view dome centred with flat base at bottom, wide transparent centre, full shape inside canvas")
obj("AST-OBJ-018","Tuning Dais","Safe pad inside Null Field OBJ-018","PNG","384x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH3",
    [("inactive","Inactive Tuning Dais: low rounded brass-rimmed pad with a dim tuning-fork/horseshoe glyph and calm socket"),("active","Active Tuning Dais: pad ring glowing warm brass-gold, glyph lit, small 2.5 m safety ring hint around edge")],
    "Low chunky rounded tuning dais pad with brass rim, slate cushion top and an embossed tuning-fork/horseshoe glyph on the front; active state adds a warm brass-gold ring; friendly and inviting; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, surface #263A66, Azure #35C8FF, ink #050916.",
    "LVL-03-06","Active vs inactive obvious by lit ring; safe to stand on; transparent; no text.")
obj("AST-OBJ-019","Choice Dais","Final choice platform OBJ-019","PNG","384x256 px per state","bottom-centre",
    "sRGB, PNG-32 alpha, bilinear, mipmaps off, PPU 100, single sprite, atlas atlas_objects_CH4",
    [("dormant","Dormant Choice Dais: low round brass-and-indigo dais with three dim interlocking rings (converge, spread, braid) on top"),("ready","Ready Choice Dais: three rings glowing warm gold, azure and crimson in a braided triangle, soft upward rise, clear focal point")],
    "Chunky low circular choice dais for the First Engine chamber: brass rim, indigo glass top with three embossed interlocking rounded rings (pull, repel, balance), four small corner lanterns; ready state lights the rings and raises a soft glow; majestic but friendly; no text.",
    "Palette: brass #E7B24A, indigo #263A66, warm gold #FFD166, Azure #35C8FF, Crimson #FF5A4E, ink #050916.",
    "LVL-04-06","Three ring motifs visible; ready state clear; Mags can stand on top; transparent; no text.")

# ---------------------------------------------------------------- Worlds (16)
WORLDS = [
 ("AST-WLD-001","CH-01 Cinderworks — far layer","CH-01 far parallax background: dusk-indigo sky over distant rounded factory skyline, tall chimneys, faint floating fragments and soft stars, very faint red/blue Lattice filaments; painted 2.5D depth, soft atmospheric falloff.","CH-01 Cinderworks","LVL-01-01..06; SCR-MENU-01; SCR-MAP-01 CH-01","Far layer darkest/softest; no gameplay objects; 10% side bleed for 21:9; no text."),
 ("AST-WLD-002","CH-01 Cinderworks — mid layer","CH-01 mid parallax layer: floating rounded brass gears, furnace stacks and big warm-lit foundry windows at medium depth, soft steam puffs, big chunky industrial shapes.","CH-01 Cinderworks","LVL-01-01..06","Mid layer medium contrast; structures rounded/toy-like; no characters/gameplay; no text."),
 ("AST-WLD-003","CH-01 Cinderworks — near layer","CH-01 near parallax layer behind gameplay plane: rounded foundry catwalk arches, railings, big gear housings and lantern pools, cool slate plus warm brass lanterns.","CH-01 Cinderworks","LVL-01-01..06","Near layer readable but darker than gameplay sprites; central play space uncluttered; no text."),
 ("AST-WLD-004","CH-01 Cinderworks — foreground layer","CH-01 foreground framing layer: soft out-of-focus hanging chains, rounded cables and warm ember motes at top/bottom/side edges, transparent centre, low opacity for depth.","CH-01 Cinderworks","LVL-01-01..06","Foreground only at edges; central 70% clear; alpha PNG; low opacity; no text."),
 ("AST-WLD-005","CH-02 Driftmarket — far layer","CH-02 far parallax background: vast dusk cloud sea with distant floating island silhouettes, pale rising moon, warm/cool horizon gradient, tiny far lantern strings.","CH-02 Driftmarket","LVL-02-01..06; SCR-MAP-01 CH-02","Far layer soft; wide sky; 10% side bleed; no text."),
 ("AST-WLD-006","CH-02 Driftmarket — mid layer","CH-02 mid parallax layer: cluster of cheerful floating market spires and stalls with coral #FF8A5B and teal #35C8FF awnings, sagging lantern strings, tiny decorative birds.","CH-02 Driftmarket","LVL-02-01..06","Friendly rounded bazaar; lantern strings read; no characters/gameplay; no text."),
 ("AST-WLD-007","CH-02 Driftmarket — near layer","CH-02 near parallax layer behind gameplay: rounded bridge posts, striped awnings, hanging lanterns, glowing shop windows and soft cloud reflection.","CH-02 Driftmarket","LVL-02-01..06","Near layer darker than foreground sprites; walk paths visually distinct; no text."),
 ("AST-WLD-008","CH-02 Driftmarket — foreground layer","CH-02 foreground framing: drifting lantern petals and warm ribbon lights at edges, transparent centre, low opacity.","CH-02 Driftmarket","LVL-02-01..06","Edges only; central 70% clear; alpha; low opacity; no text."),
 ("AST-WLD-009","CH-03 Far Reaches — far layer","CH-03 far parallax background: cold star field with soft teal-green aurora ribbons, distant snowy floating mountains, faint constellation lines; calm, no fast strobe.","CH-03 Far Reaches","LVL-03-01..06; SCR-MAP-01 CH-03","No strobing; aurora soft; 10% side bleed; far layer; no text."),
 ("AST-WLD-010","CH-03 Far Reaches — mid layer","CH-03 mid parallax layer: tall rounded archive towers, tilted bookshelves and frosted glass observatory domes on snowy floating shards, tiny warm windows, soft snow.","CH-03 Far Reaches","LVL-03-01..06","Warm windows contrast cold sky; rounded architecture; no gameplay/characters; no text."),
 ("AST-WLD-011","CH-03 Far Reaches — near layer","CH-03 near parallax layer behind gameplay: broken rounded archive shelves, brass telescope, frosted railing, warm lantern pools on snow.","CH-03 Far Reaches","LVL-03-01..06","Snowy blue-grey backdrop with enough contrast for gameplay; no text."),
 ("AST-WLD-012","CH-03 Far Reaches — foreground layer","CH-03 foreground framing: soft snowflakes and drifting paper scraps at edges, transparent centre, low opacity.","CH-03 Far Reaches","LVL-03-01..06","Edges only; central clear; alpha; low opacity; no text."),
 ("AST-WLD-013","CH-04 Undercore — far layer","CH-04 far parallax background: vast deep engine chamber with colossal concentric brass rings, amber #E7B24A and indigo glow, tiny distant lanterns, slow breathing sense of scale.","CH-04 Undercore","LVL-04-01..06; SCR-MAP-01 CH-04","Awe-filled but not scary; rings concentric; gentle glow; 10% side bleed; no text."),
 ("AST-WLD-014","CH-04 Undercore — mid layer","CH-04 mid parallax layer: giant rounded engine pillars and coiled brass conduits, warm core glow, soft rising heat motes, chunky toy-like machinery.","CH-04 Undercore","LVL-04-01..06","Rounded pillars; no sharp blades; contrast behind gameplay; no text."),
 ("AST-WLD-015","CH-04 Undercore — near layer","CH-04 near parallax layer behind gameplay: engraved gear platforms, brass railings and lantern posts, soft gold reflections on slate, warm pools of light.","CH-04 Undercore","LVL-04-01..06","Gameplay paths distinct; near layer darker; no text."),
 ("AST-WLD-016","CH-04 Undercore — foreground layer","CH-04 foreground framing: drifting warm gold sparks and soft dark rounded gear silhouettes at edges, transparent centre, low opacity.","CH-04 Undercore","LVL-04-01..06","Edges only; central 70% clear; alpha; low opacity; no text."),
]
WPALS = {
 "CH-01 Cinderworks":"Palette: dusk indigo #0B1020/#14213D sky, foundry slate #263A66, warm brass #E7B24A, lantern amber #FFD166, Crimson #FF5A4E, Azure #35C8FF filaments, ink #050916.",
 "CH-02 Driftmarket":"Palette: dusk sky #14213D to #324B80, cloud-sea lavender #8292B5, coral awnings #FF8A5B, teal #35C8FF, brass #E7B24A, lantern #FFD166.",
 "CH-03 Far Reaches":"Palette: deep navy #0B1020/#14213D, frost #B8C7E6/#F4F7FF, steel blue #324B80, aurora teal #65E0A3, warm lantern #FFD166, brass #E7B24A.",
 "CH-04 Undercore":"Palette: deep indigo #0B1020, charcoal #1D2B4F/#263A66, engine bronze #E7B24A, gold glow #FFD166/#FFE9A8, Crimson #FF5A4E, Azure #35C8FF, ink #050916.",
}
for aid, name, desc, world, used, acc in WORLDS:
    layer = name.split(" — ")[1]
    alpha = "transparent PNG" if "foreground" in layer else "opaque PNG"
    add(aid, name, "World", f"{world} {layer} for 2.5D side-view parallax", "rendered_sprite", "PNG", "2304x1080 px (1920x1080 safe 16:9 centre + 192 px bleed each side for 21:9)", "bottom-left (parallax layer)",
        f"sRGB, {alpha}, bilinear, mipmaps optional, PPU 100, no atlas (large layer), no 9-slice", [(None,"single background layer")],
        desc, WPALS[world], used, acc, avoid="No baked text, no characters from the cast, no gameplay objects (crates/anchors/gates), no photorealism, no horror/gore, no sharp aggressive spikes, no watermark/signature, no UI, no existing IP.",
        slicing="N/A — single large layer", sorting="Per screens-and-ui.md §10 layer order", composition="Side-view 16:9 parallax layer, 1920x1080 safe composition with 10% left/right bleed, horizon/depth consistent, no gameplay plane objects")

# ---------------------------------------------------------------- VFX (12 base, 17 outputs)
def vfx(id, name, purpose, fmt, size, imp, variants, base_prompt, palette, used_in, acceptance, pivot="centre"):
    add(id, name, "VFX", purpose, "vfx", fmt, size, pivot, imp, variants, base_prompt, palette, used_in, acceptance, avoid="No baked text, no full-screen white flash, no harsh red alarm, no gore, no gambling/coin imagery, no photorealism, no watermark.", slicing="N/A — VFX sprite/sequence", sorting="VFX layer 45")

vfx("AST-VFX-001","Magnet tether line","Tether between Mags and target (MECH-003)","PNG","512x64 px per state","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite strip, no atlas",
    [("pull","pull tether: brass-gold line with azure arrowheads flowing toward Mags and a warm core"),("push","push tether: brass-gold line with crimson arrowheads flowing away from Mags and a brighter outer ring"),("strain","strain tether: line pinched in middle with small amber notch ticks, still friendly")],
    "Clean rounded energy tether ribbon, 6 px core with 10 px soft glow, repeating chevron arrows along the line, end caps as small polarity rings; readable over bright/dark backgrounds; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, Azure #35C8FF, Crimson #FF5A4E, ink #050916.",
    "SCR-GAME-01, MECH-003/005","Arrow direction readable at 0.5x length; glows soft; no text; horizontal seamless tiling.")
vfx("AST-VFX-002","Polarity swap ring","Mags switch burst (MECH-002)","PNG","256x256 px per state","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [("crimson","Crimson swap ring: warm expanding ring from Crimson #FF5A4E to pale gold #FFE9A8 with 6 tiny + diamond sparks"),("azure","Azure swap ring: cool expanding ring from Azure #35C8FF to frost #F4F7FF with 6 tiny − bar sparks")],
    "Rounded expanding energy ring with a 6 px soft core and 4 outer tick sparks, small inner polarity glyph at centre, clean and luminous; no text.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, pale gold #FFE9A8, ink #050916.",
    "SCR-GAME-01, DM-021","Ring centre transparent when composited; +/− glyph distinct; no text.")
vfx("AST-VFX-003","Grip strain sparks","Tether strain/break tell (MECH-003)","PNG","128x128 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single strain burst")],
    "Small cluster of 5 rounded amber-gold tick sparks and a tiny pinched-ring symbol, gentle not explosive; no text.",
    "Palette: amber #FFC857, gold #FFD166, ink #050916.","SCR-GAME-01, break grace","Reads at 32 px; not harsh; transparent; no text.")
vfx("AST-VFX-004","Dock latch burst","Dock/latch feedback (OBJ-004)","PNG","256x256 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single latch spark burst")],
    "10 rounded brass-gold wedge sparks and one embossed horseshoe latch icon popping outward, 4-layer glow, clean; no text.",
    "Palette: brass #E7B24A, pale gold #FFE9A8, ink #050916.","SCR-GAME-01, DM-003","10 distinct wedges; latch icon legible; no text.")
vfx("AST-VFX-005","Chain link burst","Chain link/relay feedback (OBJ-003)","PNG","256x256 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single chain link burst")],
    "Three rounded linked rings lighting in sequence with 8 small brass sparks and a soft braided arc; no text.",
    "Palette: brass #E7B24A, gold #FFD166, Azure #35C8FF, ink #050916.","SCR-GAME-01, DM-004/005","Three linked rings legible; no text.")
vfx("AST-VFX-006","Echo collect burst","Memory Echo pickup (OBJ-009)","PNG","256x256 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single Echo collect burst")],
    "Tri-ring lens opening into a warm gold bloom of 16 rounded wedges, tiny azure/crimson inner arcs, soft sparkle trail; no text.",
    "Palette: brass #E7B24A, gold #FFD166, pale gold #FFE9A8, Azure #35C8FF, Crimson #FF5A4E, ink #050916.","SCR-GAME-01, DM-010","Tri-ring readable; no full-screen flash; no text.")
vfx("AST-VFX-007","Rewind wisp","Rewind transition wisp (DM-016)","PNG","256x256 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single rewind wisp")],
    "Soft ribbon of 4 rounded azure/brass wisps curling back toward a tiny lantern glyph, gentle and airy, not smoke/horror; no text.",
    "Palette: Azure #35C8FF, pale gold #FFE9A8, brass #E7B24A, ink #050916.","SCR-FAIL-01, DM-016","Soft not smoky/creepy; transparent; no text.")
vfx("AST-VFX-008","Dust motes","Landing/foreground dust particles","PNG","128x128 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single dust mote sheet")],
    "Four small rounded dust puff clouds in warm grey-brass, soft opacity, tiny motes; no text.",
    "Palette: frost #B8C7E6, brass #E7B24A, ink #050916.","SCR-GAME-01, DM-001/022","Soft; no harsh edges; no text.")
vfx("AST-VFX-009","Lantern glow","Checkpoint/ambient lantern halo","PNG","256x256 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single lantern halo")],
    "Warm amber-gold radial halo with 2 soft concentric rounded rings, transparent centre, gentle falloff, no hard rays; no text.",
    "Palette: gold #FFD166, amber #FFC857, pale gold #FFE9A8.","SCR-GAME-01, OBJ-007","Soft falloff; no banding; transparent centre; no text.")
vfx("AST-VFX-010","Full Bloom particle burst","Combo step 6 / milestone particles","PNG","512x512 px, transparent PNG","sRGB, PNG-32 alpha, bilinear, no mipmaps, PPU 100, sprite, no atlas",
    [(None,"single 48-wedge bloom sheet")],
    "Pale-gold three-orbit particle burst with 48 rounded wedge sparks arranged in three concentric orbits and a soft hollow centre, no white full-screen flash, 4-layer glow; no text.",
    "Palette: pale gold #FFE9A8, gold #FFD166, brass #E7B24A, ink #050916.","SCR-GAME-01, SCR-RESULT-01, DM-007..019","Hollow centre; no full-screen white; 48 distinct wedges; no text.")
vfx("AST-VFX-011","Cloud sea strip","Lower cloud-sea backdrop / relax bottom band","PNG","1920x540 px, opaque PNG","sRGB, PNG-32, bilinear, mipmaps optional, PPU 100, no atlas",
    [(None,"single cloud sea strip")],
    "Wide soft cloud sea band with rounded layered puffs in frost, lavender and deep indigo shadows, gentle warm lantern glow from above, no horizon land; no text.",
    "Palette: cloud #B8C7E6, frost #F4F7FF, lavender #8292B5, sky #14213D, warm glow #FFD166.","SCR-GAME-01 lower rooms, DM-016","Horizontal seamless; soft layers; no text.")
vfx("AST-VFX-012","Ending Lattice thread overlay","Epilogue visual overlay for endings EPI-001..003","PNG","1920x1080 px per state, transparent PNG","sRGB, PNG-32 alpha, bilinear, mipmaps optional, PPU 100, no atlas",
    [("pull","One Pull overlay: all threads converge to one warm gold hub above the horizon, translucent over ending art"),("repel","Many Repels overlay: threads arc apart into clean spaced red/blue orbits with clear gaps, translucent"),("balanced","Many Poles overlay: alternating crimson/azure/gold threads braid into paired chords connecting islands, translucent")],
    "Luminous Lattice thread overlay of rounded braided energy lines with soft glow, transparent background, no text; converges, spaces or braids according to state.",
    "Palette: Crimson #FF5A4E, Azure #35C8FF, gold #FFD166/#FFE9A8, brass #E7B24A.","SCR-END-01 EPI-001..003, DM-019/020","Thread pattern matches ending (converge/space/braid); centre stays transparent for art; no text.")

# ---------------------------------------------------------------- Fonts (source-only)
FONTS = [
 ("AST-FONT-001","Baloo 2","Display font family (weights 700, 800)","SIL Open Font License 1.1 — Google Fonts; source-only, do not generate","TTF/OTF + TextMeshPro SDF asset; 64/40/28 px sizes per type scale","All headings, title, room names, numerals; fallback Segoe UI Bold"),
 ("AST-FONT-002","Atkinson Hyperlegible","Body/UI font family (weights 400, 700)","SIL Open Font License 1.1 — Google Fonts; source-only, do not generate","TTF/OTF + TextMeshPro SDF asset; 28/24/20 px sizes per type scale","Body, captions, prompts, buttons, settings; fallback Segoe UI / Arial"),
]

# ---------------------------------------------------------------- Store / launch assets (13)
STORE = []

def st(id, name, category, target, prompt, used_in, acceptance, avoid="No fake UI, no fabricated features, no ads/purchase prompts, no slot/gambling imagery, no existing IP, no watermark/signature, no misleading gameplay, no guaranteed claims in image text, no full-screen white flash."):
    STORE.append(dict(id=id, name=name, category=category, target=target, prompt=prompt, used_in=used_in, acceptance=acceptance, avoid=avoid))

STORE_PAL = "Palette: deep indigo #0B1020, sky #14213D, surface #263A66, brass #E7B24A, pale gold #FFE9A8, Crimson #FF5A4E, Azure #35C8FF, ink #050916."
st("STORE-01","Steam Main Capsule","Store","616x353 px PNG/JPG (master 1232x706 exported to 616x353; verify current Steam size)","Store main capsule: Mags in foreground pulling a glowing Azure tether to a shy smiling Lark while repelling a Crimson crate toward a broken floating bridge; background of Ferrum floating islands threaded by braided red/blue/gold Lattice lines, brass lanterns, warm dusk sky; logo lockup AST-BRAND-002 composited in top-left third, readable at small size; no fabricated UI, no text besides brand logo. "+STORE_PAL,"Steam store page main capsule","Logo spelling exact; Mags and Lark clear at 308 px wide; no fake in-game UI; contrast strong; no misleading features.")
st("STORE-02","Steam Small Capsule","Store","231x87 px PNG/JPG (verify current Steam size)","Small capsule: tight close-up of Mags's smiling half-crimson/half-azure face with + and − enamel glyphs, a brass horseshoe magnet and a single Lark feather silhouette behind, deep indigo background with faint braided Lattice lines, brand mark only if legible at 231 px; no other text. "+STORE_PAL,"Steam small capsule / library list","Mags face readable at 231 px; no muddy detail; no fake UI; no unreadable text.")
st("STORE-03","Steam Header Capsule","Store","460x215 px PNG/JPG (verify current Steam size)","Header capsule: horizontal key scene — Mags on a floating brass gear bridge with Lark, Nim and Orla on neighbouring floating lantern islands, red/blue threads braiding them, Rivet and Vey small in background, logo lockup AST-BRAND-002 on the left third; no fabricated UI. "+STORE_PAL,"Steam header / library page","All main characters identifiable; logo legible; composition works at 460x215; no fake UI.")
st("STORE-04","Steam Library Hero","Store","3840x1240 px PNG/JPG (verify current Steam size)","Library hero panoramic: high-resolution wide vista of Ferrum — four floating regions from left to right (Cinderworks warm foundry, Driftmarket lantern bustle, Far Reaches aurora archive, Undercore gold engine rings) linked by a braided Lattice of red/blue/gold threads across a dusk sky, tiny Mags and friends as warm silhouettes on a central bridge; clean upper-middle area for library logo overlay; no text baked. "+STORE_PAL,"Steam library hero background","3840x1240 exact; no logo/text baked; four regions distinct; warm cohesive palette.")
st("STORE-05","Steam Library Logo","Store","1280x720 px PNG with alpha (verify current Steam size)","Library logo tile: AST-BRAND-002 logo lockup centred on transparent background with the small horseshoe magnet emblem above, pale gold and brass bevels, ink outline, soft shadow, no extra text. "+STORE_PAL,"Steam library logo overlay","Transparent background; logo correct spelling; readable at 640 px wide; no extra text.")
st("STORE-06","Screenshot composition 01 — First pull (capture guide)","Store","1920x1080 px PNG (capture from final build; prompt is a composition guide)","Composition guide for screenshot 01: establish Mags in `LVL-01-01` using an Azure tether to pull a Crimson crate toward a dock socket, clear polarity glyphs, foundry background layers, Echo on a visible ledge, HUD showing goal counter and Echo chip; bright readable thumbnail; capture real gameplay in final build, do not generate fake UI. "+STORE_PAL,"Store screenshot 1 (hook: pull/push rule)","Real build capture replaces guide; HUD honest; Mags and crate readable in thumbnail; no fabricated UI.")
st("STORE-07","Screenshot composition 02 — Two Who Repel (capture guide)","Store","1920x1080 px PNG (capture from final build)","Composition guide for screenshot 02: `LVL-02-04` with Nim seated and Orla approaching her Harmony Seat, Mags glowing Crimson, braided note arcs between seats, floating market background, HUD goal counter `1 of 3`; warm relatable character moment; capture real gameplay. "+STORE_PAL,"Store screenshot 2 (Magnet Souls/relatedness)","Real build capture; both souls readable; no fabricated UI; shows actual puzzle.")
st("STORE-08","Screenshot composition 03 — Hang-Time (capture guide)","Store","1920x1080 px PNG (capture from final build)","Composition guide for screenshot 03: `LVL-01-04` Mags zipping along a brass tether toward a Crimson zip anchor high in the foundry shaft, another anchor and the dock objective visible below, Frayed Arc warning triangle clear, dynamic vertical composition; capture real gameplay. "+STORE_PAL,"Store screenshot 3 (Magnet Ride traversal)","Real build capture; anchor and tether readable; no fake UI; shows actual level geometry.")
st("STORE-09","Screenshot composition 04 — Chain of Quiet Bridges (capture guide)","Store","1920x1080 px PNG (capture from final build)","Composition guide for screenshot 04: `LVL-03-04` two linked bridge chains with relay rings, Mags pulling one chain while the heavy bridge extends across a snowy archive gap, blue/orange tension bars, Echo ledge above; capture real gameplay. "+STORE_PAL,"Store screenshot 4 (chain magnetism)","Real build capture; chain relationship readable; no fabricated UI.")
st("STORE-10","Screenshot composition 05 — City of Cores (capture guide)","Store","1920x1080 px PNG (capture from final build)","Composition guide for screenshot 05: `LVL-02-06` Driftmarket city cores braiding in two opposite pairs, islands aligning in background, lanterns lighting street strings, Mags small in foreground for scale; capture real gameplay. "+STORE_PAL,"Store screenshot 5 (world scale/spectacle)","Real build capture; core pairs readable; no fake UI; no misleading extra features.")
st("STORE-11","Screenshot composition 06 — The Last Polarity (capture guide)","Store","1920x1080 px PNG (capture from final build)","Composition guide for screenshot 06: `LVL-04-06` Undercore engine chamber with three engine cores docked, brass rings glowing, Choice Dais ready in foreground, all three choice sigils visible as world rings; avoid showing ending spoilers; capture real gameplay. "+STORE_PAL,"Store screenshot 6 (climax/final choice)","Real build capture; no ending spoilers; choice rings readable; no fabricated UI.")
st("STORE-12","Trailer storyboard and thumbnail","Store","1920x1080 px PNG thumbnail + 25-second 1920x1080 30 fps MP4 storyboard guide","Trailer thumbnail/storyboard guide: 25-second structure — 0-3 s Mags flips polarity and a crate reverses direction with a clear tether snap; 3-8 s Lark perches and Nim/Orla seat together; 8-14 s anchor ride, chain bridge and city cores bloom; 14-20 s Undercore engine and three choice sigils; 20-25 s logo AST-BRAND-002 on warm sky with tagline text overlay `Sometimes the way forward is a gentle push.`; thumbnail uses key art AST-BRAND-004 with logo; all gameplay footage captured from final build. "+STORE_PAL,"Steam trailer, store page thumbnail","Hook in first 3 seconds; real gameplay only; no fake features or fake reviews; tagline not a guaranteed claim; thumbnail readable at 320 px.")
st("STORE-13","Promo key art poster","Store","1200x1600 px PNG (press/poster)","Promotional poster: vertical composition of Mags at centre on a floating brass gear, one hand pulling Lark close, one hand pushing a crate toward a reconnecting bridge, Nim & Orla seated on floating seats above, Rivet and Vey on lantern balconies, vast braided red/blue/gold Lattice threads weaving four floating regions into a heart-like spiral, dusk sky, title lockup AST-BRAND-002 at top, tagline `Sometimes the way forward is a gentle push.` at bottom; no fake UI, no review quotes. "+STORE_PAL,"Press kit, poster, store promotional art","Vertical composition; all cast recognizable; tagline exact and not a guarantee; no fake UI/reviews; logo legible.")

# Sanity / coverage expected visual IDs helper
def visual_output_ids():
    out=[]
    for a in ASSETS:
        vs=a["variants"]
        if len(vs)==1:
            out.append(a["id"])
        else:
            for suf,_ in vs:
                out.append(f"{a['id']}-{suf}")
    return out

assert len(ASSETS)==117, f"expected 117 base visual assets, got {len(ASSETS)}"
assert len(visual_output_ids())==236, f"expected 236 visual outputs, got {len(visual_output_ids())}"
assert len(STORE)==13 and len(FONTS)==2

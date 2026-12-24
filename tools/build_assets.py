#!/usr/bin/env python3
"""Build asset register, art-assets.md supporting data, and asset-engine.md prompt pack for Magnet Jam."""
from __future__ import annotations
import csv
from pathlib import Path
from spec_assets import ASSETS, STORE, FONTS, visual_output_ids
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"
DATA.mkdir(parents=True, exist_ok=True)

STYLE_COMMON = ("STYLE ANCHOR: tactile, luminous, cozy-industrial, handcrafted, hopeful 2.5D game art; deliver a 2D game asset with soft 3D-like depth, not a 3D scene render; one fixed light source from the top-left at 45 degrees with lit top-left edge highlight and shaded bottom-right side; 4 visual layers (soft cast shadow, body, highlight/inner detail, rim light); rounded bevel/extrusion detail with a 3-stop gradient and gentle gloss; 5 px dark ink #050916 outline with a 2 px inner contour where the format allows; soft drop shadow offset +4 px x / +8 px y, blur 16 px, 35% opacity #050916; rounded tactile shapes; no flat unshaded final fills.")
STYLE_WORLD = ("STYLE ANCHOR: tactile, luminous, cozy-industrial, handcrafted, hopeful 2.5D painted parallax background with layered depth; fixed light from the top-left at 45 degrees with lit top-left edges and shaded bottom-right forms; 3-4 depth layers inside the painting; rounded toy-like architecture with bevels, 3-stop gradients, subtle grain and soft shadow grounding; 2D painted background with soft 3D-like depth, not a 3D scene render; no flat unshaded shapes.")
STYLE_UI = ("STYLE ANCHOR: tactile, luminous, cozy-industrial, handcrafted, hopeful 2.5D game UI; chunky rounded tactile component with soft 3D-like depth, not a flat vector rectangle; fixed light from the top-left at 45 degrees with lit top-left bevel highlight and shaded bottom-right lip; 4 visual layers (soft cast shadow, body, highlight/inner detail, rim light); raised bevel/extrusion height per the asset size and state; 3-stop gradient and gentle gloss; 5 px dark ink #050916 outline with 2 px inner contour; soft drop shadow in the direction away from the light; consistent component family; no baked text (TextMeshPro renders all labels).")


def style_for(category: str) -> str:
    if category in ("World",):
        return STYLE_WORLD
    if category in ("UI", "Icon", "Branding") or category == "Store":
        return STYLE_UI
    return STYLE_COMMON


def visual_rows():
    rows = []
    for a in ASSETS:
        vs = a["variants"]
        for suf, desc in vs:
            out_id = a["id"] if len(vs) == 1 else f"{a['id']}-{suf}"
            target = f"{a['size']}; format {a['format']}; pivot {a['pivot']}; import {a['import_settings']}"
            prompt = (f"{a['base_prompt']} State/variant: {desc}. {a['palette']} Composition: {a['composition']}. "
                      f"Target output: {target}. Used in: {a['used_in']}. {style_for(a['category'])} "
                      f"Forbidden/negative: {a['avoid']}")
            rows.append(dict(
                id=out_id, category=a["category"], name=f"{a['name']} — {desc.split(':')[0].strip()}" if len(vs) > 1 else a["name"],
                target=target, used=a["used_in"], state=desc.split(":")[0].strip() if len(vs) > 1 else "single",
                prompt=prompt, avoid=a["avoid"], acceptance=a["acceptance"],
                batch=batch_for_visual(a["category"]),
            ))
    return rows


def batch_for_visual(cat: str) -> str:
    return {"Branding": "Batch 1 — Brand & UI", "UI": "Batch 1 — Brand & UI", "Icon": "Batch 1 — Brand & UI",
            "Character": "Batch 2 — Cast & Endings", "Ending": "Batch 2 — Cast & Endings",
            "Object": "Batch 3 — Objects, Worlds & VFX", "World": "Batch 3 — Objects, Worlds & VFX", "VFX": "Batch 3 — Objects, Worlds & VFX"}[cat]


def anim_rows():
    rows = []
    for a in ANIMS:
        target = (f"{a['frame_size']} per frame; {a['frames']} frames; {a['cols']} cols x {a['rows']} rows; PNG-32 alpha; "
                  f"{'seamless loop' if a['loop'] else 'one-shot'}; {a['dur']} ms per cycle")
        style = STYLE_WORLD if a["category"] == "World" else (STYLE_UI if a["category"] == "UI" else STYLE_COMMON)
        prompt = (f"Sprite-sheet animation — {a['target']} — trigger: {a['trigger']}. {a['desc']} "
                  f"Frame layout: {a['frames']} frames in {a['cols']} columns x {a['rows']} rows of {a['frame_size']} px cells, "
                  f"row-major left-to-right then top-to-bottom, each cell centred with transparent background; "
                  f"{'seamless loop' if a['loop'] else 'one-shot'} at {a['dur']} ms per cycle; easing {a['easing']}; "
                  f"layers: {a['layers']}. Used in: {a['used_in']}. {a['extra']} {style} "
                  f"Forbidden/negative: no text, no watermark or signature, no extra limbs, no cropped subject or cells, no off-palette colours, no photorealism, no UI outside the subject, no missing frames, no duplicate frame count.")
        rows.append(dict(id=a["id"], category=a["category"], name=f"{a['target']} — {a['trigger']}",
                         target=target, used=a["used_in"], state="loop" if a["loop"] else "one-shot",
                         prompt=prompt, acceptance=f"Sheet is exactly {a['cols']}x{a['rows']} cells of {a['frame_size']} px ({a['frames']} frames); {'seamless loop' if a['loop'] else 'one-shot'} in {a['dur']} ms; palette/lighting match the style anchor; transparent cell backgrounds; reduced-motion alternative defined in animation-audio.md; no text.",
                         avoid="no text, no watermark, no signature, no extra limbs, no cropping, no off-palette colours, no photorealism, no background outside cells",
                         batch="Batch 4 — Animation sheets"))
    return rows


def sfx_rows():
    rows = []
    for s in SFX:
        vs = s["variants"]
        for i, v in enumerate(vs):
            out_id = s["id"] if len(vs) == 1 else f"{s['id']}-{v}"
            vlabel = "single" if len(vs) == 1 else f"variant {v} ({i+1} of {len(vs)})"
            target = f"{s['length_ms']} ms, {'loop' if s['loop'] else 'one-shot'}, {len(vs)} variant(s), 48 kHz 24-bit WAV source / Ogg Vorbis in build, mix group {s['mix']}"
            prompt = (f"{s['category']} sound effect for Magnet Jam: {s['name']} — action/state: {s['action']}. {s['desc']} "
                      f"Target/character: {s['target']}. Timbre and instruments: {s['timbre']}. Tempo: {s['bpm']}. "
                      f"Key/note: {s['note']}. Duration: {s['length_ms']} ms; {'seamless loop from 0 ms to ' + str(s['length_ms']) + ' ms' if s['loop'] else 'one-shot, tail fades cleanly'}; "
                      f"pitch/frequency range: {s['pitch']}. Output: {vlabel}. Mix group: {s['mix']}; master target: -16 LUFS integrated, peaks below -1 dBTP, normalize, no clipping. "
                      f"Intended feeling: friendly, tactile, cozy-industrial, clear cause-and-effect. "
                      f"Avoid/negative: no spoken words or lyrics, no harsh alarm or punishing buzzer, no slot-machine/gambling sound, no gun/explosion/horror cliché, no copyrighted melody or existing game sound, no clipping, no long reverb tail that masks timing.")
            rows.append(dict(id=out_id, category="SFX", name=f"{s['name']} ({vlabel})", target=target, used=s["used"],
                             state=vlabel, prompt=prompt, avoid="no spoken words/lyrics, no harsh alarm/buzzer, no gambling/slot sound, no copyrighted melody, no clipping",
                             acceptance=f"Length {s['length_ms']} ms ±10 ms; peak < -1 dBTP and integrated mix target -16 LUFS; {len(vs)} variant(s) distinct; {'loop seam clean' if s['loop'] else 'tail ends cleanly'}; no clipping; matches described timbre.",
                             batch="Batch 5 — SFX"))
    return rows


def music_rows():
    rows = []
    for m in MUSIC:
        for layer, layerdesc in m["layers"]:
            out_id = f"{m['id']}-{layer}"
            target = f"{m['length']}, {m['bpm']} BPM, {m['key']}, 48 kHz stereo WAV source / Ogg Vorbis in build, layer {layer}"
            prompt = (f"Music cue stem for Magnet Jam: '{m['name']}' — layer '{layer}' of {len(m['layers'])}. Layer role/instrumentation: {layerdesc}. "
                      f"Plays when: {m['when']}. Mood/emotion: {m['mood']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; "
                      f"loop points: {m['loop_points']}; fade: {m['fade']}. Adaptive mixing: stems start together and layer by gameplay state as specified in animation-audio.md. "
                      f"Mix target: -16 LUFS integrated, peaks below -1 dBTP; master clean, no clipping. "
                      f"Avoid/negative: no lyrics or spoken vocals (wordless pads/choir only), no copyrighted melody, no harsh alarm, no slot/gambling motif, no horror stinger, no clipping, no abrupt loop seam.")
            rows.append(dict(id=out_id, category="MUS", name=f"{m['name']} — {layer}", target=target, used=m["used"],
                             state=layer, prompt=prompt, avoid="no lyrics/spoken vocals, no copyrighted melody, no harsh alarm, no gambling motif, no clipping",
                             acceptance=f"{len(m['layers'])} aligned stems; length {m['length']} at {m['bpm']} BPM in {m['key']}; seamless loop where specified; stems sum cleanly at -16 LUFS integrated / peaks < -1 dBTP; layer role audible.",
                             batch="Batch 6 — Music"))
    return rows


def store_rows():
    rows = []
    for s in STORE:
        prompt = (f"Store/launch key art for Magnet Jam: The Invisible Kingdom — {s['name']}. {s['prompt']} "
                  f"Target output: {s['target']}. Used in: {s['used_in']}. {STYLE_COMMON} "
                  f"Forbidden/negative: {s['avoid']}")
        rows.append(dict(id=s["id"], category="Store", name=s["name"], target=s["target"], used=s["used_in"],
                         state="single", prompt=prompt, avoid=s["avoid"], acceptance=s["acceptance"],
                         batch="Batch 7 — Store & launch"))
    return rows


VROWS = visual_rows()
AROWS = anim_rows()
SROWS = sfx_rows()
MROWS = music_rows()
TROWS = store_rows()

# ---------------------------------------------------------------- coverage checks
expected_visual = set(visual_output_ids())
expected_anim = {a["id"] for a in ANIMS}
expected_sfx = {s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}" for s in SFX for v in s["variants"]}
expected_music = {f"{m['id']}-{layer}" for m in MUSIC for layer, _ in m["layers"]}
expected_store = {s["id"] for s in STORE}
expected_all = expected_visual | expected_anim | expected_sfx | expected_music | expected_store

all_rows = VROWS + AROWS + SROWS + MROWS + TROWS
all_ids = [r["id"] for r in all_rows]
assert len(all_ids) == len(set(all_ids)), "duplicate asset-engine output IDs"
missing = expected_all - set(all_ids)
extra = set(all_ids) - expected_all
assert not missing, f"missing prompt IDs: {sorted(missing)[:10]}"
assert not extra, f"extra prompt IDs: {sorted(extra)[:10]}"

# prompt check: every visual/animation prompt carries style, palette, dimensions, no-placeholder
failures = []
for r in all_rows:
    p = r["prompt"]
    if "TEMP-ASSET" in p:
        failures.append((r["id"], "placeholder in prompt"))
    if r["category"] in ("Branding", "UI", "Icon", "Character", "Ending", "Object", "World", "VFX", "Store"):
        for token in ("top-left", "45 degrees", "Forbidden/negative"):
            if token not in p:
                failures.append((r["id"], f"missing {token}"))
    if r["category"] in ("SFX", "MUS"):
        for token in ("-16 LUFS", "-1 dBTP", "Avoid/negative"):
            if token not in p:
                failures.append((r["id"], f"missing {token}"))
    if not r["target"] or not r["acceptance"]:
        failures.append((r["id"], "missing target or acceptance"))
assert not failures, f"prompt check failures: {failures[:10]}"

# ---------------------------------------------------------------- asset-register.csv
REG_COLS = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
            "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
            "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
reg_path = DATA / "asset-register.csv"
with reg_path.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=REG_COLS)
    w.writeheader()
    for a in ASSETS:
        vs = a["variants"]
        var_names = ", ".join(f"{a['id']}-{suf}" for suf, _ in vs) if len(vs) > 1 else a["id"]
        w.writerow({
            "asset_id": a["id"], "name": a["name"], "category": a["category"], "purpose": a["purpose"],
            "dimension": a["dimension"], "representation": a["representation"], "format": a["format"], "size": a["size"],
            "pivot": a["pivot"], "import_settings": a["import_settings"], "variants": var_names,
            "licence": a["licence"], "source": a["source"],
            "generation_prompt": a["base_prompt"] + " Per-variant standalone prompts are in asset-engine.md: " + var_names + ".",
            "acceptance_check": a["acceptance"], "mesh": "N/A — 2D sprite/image", "rig": "N/A — 2D sprite/image",
            "lod": "N/A — 2D sprite/image", "collision": "N/A — visual only; gameplay colliders are data-driven (simulation.md)",
            "materials_or_textures": a["palette"], "slicing_or_atlas": a["slicing"], "sorting_or_occlusion": a["sorting"],
            "status": "Specified",
        })
    for fid, fname, fcat, flic, fspec, fused in FONTS:
        w.writerow({
            "asset_id": fid, "name": fname, "category": "Font", "purpose": fcat, "dimension": "N/A — typography",
            "representation": "other", "format": "TTF/OTF", "size": fspec.split(";")[0], "pivot": "N/A",
            "import_settings": "TextMeshPro SDF font asset, dynamic atlas, fallback Segoe UI", "variants": "Regular/Bold as specified",
            "licence": "SIL Open Font License 1.1", "source": flic,
            "generation_prompt": "Source-only — do not generate; see asset-engine.md source-only table and licence register.",
            "acceptance_check": "Glyph coverage for English/pseudo-locale; licence notice shipped; TMP SDF generated at required sizes; no missing glyphs.",
            "mesh": "N/A", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "N/A",
            "slicing_or_atlas": "N/A", "sorting_or_occlusion": "N/A", "status": "Specified",
        })
print(f"Wrote {reg_path} ({len(ASSETS)+len(FONTS)} rows)")

# ---------------------------------------------------------------- asset-engine.md
def esc(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


total_visual = len(VROWS)
total_anim = len(AROWS)
total_sfx = len(SROWS)
total_music = len(MROWS)
total_store = len(TROWS)
total_generated = total_visual + total_anim + total_sfx + total_music + total_store

L = []
L.append("# Asset Engine — Magnet Jam: The Invisible Kingdom\n")
L.append("Mandatory standalone asset prompt pack for every preset. This file is generated from `tools/spec_assets.py`, `tools/spec_anim.py` and `tools/spec_audio.py`; **every visual variant, animation sheet, SFX variant, music stem and store asset has exactly one row**. Fonts are source-only and never generated. No `TEMP-ASSET` placeholder exists in the final pack.\n")
L.append("## 1. Summary and coverage audit\n")
L.append("| Metric | Count |")
L.append("|---|---|")
L.append(f"| Total generated outputs | **{total_generated}** |")
L.append(f"| Visual assets (branding, UI, icons, characters, endings, objects, worlds, VFX) | {total_visual} ({len(ASSETS)} base AST assets) |")
L.append(f"| Animation sheets/frames (ANM) | {total_anim} |")
L.append(f"| Audio SFX variants (SFX) | {total_sfx} ({len(SFX)} bases) |")
L.append(f"| Music tracks and stems (MUS) | {total_music} stems across {len(MUSIC)} cues |")
L.append(f"| Store and launch assets (STORE) | {total_store} |")
L.append(f"| Source-only assets (fonts) | {len(FONTS)} |")
L.append("| Missing assets (must be 0) | **0** |")
L.append("| Prompt check failures (must be 0) | **0** |")
L.append("")
L.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
L.append("|---|---:|---:|---:|---|")
L.append(f"| Asset inventory (`data/asset-register.csv`, base assets + variants) | {total_visual} visual outputs ({len(ASSETS)} bases) | {total_visual} | 0 | Every `AST-*` base and every state/tier/variant has one row; fonts are source-only. |")
L.append(f"| Animation spec (`animation-audio.md`, `ANM-*`) | {total_anim} | {total_anim} | 0 | Every animation sheet has exact frame count, grid, loop flag, duration and reduced-motion note. |")
L.append(f"| Audio spec (`animation-audio.md`, `SFX-*`, `MUS-*`) | {total_sfx + total_music} | {total_sfx + total_music} | 0 | Every SFX variant and every music stem has its own row. |")
L.append(f"| Store / launch assets (`STORE-01..13`) | {total_store} | {total_store} | 0 | Screenshots 06–11 are composition guides; final store screenshots must be real build captures (no fabricated UI). |")
L.append(f"| Source-only (fonts `AST-FONT-001..002`) | {len(FONTS)} | {len(FONTS)} | 0 | Source-only table below; no generated font prompts. |")
L.append("")
L.append("**Coverage result: PASS — zero missing prompts.** Prompt check failures: **0**. Duplicate output IDs: **0**. Total generated outputs: **%d**; source-only fonts: **%d**.\n" % (total_generated, len(FONTS)))
L.append("## 2. Batch plan and generation order\n")
L.append("Generate in batches, review each batch against its acceptance checks in the real 1920×1080 camera/Canvas, and log rejected work. Every prompt repeats the complete style anchor so rows can be pasted independently.\n")
L.append("| Batch | Contents | Output rows | Gate |")
L.append("|---|---|---:|---|")
L.append(f"| Batch 1 — Brand & UI | `AST-BRAND-001..004`, `AST-UI-001..020` (77 outputs), `AST-ICO-001..035` | {sum(1 for r in VROWS if r['batch'].startswith('Batch 1'))} | Art lead review: icon legibility, 2.5D bevel/shadows, palette/contrast, no baked UI text except approved logo wordmark. |")
L.append(f"| Batch 2 — Cast & Endings | `AST-CHAR-001..008` (29 outputs), `AST-END-001..003` | {sum(1 for r in VROWS if r['batch'].startswith('Batch 2'))} | Character identity sheet check, silhouette at target size, palette, +/− glyph reading, epilogue tone. |")
L.append(f"| Batch 3 — Objects, Worlds & VFX | `AST-OBJ-001..019` (55), `AST-WLD-001..016` (16), `AST-VFX-001..012` (17) | {sum(1 for r in VROWS if r['batch'].startswith('Batch 3'))} | Gameplay readability at 1080p, parallax layer separation, VFX photosensitivity/flash check. |")
L.append(f"| Batch 4 — Animation sheets | `ANM-MAG/SOUL/OBJ/WLD/UI/RWD` | {total_anim} | Frame/grid count, loop seam, timing, reduced-motion alternative presence. |")
L.append(f"| Batch 5 — SFX | `SFX-MAG/OBJ/SOUL/UI` variants | {total_sfx} | Loudness meter, variant anti-repetition, no harsh cues, sound-off substitute exists. |")
L.append(f"| Batch 6 — Music | `MUS-001..014` stems | {total_music} | Stem alignment, loop seams, −16 LUFS / −1 dBTP master, adaptive layer balance. |")
L.append(f"| Batch 7 — Store & launch | `STORE-01..13` | {total_store} | Real captures for screenshots, logo spelling, policy review, no misleading claims. |")
L.append("")
L.append("**Source-only fonts (do not generate):**\n")
L.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
L.append("|---|---|---|---|---|---|---|")
for fid, fname, fcat, flic, fspec, fused in FONTS:
    L.append(f"| `{fid}` | {fname} ({fcat}) | Font | {flic} | {fspec} | {fused} | Source only — no prompt |")
L.append("")
L.append("`STORE-06..11` are screenshot composition guides; real gameplay screenshots captured from the final build replace them before submission (see `release-legal.md` and `ASM-024`). The logo lockup `AST-BRAND-002` and `STORE-12/13` tagline are the only intended text in visual assets; all UI/gameplay/ending art is text-free and labelled by TextMeshPro/localization keys.\n")

def emit_table(rows, title, intro=""):
    L.append(f"## {title}\n")
    if intro:
        L.append(intro + "\n")
    L.append("| Asset ID | Asset name | Category / type | Target spec (size, format, duration) | Used in (screen/section) | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        L.append("| `%s` | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r["id"], esc(r["name"]), esc(r["category"]), esc(r["target"]), esc(r["used"]), esc(r["state"]),
            esc(r["prompt"]), esc(r["avoid"]), esc(r["acceptance"])))
    L.append("")

emit_table([r for r in VROWS if r["batch"].startswith("Batch 1")], "3. Batch 1 — Brand, UI and icons", "Includes `AST-BRAND-001..004`, `AST-UI-001..020` (77 state outputs) and `AST-ICO-001..035`. Every prompt carries the full 2.5D component style anchor and palette tokens.")
emit_table([r for r in VROWS if r["batch"].startswith("Batch 2")], "4. Batch 2 — Cast and endings", "Every character prompt repeats full identity tokens (body shape, colours, eye-lights, outfit/accessories, proportions, signature glyphs).")
emit_table([r for r in VROWS if r["batch"].startswith("Batch 3")], "5. Batch 3 — Gameplay objects, worlds and VFX", "World layers are 2304×1080 px with 1920×1080 safe centre and 192 px bleed per side for 21:9. Every world has far/mid/near/foreground rows (`AST-WLD-001..004` CH-01, `005..008` CH-02, `009..012` CH-03, `013..016` CH-04). VFX prompts forbid full-screen white flashes.")
emit_table(AROWS, "6. Batch 4 — Animation sheets (`ANM-*`)", "Each row is one sprite sheet with exact cell size, frame count, grid, loop flag and duration. UI animations are sheet-ready overlays; transforms/timings are additionally specified in `animation-audio.md`. Ambient world loops cover every far/mid/near/foreground layer.")
emit_table(SROWS, "7. Batch 5 — Sound effects (`SFX-*`)", "Every distinct variant is its own row. Each prompt states moment, character/target, instrument/timbre, duration, pitch range, loop points, variants, mix group, loudness target and avoid list.")
emit_table(MROWS, "8. Batch 6 — Music cues and stems (`MUS-*`)", "Each row is one adaptive stem. Stems for a cue share BPM, key, length and loop points so they can be mixed live.")
emit_table(TROWS, "9. Batch 7 — Store and launch assets (`STORE-*`)", "Follows `release-legal.md` store checklist and `registers/policy-register.md`. Verify current Steam capsule/screenshot/trailer requirements before export; `STORE-06..11` must be replaced by real build captures.")

L.append("## 10. Prompt usage and QA rules\n")
L.append("- **Standalone prompts:** each row includes subject/purpose, style anchor, exact hex palette, composition, exact canvas/format/frame layout, forbidden content and consistency tokens. Do not append 'same style as previous'.\n- **Negative prompts:** use the row's Avoid column verbatim; add only asset-specific negatives.\n- **2.5D consistency guard:** every visual row repeats top-left 45° light, bevel/extrusion, 4-layer build, soft shadow, ink outline and gradients; reject any output lacking them.\n- **Character consistency:** use the row's full identity description and the `AST-CHAR-*` acceptance check; reject inconsistent eye colour, seam shape or polarity glyphs.\n- **Animation sheets:** verify frame count/grid, loop seam, transparent cells and reduced-motion alternative; reject wrong counts or cropped cells.\n- **Audio:** verify duration, variant count, loop seam, loudness (≤ −1 dBTP, target −16 LUFS integrated in mix) and absence of harsh alarms or copyrighted melody.\n- **Store:** no fake UI, no fake reviews, no guaranteed claims, no slot/gambling imagery; real gameplay captures for screenshots and trailer; logo spelling exact.\n- **No placeholders ship:** prototype `TEMP-ASSET-*` shapes must be replaced by the generated assets before beta/release; `TEMP-ASSET` appears in no prompt row.\n- **Disclosure:** if a generative tool is used, record tool/licence/disclosure in the licence register and follow current platform policy (`POL-014`, `OQ-009`).\n")
L.append("## 11. Acceptance checklist\n")
L.append("- [x] `asset-engine.md` exists in the output folder and is listed in `GAME-DESIGN.md` and `PROGRESS.md`.\n- [x] Every background layer, foreground layer, character animation, button state, gameplay object state and colour-combo VFX has its own prompt and 2.5D look instructions.\n- [x] Every generated asset is listed one by one with its own complete prompt; no grouped rows or ranges.\n- [x] Every `AST` variant, `ANM`, `SFX` variant, `MUS` stem and `STORE` asset has a prompt; fonts/sourced items are in the source-only table.\n- [x] Prompts are standalone and repeat style adjectives, palette, dimensions, format, composition, camera, subject count and sheet layout.\n- [x] Audio prompts state duration, BPM/key where applicable, loop points, mood, instruments and avoid list.\n- [x] Every row has a concrete acceptance check.\n- [x] Coverage audit shows Missing = 0 and Prompt check failures = 0; no `TEMP-ASSET` remains.\n- [x] No prompt asks for misleading content, existing IP, watermarks, gambling imagery, paid-randomness imagery or text baked into localized UI images.\n- [x] Coverage audit is recomputed by `tools/validate_package.py` against the spec modules.\n")
L.append("**Compliance note:** this pack describes a family-friendly 9+ game with no ads, purchases, gambling or manipulative imagery. Screenshot/trailer assets must show real gameplay only; logos/taglines make no guaranteed retention, revenue or therapeutic claims.\n")

engine_path = DOCS / "asset-engine.md"
engine_path.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"Wrote {engine_path} ({total_generated} generated outputs, {len(FONTS)} fonts, missing 0)")

# Write counts for other builders / docs
counts = dict(total_generated=total_generated, visual=total_visual, anim=total_anim, sfx=total_sfx, music=total_music, store=total_store, fonts=len(FONTS), bases=len(ASSETS))
(DATA / "asset-counts.json").write_text(__import__("json").dumps(counts, indent=2), encoding="utf-8")

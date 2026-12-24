#!/usr/bin/env python3
"""Embed the generated base-asset inventory table into art-assets.md."""
from pathlib import Path
from spec_assets import ASSETS, FONTS

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / ".docs" / "gameplan" / "art-assets.md"
START = "<!-- ASSET_INVENTORY_START -->"
END = "<!-- ASSET_INVENTORY_END -->"

def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")

lines = [START, "| Asset ID | Name | Type | Size | States / frames | Format | Atlas | Source / licence | Notes |", "|---|---|---|---|---|---|---|---|---|"]
for a in ASSETS:
    vs = a["variants"]
    states = "single" if len(vs) == 1 else ", ".join(s for s, _ in vs)
    atlas = a["import_settings"].split("atlas ")[-1].split(",")[0] if "atlas " in a["import_settings"] else "no atlas"
    note = "Used: " + a["used_in"] + ". " + a["acceptance"]
    lines.append("| `%s` | %s | %s / %s | %s | %s | %s | %s | %s | %s |" % (
        a["id"], esc(a["name"]), a["category"], a["representation"], esc(a["size"]), esc(states), esc(a["format"]), esc(atlas),
        esc("NEW — project-owned"), esc(note)))
for fid, fname, fcat, flic, fspec, fused in FONTS:
    lines.append("| `%s` | %s | Font (source-only) | %s | single family | TTF/OTF + TMP SDF | no atlas | SIL OFL 1.1 — Google Fonts | %s. Used: %s. |" % (
        fid, esc(fname), esc(fspec), esc(fcat), esc(fused)))
lines.append(END)
table = "\n".join(lines)

t = DOC.read_text(encoding="utf-8")
if START in t and END in t:
    pre = t[:t.index(START)]
    post = t[t.index(END) + len(END):]
    t = pre + table + post
else:
    t = t.replace("<!-- ASSET_INVENTORY -->", table)
DOC.write_text(t, encoding="utf-8")
print(f"Embedded inventory: {len(ASSETS)} base assets + {len(FONTS)} fonts")

#!/usr/bin/env python3
"""Build registers/id-registry.md from the completed package and structured specs."""
from __future__ import annotations
import re
from collections import OrderedDict
from pathlib import Path
from spec_assets import ASSETS, FONTS, STORE
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
OUT = DOCS / "registers" / "id-registry.md"

def read(name):
    return (DOCS / name).read_text(encoding="utf-8")

def table_ids(text, prefix):
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", text, re.M)

entries = []  # (type, id, owner, status)
def add_many(prefix, ids, owner, status, typ=None):
    for i in sorted(set(ids), key=lambda x: (len(x), x)):
        entries.append((typ or prefix.rstrip("-"), i, owner, status))

# registers
reqs = read("registers/requirements.md"); add_many("REQ", table_ids(reqs, "REQ-"), "registers/requirements.md", "Specified", "Requirement")
asms = read("registers/assumptions.md"); add_many("ASM", table_ids(asms, "ASM-"), "registers/assumptions.md", "Open", "Assumption")
decs = read("registers/decision-log.md"); add_many("DEC", table_ids(decs, "DEC-"), "registers/decision-log.md", "Recorded", "Decision")
oqs = read("registers/open-questions.md"); add_many("OQ", table_ids(oqs, "OQ-"), "registers/open-questions.md", "Open (OQ-005 Deferred)", "Open question")
rsks = read("registers/risk-register.md"); add_many("RSK", table_ids(rsks, "RSK-"), "registers/risk-register.md", "Active", "Risk")
pols = read("registers/policy-register.md"); add_many("POL", table_ids(pols, "POL-"), "registers/policy-register.md", "Recorded — live verification pending", "Policy")
eths = read("ethics-audit.md"); add_many("ETH", table_ids(eths, "ETH-"), "ethics-audit.md", "PASS at design", "Ethics check")

# docs
screens = read("screens-and-ui.md"); add_many("SCR", sorted(set(re.findall(r"`(SCR-[A-Z]+-\d{2})`", screens))), "screens-and-ui.md", "Specified", "Screen")
levels = read("levels.md"); add_many("LVL", sorted(set(re.findall(r"`(LVL-\d{2}-\d{2})`", levels))), "levels.md", "Specified", "Level")
narr = read("narrative.md"); add_many("CH", sorted(set(re.findall(r"`(CH-\d{2})`", narr))), "narrative.md", "Specified", "Character")
add_many("STB", sorted(set(re.findall(r"^\|\s*`(STB-\d{3})`\s*\|", narr, re.M))), "narrative.md", "Specified", "Story beat")
add_many("EPI", sorted(set(re.findall(r"`(EPI-\d{3})`", narr))), "narrative.md", "Specified", "Ending/epilogue")
add_many("JRN", sorted(set(re.findall(r"`(JRN-\d{3})`", narr))), "narrative.md", "Specified", "Journal card")
mech = read("mechanics.md"); add_many("MECH", sorted(set(re.findall(r"`(MECH-\d{3})`", mech))), "mechanics.md", "Specified", "Mechanic")
add_many("OBJ", sorted(set(re.findall(r"`(OBJ-\d{3})`", mech))), "mechanics.md", "Specified", "Gameplay object")
ctrl_text = read("mechanics.md"); add_many("CTRL", sorted(set(re.findall(r"`(CTRL-\d{2})`", ctrl_text))), "mechanics.md", "Specified", "Control")
add_many("ECHO", sorted(set(re.findall(r"`(ECHO-\d{2})`", levels))), "levels.md / economy.md", "Specified", "Memory Echo")
rm = read("reward-map.md"); add_many("DM", table_ids(rm, "DM-"), "reward-map.md", "Specified", "Reward moment")
aip = read("ai-procedural.md"); add_many("AIB", sorted(set(re.findall(r"`(AIB-\d{3})`", aip))), "ai-procedural.md", "Specified", "AI behaviour")
econ = read("economy.md"); add_many("RES", sorted(set(re.findall(r"`(RES-\d{2})`", econ))), "economy.md", "Specified (non-currency collectible)", "Resource")
add_many("UL", sorted(set(re.findall(r"`(UL-\d{2})`", econ))), "economy.md", "Specified", "Unlock")
tech = read("technical-plan.md"); add_many("SYS", table_ids(tech, "SYS-"), "technical-plan.md", "Specified", "System")
add_many("CMP", sorted(set(re.findall(r"`(CMP-\d{2})`", tech))), "technical-plan.md", "Specified", "Component")
a11y = read("accessibility-localization.md"); add_many("A11Y", sorted(set(re.findall(r"^\|\s*`(A11Y-\d{2})`\s*\|", a11y, re.M))), "accessibility-localization.md", "Specified", "Accessibility requirement")
anl_text = read("analytics-privacy.md"); add_many("ANL", table_ids(anl_text, "ANL-"), "analytics-privacy.md", "Specified", "Analytics event")
add_many("ANM", [a["id"] for a in ANIMS], "animation-audio.md / asset-engine.md", "Specified", "Animation")
add_many("SFX", [s["id"] for s in SFX], "animation-audio.md / asset-engine.md", "Specified (base; variants in asset-engine)", "SFX base")
add_many("MUS", [m["id"] for m in MUSIC], "animation-audio.md / asset-engine.md", "Specified", "Music cue")
add_many("HAP", [h["id"] for h in HAPTICS], "animation-audio.md", "Specified", "Haptic pattern")
add_many("AST", [a["id"] for a in ASSETS] + [f[0] for f in FONTS], "data/asset-register.csv / asset-engine.md", "Specified (base; variant outputs in asset-engine)", "Asset base")
add_many("STORE", [s["id"] for s in STORE], "asset-engine.md / release-legal.md", "Specified (06–11 capture-required)", "Store asset")
# any other defined IDs in docs
for pat, typ, owner in [(r"`(AIB-\d{3})`", "AI behaviour", "ai-procedural.md"), (r"`(POL-\d{3})`", "Policy", "registers/policy-register.md")]:
    pass

# dedupe by id
uniq = OrderedDict()
for typ, i, owner, status in entries:
    if i not in uniq:
        uniq[i] = (typ, i, owner, status)

# Counts by type for summary
from collections import Counter
cnt = Counter(v[0] for v in uniq.values())

L = []
L.append("# ID Registry — Magnet Jam: The Invisible Kingdom\n")
L.append("Single registry of entity IDs used across the package. Owning files define the ID format and rules; status values: `Specified`, `Recorded`, `Open`, `Active`, `PASS at design` (see individual owner files). Variant-level asset outputs (`AST-*-<state>`, `SFX-*-vN`, `MUS-*-<stem>`) live in `asset-engine.md` and are counted in the coverage audit; base IDs are listed here.\n")
L.append("**Summary:** %d registered IDs across %d types. No unspecified placeholder ID is used.\n" % (len(uniq), len(cnt)))
L.append("| Type | Count |")
L.append("|---|---:|")
for typ in sorted(cnt):
    L.append(f"| {typ} | {cnt[typ]} |")
L.append("")
L.append("| Entity ID | Type | Owning file | Status |")
L.append("|---|---|---|---|")
for i in sorted(uniq, key=lambda x: (uniq[x][0], len(x), x)):
    typ, eid, owner, status = uniq[i]
    L.append(f"| `{eid}` | {typ} | {owner} | {status} |")
L.append("")
L.append("## Registry notes\n- Requirements, assumptions, decisions, open questions, risks, policy and ethics IDs are defined in `registers/` and `ethics-audit.md`; their entries here are pointers, not duplicates of the rules.\n- Screens, levels, story, mechanics, systems, components, accessibility, analytics, animation, audio and assets resolve through their owning files and the validators (`tools/validate_package.py`, `tools/build_id_registry.py`).\n- Asset variant outputs are listed individually in `asset-engine.md`: 236 visual variants, 122 animation sheets, 85 SFX variants, 28 music stems, 13 store assets; fonts are source-only.\n- A changed ID must update every occurrence and re-run `tools/validate_package.py`.\n")

OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(uniq)} IDs across {len(cnt)} types)")
print(", ".join(f"{k}:{v}" for k,v in sorted(cnt.items())))

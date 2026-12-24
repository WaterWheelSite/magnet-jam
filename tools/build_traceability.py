#!/usr/bin/env python3
"""Build registers/traceability.csv linking requirements and entity families to design, systems, components, assets and tests."""
from __future__ import annotations
import csv, re
from pathlib import Path
from spec_tests import TESTS
from spec_anim import ANIMS
from spec_audio import SFX, MUSIC, HAPTICS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
OUT = DOCS / "registers" / "traceability.csv"
COLS = ["entity_type","entity_id","requirement_id","design_id","system_id","component_id","asset_or_data_id","test_id","status","evidence"]

rows = []
test_ids = {t["id"] for t in TESTS}

def add(et, eid, req, design, sys, comp, asset, test, evidence="Design link verified; build/test evidence HOLD"):
    assert test in test_ids, f"unknown test {test} for {eid}"
    rows.append(dict(entity_type=et, entity_id=eid, requirement_id=req, design_id=design, system_id=sys,
                     component_id=comp, asset_or_data_id=asset, test_id=test, status="Specified", evidence=evidence))

# ---------------------------------------------------------------- requirement links
REQ = {
 "REQ-001": [("MECH-001","SYS-02","CMP-02","data/levels/LVL-01-01.json",["TC-MECH-001","TC-PT-001","TC-PT-002"]),
             ("MECH-003","SYS-04","CMP-04","mechanics.md#3",["TC-MECH-001"])],
 "REQ-002": [("MECH-003","SYS-04","CMP-04","levels.md#LVL-01-01",["TC-LVL-001","TC-PT-001"])],
 "REQ-003": [("CTRL-01..10","SYS-01","CMP-01","AST-UI-014","TC-MECH-002"),("CTRL-01..10","SYS-01","CMP-01","SCR-HELP-01",["TC-A11Y-005"])],
 "REQ-004": [("MECH-002/003","SYS-03","CMP-03","simulation.md#5",["TC-MECH-003","TC-SIM-001","TC-SIM-002"])],
 "REQ-005": [("MECH-003","SYS-04","CMP-04","ANM-UI-024",["TC-MECH-004","TC-MECH-005","TC-SIM-003"])],
 "REQ-006": [("MECH-004","SYS-02","CMP-02","AST-OBJ-002",["TC-MECH-006","TC-SIM-004"])],
 "REQ-007": [("MECH-005","SYS-06","CMP-07","AST-OBJ-003",["TC-MECH-007","TC-SIM-005"])],
 "REQ-008": [("MECH-006","SYS-07","CMP-08","AIB-001..004",["TC-AI-001","TC-AI-002","TC-AI-003","TC-AI-004","TC-AI-005","TC-AI-006"])],
 "REQ-009": [("OBJ-008","SYS-08","CMP-09","AST-OBJ-008",["TC-MECH-008","TC-LVL-002"])],
 "REQ-010": [("OBJ-007","SYS-08","CMP-10","AST-OBJ-007",["TC-MECH-009","TC-MECH-010","TC-SAVE-004"])],
 "REQ-011": [("CTRL-08","SYS-11","CMP-15","SCR-PAUSE-01",["TC-MECH-011","TC-UI-008","TC-SAVE-005"])],
 "REQ-012": [("SIM-VS-06/07","SYS-05","CMP-05","simulation.md#4",["TC-SIM-006","TC-SIM-007","TC-PERF-001"])],
 "REQ-013": [("SCR-HINT-01","SYS-14","CMP-13","LVL-01-01",["TC-MECH-012","TC-MECH-013","TC-MECH-014","TC-UI-007"])],
 "REQ-014": [("MECH-003","SYS-11","CMP-16","ANM-UI-034",["TC-MECH-015","TC-A11Y-003"])],
 "REQ-015": [("LVL-01-01..LVL-04-06","SYS-08","CMP-12","levels.md#4",["TC-LVL-003","TC-LVL-004"])],
 "REQ-016": [("LVL-01-01..LVL-04-06","SYS-14","CMP-24","data/levels/LVL-04-06.json",["TC-LVL-005","TC-LVL-006"])],
 "REQ-017": [("ECHO-01..ECHO-24","SYS-09","CMP-19","data/levels/LVL-04-06.json",["TC-PROG-003","TC-PROG-004","TC-NAR-004","TC-LVL-007"])],
 "REQ-018": [("STB-001..STB-032","SYS-10","CMP-14","narrative.md#4",["TC-NAR-001","TC-NAR-002","TC-NAR-003","TC-NAR-004"])],
 "REQ-019": [("UL-01..UL-08","SYS-09","CMP-11","economy.md#4",["TC-PROG-001","TC-PROG-002"])],
 "REQ-020": [("RES-01","SYS-09","CMP-11","economy.md#3",["TC-PROG-003","TC-SAVE-002"])],
 "REQ-021": [("SCR-BOOT-01..SCR-ERROR-01","SYS-11","CMP-15","screens-and-ui.md#1",["TC-UI-001","TC-UI-002","TC-UI-003","TC-UI-004","TC-UI-008"])],
 "REQ-022": [("UI-Tokens","SYS-11","CMP-15","AST-UI-001..AST-UI-020",["TC-UI-005","TC-UI-006","TC-A11Y-001"])],
 "REQ-023": [("SCR-CHOICE-01","SYS-10","CMP-20","AST-UI-013",["TC-UI-009","TC-NAR-004","TC-ETH-003"])],
 "REQ-024": [("ART-MAGNET-01","SYS-16","CMP-22","data/asset-register.csv",["TC-AUD-001","TC-A11Y-001"])],
 "REQ-025": [("ANM-001..ANM-122","SYS-11","CMP-15","animation-audio.md#2",["TC-AUD-002","TC-AUD-003","TC-A11Y-004"])],
 "REQ-026": [("SFX/MUS/HAP","SYS-12","CMP-17","animation-audio.md#4",["TC-AUD-004","TC-AUD-005","TC-AUD-006","TC-A11Y-003"])],
 "REQ-027": [("SYS-09/Save","SYS-09","CMP-11","save_v1.json",["TC-SAVE-001","TC-SAVE-002","TC-SAVE-003","TC-UI-001"])],
 "REQ-028": [("Performance","SYS-05","CMP-05","technical-plan.md#4",["TC-PERF-001","TC-PERF-002","TC-PERF-003","TC-PERF-004"])],
 "REQ-029": [("CMP-25/DebugStrip","SYS-17","CMP-25","tools/validate_package.py",["TC-REL-002"])],
 "REQ-030": [("A11Y-01..A11Y-18","SYS-11","CMP-16","accessibility-localization.md#1",["TC-A11Y-001","TC-A11Y-002","TC-A11Y-003","TC-A11Y-004","TC-A11Y-005","TC-A11Y-006","TC-A11Y-007","TC-A11Y-008"])],
 "REQ-031": [("en-Localization","SYS-11","CMP-26","AST-FONT-001/002",["TC-A11Y-006","TC-A11Y-007","TC-A11Y-008"])],
 "REQ-032": [("ANL-001..ANL-038","SYS-13","CMP-18","analytics-privacy.md#2",["TC-ANL-001","TC-ANL-002","TC-ANL-003"])],
 "REQ-033": [("POL-001..POL-016","SYS-17","CMP-27","registers/policy-register.md",["TC-REL-001","TC-REL-003","TC-ETH-003"])],
 "REQ-034": [("M0..M7","SYS-17","CMP-27","release-legal.md#2",["TC-REL-003"])],
 "REQ-035": [("Test-Plan","SYS-14","CMP-28","test-notes.md#2",["TC-PT-001","TC-PT-002"])],
 "REQ-036": [("Asset-Prompts","SYS-14","CMP-24","asset-engine.md",["TC-AUD-006"])],
}
for req, links in REQ.items():
    for design, sys, comp, asset, tests in links:
        if isinstance(tests, str):
            tests = [tests]
        for test in tests:
            add("requirement", req, req, design, sys, comp, asset, test)

# ---------------------------------------------------------------- screens (18)
SCREENS = [
 ("SCR-BOOT-01","REQ-021","CMP-15","AST-BRAND-003","TC-UI-001"),("SCR-MENU-01","REQ-021","CMP-15","AST-UI-001","TC-UI-001"),
 ("SCR-MAP-01","REQ-021","CMP-15","AST-UI-012","TC-UI-002"),("SCR-PRE-01","REQ-021","CMP-15","AST-UI-006","TC-UI-002"),
 ("SCR-GAME-01","REQ-021","CMP-15","AST-UI-014","TC-UI-003"),("SCR-STORY-01","REQ-018","CMP-14","AST-CHAR-002","TC-NAR-003"),
 ("SCR-PAUSE-01","REQ-011","CMP-15","AST-UI-006","TC-UI-003"),("SCR-HINT-01","REQ-013","CMP-13","AST-UI-006","TC-UI-007"),
 ("SCR-RESULT-01","REQ-021","CMP-15","AST-UI-010","TC-UI-004"),("SCR-FAIL-01","REQ-010","CMP-10","AST-UI-006","TC-MECH-009"),
 ("SCR-CHOICE-01","REQ-023","CMP-20","AST-UI-013","TC-UI-009"),("SCR-END-01","REQ-018","CMP-20","AST-END-001","TC-NAR-004"),
 ("SCR-JOURNAL-01","REQ-017","CMP-15","AST-UI-016","TC-NAR-003"),("SCR-SETTINGS-01","REQ-030","CMP-16","AST-UI-008","TC-A11Y-005"),
 ("SCR-HELP-01","REQ-013","CMP-15","AST-UI-014","TC-UI-007"),("SCR-CONSENT-01","REQ-032","CMP-18","AST-UI-008","TC-ANL-001"),
 ("SCR-CREDITS-01","REQ-033","CMP-27","AST-BRAND-002","TC-REL-001"),("SCR-ERROR-01","REQ-027","CMP-23","AST-UI-006","TC-SAVE-003"),
]
for sid, req, comp, asset, test in SCREENS:
    add("screen", sid, req, sid, "SYS-11", comp, asset, test)

# ---------------------------------------------------------------- levels + Echoes
levels_md = (DOCS / "levels.md").read_text(encoding="utf-8")
ls = levels_md.index("## 4. Launch map"); le = levels_md.index("## 5. Example content", ls)
level_rows = []
for line in levels_md[ls:le].splitlines():
    m = re.match(r"^\|\s*`(LVL-\d{2}-\d{2})`\s*\|", line)
    if m:
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        lid = m.group(1)
        if len(cols) < 12:
            continue
        echo = re.search(r"`(ECHO-\d{2})`", cols[8])
        level_rows.append((lid, cols[3], cols[4], echo.group(1) if echo else None))
assert len(level_rows) == 24, len(level_rows)
for lid, title, typ, echo in level_rows:
    data = f"data/levels/{lid}.json" if lid in ("LVL-01-01","LVL-04-06") else "levels.md#" + lid
    add("level", lid, "REQ-016", lid, "SYS-08", "CMP-12", data, "TC-LVL-005")
    add("level", lid, "REQ-015", lid, "SYS-08", "CMP-12", "levels.md#4", "TC-LVL-003")
    if echo:
        add("echo", echo, "REQ-017", "OBJ-009", "SYS-09", "CMP-19", "AST-OBJ-009", "TC-LVL-007")
        add("echo", echo, "REQ-020", "RES-01", "SYS-09", "CMP-11", "economy.md#3", "TC-PROG-003")

# ---------------------------------------------------------------- story beats + epilogues
narr = (DOCS / "narrative.md").read_text(encoding="utf-8")
s = narr.index("## 4. Story delivery table"); e = narr.index("## 5. Endings", s)
for line in narr[s:e].splitlines():
    m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
    if m and '"' in line:
        add("story", m.group(1), "REQ-018", m.group(1), "SYS-10", "CMP-14", "narrative.md#4", "TC-NAR-001")
        add("story", m.group(1), "REQ-018", m.group(1), "SYS-10", "CMP-14", "SCR-STORY-01", "TC-NAR-003")
for epi in ("EPI-001","EPI-002","EPI-003"):
    add("ending", epi, "REQ-017", epi, "SYS-10", "CMP-20", "AST-END-00" + epi[-1], "TC-NAR-004")

# ---------------------------------------------------------------- mechanics, objects, characters, unlocks, AI behaviours
MECHS = {"MECH-001":("TC-MECH-001","SYS-02","CMP-02"),"MECH-002":("TC-MECH-003","SYS-03","CMP-03"),"MECH-003":("TC-MECH-004","SYS-04","CMP-04"),
         "MECH-004":("TC-MECH-006","SYS-02","CMP-02"),"MECH-005":("TC-MECH-007","SYS-06","CMP-07"),"MECH-006":("TC-AI-002","SYS-07","CMP-08")}
for mid,(test,sys,comp) in MECHS.items():
    add("mechanic", mid, "REQ-004" if mid in ("MECH-002","MECH-003") else "REQ-001", mid, sys, comp, "mechanics.md#9", test)
for n in range(1,20):
    oid = f"OBJ-{n:03d}"
    test = "TC-MECH-007" if n in (3,5) else ("TC-MECH-006" if n in (2,15) else ("TC-AI-004" if n == 12 else ("TC-MECH-009" if n == 10 else "TC-MECH-001")))
    add("object", oid, "REQ-004", oid, "SYS-05" if n not in (2,) else "SYS-02", "CMP-03" if n not in (2,) else "CMP-02", "AST-OBJ-%03d" % n, test)
for i in range(1,6):
    add("character", f"CH-{i:02d}", "REQ-018", f"CH-{i:02d}", "SYS-10", "CMP-14", "AST-CHAR-%03d" % min(i,8), "TC-NAR-002")
for i in range(1,9):
    add("unlock", f"UL-{i:02d}", "REQ-019", f"UL-{i:02d}", "SYS-09", "CMP-11", "economy.md#4", "TC-PROG-001")
for i,(aid,test) in enumerate([("AIB-001","TC-AI-001"),("AIB-002","TC-AI-002"),("AIB-003","TC-AI-004"),("AIB-004","TC-AI-005")],1):
    add("ai_behaviour", aid, "REQ-008", aid, "SYS-07", "CMP-08", "ai-procedural.md#3", test)

# ---------------------------------------------------------------- rewards
for line in (DOCS / "reward-map.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"^\|\s*`(DM-\d{3})`\s*\|", line)
    if m:
        add("reward", m.group(1), "REQ-025", m.group(1), "SYS-12", "CMP-17", "reward-map.md", "TC-AUD-002")

# ---------------------------------------------------------------- animations, SFX, music, haptics
for a in ANIMS:
    if a["category"] == "UI":
        sys, comp, test = "SYS-11", "CMP-15", "TC-AUD-002"
    elif a["category"] in ("World", "Object", "Mags", "Soul"):
        sys, comp, test = "SYS-16", "CMP-22", "TC-AUD-002"
    else:
        sys, comp, test = "SYS-12", "CMP-17", "TC-AUD-002"
    add("animation", a["id"], "REQ-025", a["id"], sys, comp, a["id"], test)
for s_ in SFX:
    add("sfx", s_["id"], "REQ-026", s_["id"], "SYS-12", "CMP-17", s_["id"], "TC-AUD-004")
for m_ in MUSIC:
    add("music", m_["id"], "REQ-026", m_["id"], "SYS-12", "CMP-17", m_["id"], "TC-AUD-004")
for h_ in HAPTICS:
    add("haptic", h_["id"], "REQ-026", h_["id"], "SYS-12", "CMP-17", h_["id"], "TC-AUD-006")

# ---------------------------------------------------------------- analytics events
anl_text = (DOCS / "analytics-privacy.md").read_text(encoding="utf-8")
anl_ids = re.findall(r"^\|\s*`(ANL-\d{3})`\s*\|", anl_text, re.M)
assert len(anl_ids) == 38, len(anl_ids)
for aid in anl_ids:
    add("analytics_event", aid, "REQ-032", aid, "SYS-13", "CMP-18", "ANL-" + aid[-3:], "TC-ANL-003")

# ---------------------------------------------------------------- accessibility requirements
a11y_text = (DOCS / "accessibility-localization.md").read_text(encoding="utf-8")
a11y_rows = re.findall(r"^\|\s*`(A11Y-\d{2})`\s*\|([^\n]+)$", a11y_text, re.M)
assert len(a11y_rows) == 18, len(a11y_rows)
for aid, rest in a11y_rows:
    found = re.findall(r"TC-[A-Z0-9]+-\d{3}", rest)
    tests = found or ["TC-A11Y-001"]
    for t in tests:
        add("accessibility_req", aid, "REQ-030", aid, "SYS-11", "CMP-16", "accessibility-localization.md#1", t)

# write
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
missing_reqs = sorted({f"REQ-{i:03d}" for i in range(1,37)} - {r["requirement_id"] for r in rows})
assert not missing_reqs, f"missing requirements in traceability: {missing_reqs}"
print(f"Wrote {OUT} with {len(rows)} links covering {len({r['requirement_id'] for r in rows})} requirements")

#!/usr/bin/env python3
"""Validate the Magnet Jam Standard design package: files, IDs, levels, prompts, story, traceability."""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
TS = ROOT / "tools"
sys.path.insert(0, str(TS))
from spec_assets import ASSETS, FONTS, STORE, visual_output_ids  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_tests import TESTS  # noqa: E402

errors: list[str] = []
warnings: list[str] = []

def err(msg): errors.append(msg)
def warn(msg): warnings.append(msg)

def read(rel: str) -> str:
    return (DOCS / rel).read_text(encoding="utf-8")

def ids_from_table(text: str, prefix: str) -> list[str]:
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", text, re.M)

# ---------------------------------------------------------------- required files
REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "economy.md", "simulation.md", "ai-procedural.md", "art-assets.md",
    "animation-audio.md", "technical-plan.md", "accessibility-localization.md", "analytics-privacy.md",
    "release-legal.md", "asset-engine.md", "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md", "registers/traceability.csv",
    "data/asset-register.csv", "data/asset-counts.json", "data/levels/LVL-01-01.json", "data/levels/LVL-04-06.json",
]
for rel in REQUIRED:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 50:
        err(f"missing or empty deliverable: {rel}")

# ---------------------------------------------------------------- registers and tests
reqs = ids_from_table(read("registers/requirements.md"), "REQ-")
if len(reqs) != 36 or len(set(reqs)) != 36:
    err(f"requirements: expected 36 unique, got {len(reqs)} rows / {len(set(reqs))} unique")
if reqs != [f"REQ-{i:03d}" for i in range(1, 37)]:
    err("requirements IDs are not exactly REQ-001..REQ-036")
for name, prefix, expected in [("assumptions", "ASM-", 24), ("decision-log", "DEC-", 18), ("open-questions", "OQ-", 12), ("risk-register", "RSK-", 18), ("policy-register", "POL-", 16)]:
    ids = ids_from_table(read(f"registers/{name}.md"), prefix)
    if len(ids) != expected or len(set(ids)) != expected:
        err(f"{name}: expected {expected} unique, got {len(ids)} rows / {len(set(ids))} unique")
    if ids != [f"{prefix}{i:03d}" for i in range(1, expected + 1)]:
        err(f"{name} IDs are not exactly {prefix}001..{prefix}{expected:03d}")
eths = ids_from_table(read("ethics-audit.md"), "ETH-")
if len(eths) != 111 or len(set(eths)) != 111:
    err(f"ethics-audit: expected 111 unique ETH rows, got {len(eths)} / {len(set(eths))}")
eq_covered = set(re.findall(r"^\|\s*`ETH-\d{3}`\s*\|[^|]+\|\s*`(EQ-\d{2})`", read("ethics-audit.md"), re.M))
missing_eq = [f"EQ-{i:02d}" for i in range(1, 22) if f"EQ-{i:02d}" not in eq_covered]
if missing_eq:
    err(f"ethics audit missing EQ coverage: {missing_eq}")
if "| FIX |" in read("ethics-audit.md"):
    err("ethics audit has an open FIX result")

tc_rows = re.findall(r"^\|\s*`(TC-[A-Z0-9]+-\d{3})`\s*\|", read("test-notes.md"), re.M)
tc_set = set(tc_rows)
spec_tc = [t["id"] for t in TESTS]
if len(tc_rows) != 86 or len(tc_set) != 86:
    err(f"test-notes: expected 86 unique TC rows, got {len(tc_rows)}/{len(tc_set)}")
if tc_set != set(spec_tc):
    err(f"test-notes IDs differ from spec_tests: {sorted(tc_set ^ set(spec_tc))[:10]}")
trace_rows = []
with (DOCS / "registers" / "traceability.csv").open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        trace_rows.append(row)
        if row["test_id"] not in tc_set:
            err(f"traceability unknown test {row['test_id']} for {row['entity_id']}")
        for col in ("requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"):
            if not row.get(col):
                err(f"traceability empty {col} for {row.get('entity_id')}")
        if row["requirement_id"] not in reqs:
            err(f"traceability unknown requirement {row['requirement_id']}")
trace_reqs = {r["requirement_id"] for r in trace_rows}
for r in reqs:
    if r not in trace_reqs:
        err(f"traceability missing requirement {r}")
if len(trace_rows) < 100:
    err(f"traceability too small: {len(trace_rows)}")

# ---------------------------------------------------------------- screens, levels, narrative
screens_text = read("screens-and-ui.md")
scr_ids = sorted(set(re.findall(r"^\| Screen ID \| `(SCR-[A-Z]+-\d{2})` \|", screens_text, re.M)))
expected_scr = ["SCR-BOOT-01","SCR-MENU-01","SCR-MAP-01","SCR-PRE-01","SCR-GAME-01","SCR-STORY-01","SCR-PAUSE-01","SCR-HINT-01","SCR-RESULT-01","SCR-FAIL-01","SCR-CHOICE-01","SCR-END-01","SCR-JOURNAL-01","SCR-SETTINGS-01","SCR-HELP-01","SCR-CONSENT-01","SCR-CREDITS-01","SCR-ERROR-01"]
if scr_ids != sorted(expected_scr):
    err(f"screens mismatch: got {len(scr_ids)} IDs; missing {sorted(set(expected_scr)-set(scr_ids))}; extra {sorted(set(scr_ids)-set(expected_scr))}")

levels_text = read("levels.md")
ls = levels_text.index("## 4. Launch map"); le = levels_text.index("## 5. Example content", ls)
launch_ids = re.findall(r"^\|\s*`(LVL-\d{2}-\d{2})`\s*\|", levels_text[ls:le], re.M)
expected_levels = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
if launch_ids != expected_levels:
    err(f"levels launch map IDs mismatch: got {launch_ids}")
samples = re.findall(r"^### 5\.(\d+) ", levels_text, re.M)
if len(samples) != 9:
    err(f"levels: expected 9 full sample headings (### 5.1..5.9), got {len(samples)}")
echo_ids = sorted(set(re.findall(r"`(ECHO-\d{2})`", levels_text[ls:le])))
expected_echos = [f"ECHO-{i:02d}" for i in range(1, 25)]
if echo_ids != expected_echos:
    err(f"levels Echo IDs mismatch: {echo_ids}")

narr = read("narrative.md")
s = narr.index("## 4. Story delivery table"); e = narr.index("## 5. Endings", s)
delivery = {}
for line in narr[s:e].splitlines():
    m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
    if m and '"' in line:
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        quoted = re.findall(r'"([^"]*)"', cols[3]) if len(cols) > 3 else []
        delivery[m.group(1)] = (cols[1], quoted, cols[4] if len(cols) > 4 else "")
if sorted(delivery) != [f"STB-{i:03d}" for i in range(1, 33)]:
    err(f"narrative delivery beats mismatch: {len(delivery)} beats")
for bid, (loc, quoted, skip) in delivery.items():
    if len(quoted) != 2:
        err(f"{bid}: expected 2 quoted lines, got {len(quoted)}")
    for q in quoted:
        if len(q) > 72:
            err(f"{bid}: line over 72 chars ({len(q)}): {q}")
    if skip != "Yes":
        err(f"{bid}: skippable must be Yes")
epi_ids = sorted(set(re.findall(r"^\|\s*`(EPI-\d{3})`\s*\|", narr, re.M)))
if epi_ids != ["EPI-001", "EPI-002", "EPI-003"]:
    err(f"epilogue IDs mismatch: {epi_ids}")
cast_ids = sorted(set(re.findall(r"^\|\s*`(CH-\d{2})`\s*\|", narr, re.M)))
if cast_ids != ["CH-01", "CH-02", "CH-03", "CH-04", "CH-05"]:
    err(f"cast IDs mismatch: {cast_ids}")
mystery_count = len(re.findall(r"^\|\s*CH-0[1-4] [^|]+\|", narr[narr.index("## 6. Mystery boxes"):narr.index("## 7. How the world", narr.index("## 6. Mystery boxes"))], re.M))
if mystery_count != 4:
    err(f"mystery boxes expected 4, got {mystery_count}")

# ---------------------------------------------------------------- JSON level validation + canonical logical proof
def validate_level(path: Path, expected_id: str):
    try:
        lvl = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        err(f"{path.name}: invalid JSON: {e}"); return
    needed = ["schema","id","chapter","index","titleKey","title","tier","type","estimatedMinutes","parActions","startPolarity",
              "bounds","killY","relax","geometry","polarityGates","zones","anchors","bodies","chains","souls","goals","echo",
              "checkpoints","hintSolution","storyBefore","storyMid","storyAfter","music","optionalEchoCount"]
    for k in needed:
        if k not in lvl:
            err(f"{path.name}: missing field {k}"); return
    if lvl["schema"] != "magnet-level/1": err(f"{path.name}: schema must be magnet-level/1")
    if lvl["id"] != expected_id: err(f"{path.name}: id {lvl['id']} != {expected_id}")
    if lvl["chapter"] != f"CH-{expected_id[4:6]}" or lvl["index"] != int(expected_id[7:9]): err(f"{path.name}: chapter/index mismatch")
    b = lvl["bounds"]
    if not (b["xMin"] < b["xMax"] and b["yMin"] < b["yMax"]): err(f"{path.name}: invalid bounds")
    if b["xMin"] < -48 or b["xMax"] > 48 or b["yMin"] < -48 or b["yMax"] > 48: err(f"{path.name}: bounds outside -48..48")
    if lvl["optionalEchoCount"] != 1: err(f"{path.name}: optionalEchoCount must be 1")
    if lvl["relax"] != (lvl["type"] == "Relax"): err(f"{path.name}: relax flag/type mismatch")
    if lvl["echo"]["id"] != f"ECHO-{int(expected_id[4:6])*6-6+int(expected_id[7:9]):02d}": err(f"{path.name}: Echo id mismatch")
    for g in lvl["geometry"]:
        if not (b["xMin"] <= g["x"] <= b["xMax"] and b["yMin"] <= g["y"] <= b["yMax"]): err(f"{path.name}: geometry {g['id']} out of bounds")
    # entity id maps
    gids = {g["id"] for g in lvl["goals"]}
    if len(gids) != len(lvl["goals"]): err(f"{path.name}: duplicate goal IDs")
    body_ids = {x["id"] for x in lvl["bodies"]}
    chain_ids = {c["id"] for c in lvl["chains"]}
    chain_node_ids = {n["id"] for c in lvl["chains"] for n in c.get("nodes", [])}
    if body_ids & chain_node_ids: err(f"{path.name}: body ID duplicated in chain nodes")
    gate_ids = {x["id"] for x in lvl["polarityGates"]}
    obj_ids = {x["id"] for x in lvl.get("objects", [])}
    all_targets = gids | body_ids | chain_ids | chain_node_ids | gate_ids | obj_ids
    # goals references
    for g in lvl["goals"]:
        for ref in g.get("linkedEntityIds", []):
            if ref not in all_targets:
                if g["kind"] == "EngineAligned": pass
                err(f"{path.name}: goal {g['id']} references missing {ref}")
        for d in g.get("dependsOn", []):
            if d not in gids: err(f"{path.name}: goal {g['id']} depends on missing {d}")
    # no dependency cycles
    deps = {g["id"]: set(g.get("dependsOn", [])) for g in lvl["goals"]}
    def has_cycle():
        state = {}
        def dfs(n):
            state[n] = 1
            for m in deps.get(n, set()):
                if state.get(m) == 1: return True
                if state.get(m, 0) == 0 and dfs(m): return True
            state[n] = 2; return False
        return any(state.get(n, 0) == 0 and dfs(n) for n in deps)
    if has_cycle(): err(f"{path.name}: goal dependency cycle")
    # hint solution
    hs = lvl["hintSolution"]
    allowed = {"MOVE","JUMP","SWITCH","GRIP","GRIP_ANCHOR","GRIP_CHAIN","RELEASE","ECHO_SENSE","CHOOSE_ENDING","ENTER_GATE"}
    facts = set(); active = set(); counted = 0
    goal_by_id = {g["id"]: g for g in lvl["goals"]}
    for i, st in enumerate(hs, 1):
        if st["step"] != i: err(f"{path.name}: hint step numbering broken at {i}")
        if st["action"] not in allowed: err(f"{path.name}: step {i} action {st['action']} invalid")
        if st["target"] is not None and st["target"] not in all_targets: err(f"{path.name}: step {i} target {st['target']} unknown")
        for r in st["requires"]:
            if r >= i: err(f"{path.name}: step {i} requires future step {r}")
        if st["action"] in ("SWITCH","GRIP","GRIP_ANCHOR","GRIP_CHAIN") and not st.get("counted"): err(f"{path.name}: step {i} {st['action']} must be counted")
        if st.get("counted") and st["action"] not in ("SWITCH","GRIP","GRIP_ANCHOR","GRIP_CHAIN"): err(f"{path.name}: step {i} counted invalid action")
        if st.get("counted"): counted += 1
        for ef in st["effects"]:
            parts = ef.split(":")
            kind = parts[0]
            if kind == "dock":
                if len(parts) != 3 or parts[1] not in body_ids: err(f"{path.name}: step {i} bad dock effect {ef}")
                else:
                    g = goal_by_id.get(parts[2])
                    if not g or g["kind"] != "Dock" or parts[1] not in g.get("linkedEntityIds", []): err(f"{path.name}: step {i} dock target mismatch {ef}")
                    else: active.add(parts[2])
            elif kind == "lock":
                if len(parts) != 3 or parts[1] not in chain_ids: err(f"{path.name}: step {i} bad lock effect {ef}")
                else:
                    g = goal_by_id.get(parts[2])
                    if not g or g["kind"] != "BridgeSocket" or parts[1] not in g.get("linkedEntityIds", []): err(f"{path.name}: step {i} lock mismatch {ef}")
                    else: active.add(parts[2])
            elif kind in ("activate", "choose"):
                if len(parts) != 2 or parts[1] not in gids: err(f"{path.name}: step {i} bad {kind} effect {ef}")
                else: active.add(parts[1])
            elif kind == "enter":
                if len(parts) != 2 or parts[1] not in gids or goal_by_id[parts[1]]["kind"] != "Gate": err(f"{path.name}: step {i} bad enter effect {ef}")
                else:
                    gate = goal_by_id[parts[1]]
                    others = [x["id"] for x in lvl["goals"] if x["required"] and x["kind"] != "Gate"]
                    if all(o in active for o in others): active.add(parts[1])
                    else: err(f"{path.name}: step {i} enters gate before all required goals active")
            elif kind in ("position", "polarity", "unlock"):
                pass
            else:
                err(f"{path.name}: step {i} unknown effect {ef}")
        # derived EngineAligned goals
        for g in lvl["goals"]:
            if g["kind"] == "EngineAligned" and all(x in active for x in g.get("linkedEntityIds", [])):
                active.add(g["id"])
    required = [g["id"] for g in lvl["goals"] if g["required"]]
    missing = [r for r in required if r not in active]
    if missing: err(f"{path.name}: canonical solution does not activate required goals: {missing}")
    if lvl["parActions"] != counted + 1: err(f"{path.name}: parActions {lvl['parActions']} != canonical counted {counted} + 1")
    if lvl["echo"]["id"] not in [f"ECHO-{i:02d}" for i in range(1, 25)]: err(f"{path.name}: bad echo id")
    print(f"  {path.name}: {counted} counted actions, par {lvl['parActions']}, required goals {len(required)}, all active")
validate_level(DOCS / "data" / "levels" / "LVL-01-01.json", "LVL-01-01")
validate_level(DOCS / "data" / "levels" / "LVL-04-06.json", "LVL-04-06")

# ---------------------------------------------------------------- asset engine coverage
ae = read("asset-engine.md")
ae_rows = re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", ae, re.M)
expected_visual = set(visual_output_ids())
expected_anim = {a["id"] for a in ANIMS}
expected_sfx = {s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}" for s in SFX for v in s["variants"]}
expected_music = {f"{m['id']}-{layer}" for m in MUSIC for layer, _ in m["layers"]}
expected_store = {s["id"] for s in STORE}
expected_fonts = {f[0] for f in FONTS}
expected_all = expected_visual | expected_anim | expected_sfx | expected_music | expected_store | expected_fonts
ae_set = set(ae_rows)
missing_ae = sorted(expected_all - ae_set); extra_ae = sorted(ae_set - expected_all)
if missing_ae: err(f"asset-engine missing rows: {missing_ae[:12]}")
if extra_ae: err(f"asset-engine unexpected rows: {extra_ae[:12]}")
dups_ae = sorted({x for x in ae_rows if ae_rows.count(x) > 1})
if dups_ae: err(f"asset-engine duplicate rows: {dups_ae[:12]}")
total_expected = len(expected_visual) + len(expected_anim) + len(expected_sfx) + len(expected_music) + len(expected_store)
if total_expected != 484: err(f"expected 484 generated outputs, got {total_expected}")
if len(expected_visual) != 236 or len(expected_anim) != 122 or len(expected_sfx) != 85 or len(expected_music) != 28 or len(expected_store) != 13:
    err(f"output structure mismatch: visual {len(expected_visual)}, anim {len(expected_anim)}, sfx {len(expected_sfx)}, music {len(expected_music)}, store {len(expected_store)}")
if "Coverage result: PASS — zero missing prompts." not in ae:
    err("asset-engine missing coverage PASS statement")
for row in ae_rows:
    if row.startswith("TEMP-ASSET"): err(f"TEMP-ASSET prompt row present: {row}")
if "| Missing assets (must be 0) | **0** |" not in ae or "| Prompt check failures (must be 0) | **0** |" not in ae:
    err("asset-engine summary missing zero-missing/zero-failures lines")

# asset register
with (DOCS / "data" / "asset-register.csv").open(encoding="utf-8") as f:
    reg_rows = list(csv.DictReader(f))
reg_ids = [r["asset_id"] for r in reg_rows]
exp_reg = {a["id"] for a in ASSETS} | expected_fonts
if set(reg_ids) != exp_reg or len(reg_ids) != len(exp_reg):
    err(f"asset register mismatch: rows {len(reg_ids)} expected {len(exp_reg)}; missing {sorted(exp_reg-set(reg_ids))[:5]}; extra {sorted(set(reg_ids)-exp_reg)[:5]}")
# art inventory
art = read("art-assets.md")
for a in ASSETS:
    if f"`{a['id']}`" not in art: err(f"art-assets inventory missing {a['id']}")
for f_ in FONTS:
    if f"`{f_[0]}`" not in art: err(f"art-assets missing font {f_[0]}")
# animation/audio docs
aa = read("animation-audio.md")
for a in ANIMS:
    if f"`{a['id']}`" not in aa: err(f"animation-audio missing {a['id']}")
for s_ in SFX:
    if f"`{s_['id']}`" not in aa: err(f"animation-audio missing {s_['id']}")
for m_ in MUSIC:
    if f"`{m_['id']}`" not in aa: err(f"animation-audio missing {m_['id']}")
for h_ in HAPTICS:
    if f"`{h_['id']}`" not in aa: err(f"animation-audio missing {h_['id']}")

# ---------------------------------------------------------------- cross-file ID resolution
defined = {
 "REQ": set(reqs), "ASM": {f"ASM-{i:03d}" for i in range(1, 25)}, "DEC": {f"DEC-{i:03d}" for i in range(1, 19)},
 "OQ": {f"OQ-{i:03d}" for i in range(1, 13)}, "RSK": {f"RSK-{i:03d}" for i in range(1, 19)},
 "POL": {f"POL-{i:03d}" for i in range(1, 17)}, "ETH": set(eths), "TC": tc_set,
 "SCR": set(expected_scr), "LVL": set(expected_levels), "ECHO": set(expected_echos),
 "STB": {f"STB-{i:03d}" for i in range(1, 33)}, "EPI": {"EPI-001","EPI-002","EPI-003"},
 "CH": {"CH-01","CH-02","CH-03","CH-04","CH-05"}, "JRN": {f"JRN-{i:03d}" for i in range(1, 12)},
 "AST": {a["id"] for a in ASSETS} | expected_fonts, "STORE": expected_store,
 "ANM": expected_anim, "SFX": {s_["id"] for s_ in SFX}, "MUS": {m_["id"] for m_ in MUSIC}, "HAP": {h_["id"] for h_ in HAPTICS},
 "AIB": {"AIB-001","AIB-002","AIB-003","AIB-004"}, "A11Y": {f"A11Y-{i:02d}" for i in range(1, 19)},
 "ANL": {f"ANL-{i:03d}" for i in range(1, 39)}, "DM": {f"DM-{i:03d}" for i in range(1, 25)},
 "OBJ": {f"OBJ-{i:03d}" for i in range(1, 20)}, "MECH": {f"MECH-{i:03d}" for i in range(1, 7)},
 "CTRL": {f"CTRL-{i:02d}" for i in range(1, 11)}, "SYS": {f"SYS-{i:02d}" for i in range(1, 18)},
 "CMP": {f"CMP-{i:02d}" for i in range(1, 29)}, "UL": {f"UL-{i:02d}" for i in range(1, 9)}, "RES": {"RES-01","RES-02"},
}
patterns = {
 "REQ": r"\bREQ-\d{3}\b", "ASM": r"\bASM-\d{3}\b", "DEC": r"\bDEC-\d{3}\b", "OQ": r"\bOQ-\d{3}\b", "RSK": r"\bRSK-\d{3}\b",
 "POL": r"\bPOL-\d{3}\b", "ETH": r"\bETH-\d{3}\b", "TC": r"\bTC-[A-Z0-9]+-\d{3}\b", "SCR": r"\bSCR-[A-Z]+-\d{2}\b",
 "LVL": r"\bLVL-\d{2}-\d{2}\b", "ECHO": r"\bECHO-\d{2}\b", "STB": r"\bSTB-\d{3}\b", "EPI": r"\bEPI-\d{3}\b",
 "CH": r"\bCH-\d{2}\b", "JRN": r"\bJRN-\d{3}\b", "AST": r"\bAST-[A-Z]+-\d{3}\b", "STORE": r"\bSTORE-\d{2}\b",
 "ANM": r"\bANM-[A-Z]+-\d{3}\b", "SFX": r"\bSFX-[A-Z]+-\d{3}\b", "MUS": r"\bMUS-\d{3}\b", "HAP": r"\bHAP-\d{3}\b",
 "AIB": r"\bAIB-\d{3}\b", "A11Y": r"\bA11Y-\d{2}\b", "ANL": r"\bANL-\d{3}\b", "DM": r"\bDM-\d{3}\b",
 "OBJ": r"(?<![-A-Za-z0-9])OBJ-\d{3}\b", "MECH": r"(?<![-A-Za-z0-9])MECH-\d{3}\b", "CTRL": r"\bCTRL-\d{2}\b", "SYS": r"\bSYS-\d{2}\b",
 "CMP": r"\bCMP-\d{2}\b", "UL": r"\bUL-\d{2}\b", "RES": r"\bRES-\d{2}\b",
}
# docs to scan (exclude generated giant asset-engine rows for ANM/SFX/AST references? scanning is fine; all should resolve)
scan_docs = [p for p in DOCS.glob("*.md") if p.name not in ("GAME-DESIGN.md", "PROGRESS.md")] + list((DOCS / "registers").glob("*.md"))
for p in scan_docs:
    text = p.read_text(encoding="utf-8")
    for typ, pat in patterns.items():
        for tok in set(re.findall(pat, text)):
            if tok not in defined[typ]:
                err(f"{p.name}: unresolved {typ} ID {tok}")
# check JSON + CSV + tests too
for extra in [DOCS / "registers" / "traceability.csv", DOCS / "reuse-register.csv", DOCS / "data" / "levels" / "LVL-01-01.json", DOCS / "data" / "levels" / "LVL-04-06.json"]:
    text = extra.read_text(encoding="utf-8")
    for typ in ("ANM", "SFX", "MUS", "HAP", "AST", "STORE", "SCR", "LVL", "STB", "EPI", "TC", "ANL", "ETH"):
        for tok in set(re.findall(patterns[typ], text)):
            if tok not in defined[typ]:
                err(f"{extra.name}: unresolved {typ} ID {tok}")

# ---------------------------------------------------------------- placeholders / manifest / master
for p in [x for x in DOCS.glob("*.md") if x.name != "asset-engine.md"] + list((DOCS / "registers").glob("*.md")):
    text = p.read_text(encoding="utf-8")
    for bad in ("TBD", "TODO", "TBA"):
        if re.search(r"\b" + bad + r"\b", text):
            err(f"{p.name}: forbidden placeholder {bad}")
    if re.search(r"\betc\.", text, re.I):
        warn(f"{p.name}: contains 'etc.' (style guideline)")

manifest = read("deliverable-manifest.md")
if "| Planned |" in manifest or "| Blocked |" in manifest:
    err("deliverable manifest has Planned/Blocked items")
master = read("GAME-DESIGN.md") if (DOCS / "GAME-DESIGN.md").exists() else ""
for token in ("Final self-check", "Coverage result: PASS — zero missing prompts.", "REQ-036", "HOLD"):
    if token not in master:
        err(f"GAME-DESIGN.md missing required content token: {token}")

# count manifest rows Written/N-A
man_rows = re.findall(r"^\|\s*`DEL-\d{3}`\s*\|", manifest, re.M)
if len(man_rows) < 40:
    err(f"deliverable manifest too few rows: {len(man_rows)}")

print("\n=== Magnet Jam package validation ===")
print(f"requirements: {len(reqs)} | tests: {len(tc_rows)} | traceability links: {len(trace_rows)} | screens: {len(scr_ids)} | levels: {len(launch_ids)} | story beats: {len(delivery)}")
print(f"asset-engine rows: {len(ae_rows)} | expected generated: {total_expected} + fonts {len(expected_fonts)} | asset-register rows: {len(reg_rows)}")
print(f"errors: {len(errors)} | warnings: {len(warnings)}")
for w in warnings[:20]:
    print("WARN:", w)
for e_ in errors[:80]:
    print("ERROR:", e_)
if len(errors) > 80:
    print(f"... and {len(errors)-80} more errors")
if errors:
    sys.exit(1)
print("RESULT: PASS — zero validation errors")

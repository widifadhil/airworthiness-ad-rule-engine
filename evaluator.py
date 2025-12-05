import json
import re
from typing import Dict, Any, List

# Load rules
with open("rules.json", "r", encoding="utf-8") as f:
    RULES = json.load(f)["rules"]

def get_rule(ad_id: str):
    for r in RULES:
        if r["ad_id"] == ad_id:
            return r
    raise KeyError(ad_id)

def normalize(mods: str) -> List[str]:
    if not mods:
        return []
    parts = re.split(r"[;,]", mods)
    return [p.strip().lower() for p in parts if p.strip()]

def match_mod_production(mods_norm: List[str], mod_id: str):
    for m in mods_norm:
        if re.search(rf"\bmod\b\s*{mod_id}", m) and ("production" in m or "embodied" in m):
            return True
    return False

def match_sb_rev(mods_norm: List[str], sb: str, rev: str):
    sb_low = sb.lower()
    for m in mods_norm:
        if sb_low in m and f"rev {rev}" in m:
            return True
    return False

def eval_faa(model: str):
    rule = get_rule("FAA-2025-23-53")["applicability_rules"]
    return "yes" if model in rule["aircraft_models"] else "no"

def eval_easa(model: str, msn: int, mods: str):
    rule = get_rule("EASA-2025-0254R1")["applicability_rules"]
    if model not in rule["aircraft_models"]:
        return "not applicable"
    mods_norm = normalize(mods)
    for ex in rule["excluded_if_modifications"]:
        if ex["applies_to"].lower() in model.lower():
            if ex["type"] == "mod_production" and match_mod_production(mods_norm, ex["id"]):
                return "no"
            if ex["type"] == "service_bulletin" and match_sb_rev(mods_norm, ex["sb"], ex["rev"]):
                return "no"
    return "yes"

def evaluate(ac: Dict[str, Any]):
    return {
        "model": ac["model"],
        "msn": ac["msn"],
        "mods": ac["mods"],
        "FAA-2025-23-53": eval_faa(ac["model"]),
        "EASA-2025-0254R1": eval_easa(ac["model"], ac["msn"], ac["mods"])
    }

if __name__ == "__main__":
    aircraft_list = [
        {"model":"MD-11","msn":48123,"mods":""},
        {"model":"DC-10-30F","msn":47890,"mods":""},
        {"model":"Boeing 737-800","msn":30123,"mods":""},
        {"model":"A320-214","msn":5234,"mods":""},
        {"model":"A320-232","msn":6789,"mods":"mod 24591 (production)"},
        {"model":"A320-214","msn":7456,"mods":"SB A320-57-1089 Rev 04"},
        {"model":"A321-111","msn":8123,"mods":""},
        {"model":"A321-112","msn":364,"mods":"mod 24977 (production)"},
        {"model":"A319-100","msn":9234,"mods":""},
        {"model":"MD-10-10F","msn":46234,"mods":""}
    ]

    for ac in aircraft_list:
        print(evaluate(ac))

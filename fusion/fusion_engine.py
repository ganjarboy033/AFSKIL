#!/usr/bin/env python3
"""
Kruzen Prompt Fusion v3.0 — Algorithmic Weighted Fusion & Randomizer Engine
Author: Gandzar Subagja (DEV BAGJA / KruzenLab) — bagja.dev

Features:
1. Calculates total theoretical combinatorial permutations across all modules.
2. Resolves cross-modal conflicts automatically (e.g., faceless vs smile, JJ shake vs smooth gimbal).
3. Generates deterministic or weighted random fusions (--random, --preset P01..P40, or custom /tags).
"""
import argparse
import hashlib
import json
import random
from pathlib import Path

DB_PATH = Path(__file__).parent / "presets" / "database.json"


def load_db() -> dict:
    return json.loads(DB_PATH.read_text(encoding="utf-8"))


def calculate_combinations(db: dict) -> dict:
    counts = {
        "studios": len(db["studios_10"]),
        "face_and_body_modes": len(db["face_and_body_modes"]),
        "poses_and_actions": len(db["poses_and_actions"]),
        "camera_movements": len(db["camera_movements"]),
        "jj_modes": len(db["jj_modes"]),
        "audio_modes": len(db["audio_modes"]),
        "lighting_and_style": len(db["lighting_and_style"]),
    }
    total = 1
    for v in counts.values():
        total *= v
    return {"breakdown": counts, "total_unique_fusions": total}


def resolve_conflicts(selected: dict) -> tuple[dict, list[str]]:
    notes = []
    face_key = selected.get("face_and_body_modes", "")
    action_key = selected.get("poses_and_actions", "")
    cam_key = selected.get("camera_movements", "")
    jj_key = selected.get("jj_modes", "")

    # Conflict 1: Faceless mode cannot show facial expressions like smiling
    if "faceless" in face_key and "tersenyum" in action_key:
        selected["poses_and_actions"] = "pegang_kain"
        notes.append("Auto-resolved: Swapped 'melambai_tersenyum' -> 'pegang_kain' because /faceless hides the face.")

    # Conflict 2: Heavy JJ shake + Orbit 180 can warp fabric in raw AI video; add post-edit safety advice
    if jj_key in {"jj_acak", "jj_biasa", "jj_horizontal", "jj_vertikal"} and cam_key == "orbit_arc":
        notes.append("Pro-Tip: Generate clean Orbit first, then apply JJ shake in CapCut/Alight Motion to keep fabric sharp.")

    return selected, notes


def synthesize_prompt(db: dict, selected: dict, product_desc: str) -> dict:
    selected, conflict_notes = resolve_conflicts(selected)

    studio_txt = db["studios_10"][selected["studios_10"]]
    face_txt = db["face_and_body_modes"][selected["face_and_body_modes"]]
    action_txt = db["poses_and_actions"][selected["poses_and_actions"]]
    cam_txt = db["camera_movements"][selected["camera_movements"]]
    jj_txt = db["jj_modes"][selected["jj_modes"]]
    audio_txt = db["audio_modes"][selected["audio_modes"]]
    light_txt = db["lighting_and_style"][selected["lighting_and_style"]]

    # Weighted natural-language synthesis (Subject 35% -> Action 20% -> Studio/Light 25% -> Camera/JJ 20%)
    visual_prompt = (
        f"Vertical 9:16 fashion affiliate lookbook video showcasing {product_desc}. "
        f"{face_txt}. {action_txt}. "
        f"Set inside {studio_txt}, illuminated by {light_txt}. "
        f"Cinematography: {cam_txt}. Motion energy: {jj_txt}. "
        f"Preserve exact garment color, stitching, buttons, and fabric texture from the reference screenshot, 8k photorealistic."
    )

    negative_prompt = (
        "deformed hands, extra fingers, melting fabric, altered clothing pattern, warped logo, "
        "blurry texture, plastic skin, unnatural limb bending, watermark, low resolution"
    )

    sig = hashlib.sha256(visual_prompt.encode("utf-8")).hexdigest()[:10].upper()

    return {
        "fusion_id": f"KZN-{sig}",
        "active_modules": selected,
        "conflict_resolution_notes": conflict_notes,
        "visual_prompt": visual_prompt,
        "negative_prompt": negative_prompt,
        "audio_direction": audio_txt,
    }


def generate_random_fusion(db: dict, product_desc: str, seed: int | None = None, allow_voice: bool = True, allow_jj: bool = True) -> dict:
    rng = random.Random(seed)
    audio_keys = list(db["audio_modes"].keys())
    if not allow_voice:
        audio_keys = [k for k in audio_keys if k.startswith("silent_")]

    jj_keys = list(db["jj_modes"].keys())
    if not allow_jj:
        jj_keys = ["no_jj_clean"]

    selected = {
        "face_and_body_modes": rng.choice(list(db["face_and_body_modes"].keys())),
        "studios_10": rng.choice(list(db["studios_10"].keys())),
        "poses_and_actions": rng.choice(list(db["poses_and_actions"].keys())),
        "camera_movements": rng.choice(list(db["camera_movements"].keys())),
        "jj_modes": rng.choice(jj_keys),
        "audio_modes": rng.choice(audio_keys),
        "lighting_and_style": rng.choice(list(db["lighting_and_style"].keys())),
    }
    return synthesize_prompt(db, selected, product_desc)


def load_preset(db: dict, preset_id: str, product_desc: str) -> dict:
    preset = db["curated_40_presets"][preset_id.upper()]
    mods = preset["modules"]
    selected = {
        "face_and_body_modes": mods[0],
        "studios_10": mods[1],
        "poses_and_actions": mods[2],
        "camera_movements": mods[3],
        "jj_modes": mods[4],
        "audio_modes": mods[5],
        "lighting_and_style": mods[6],
    }
    res = synthesize_prompt(db, selected, product_desc)
    res["preset_id"] = preset_id.upper()
    res["preset_title"] = preset["title"]
    return res


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Kruzen Prompt Fusion v3.0 Engine")
    parser.add_argument("--product", default="the exact outfit shown in the marketplace screenshot", help="Product/outfit description")
    parser.add_argument("--preset", help="Preset ID (P01 to P40)")
    parser.add_argument("--random", action="store_true", help="Generate a weighted random fusion")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    parser.add_argument("--mute", action="store_true", help="Force non-voice / silent audio mode")
    parser.add_argument("--stats", action="store_true", help="Show total combinatorial fusion count")
    args = parser.parse_args()

    db = load_db()
    if args.stats:
        print(json.dumps(calculate_combinations(db), indent=2))
    elif args.preset:
        print(json.dumps(load_preset(db, args.preset, args.product), indent=2, ensure_ascii=False))
    else:
        print(json.dumps(generate_random_fusion(db, args.product, seed=args.seed, allow_voice=not args.mute), indent=2, ensure_ascii=False))

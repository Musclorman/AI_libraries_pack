#!/usr/bin/env python3
"""Expand the low-poly fantasy pack with deterministic, individually usable assets.

Run from any directory with Python 3.10+:
    python tools/generate_expansion.py

The generator writes 1,200 OBJ prop meshes and metadata files, 120 recipe INIs,
200 animation INIs, and updates the root pack.ini with a generated-assets index.
All geometry is procedural and uses no external packages or downloaded content.
"""
from __future__ import annotations

import argparse
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEMES = [
    ("heroic", "Heroic Fantasy", "hero, fantasy, relic"),
    ("spectral", "Spectral and Supernatural", "spectral, supernatural, magic"),
    ("vigilante", "Superhero Gear", "superhero, comic, guardian"),
    ("corsair", "Pirate Treasures", "pirate, corsair, nautical"),
    ("marionette", "Dolls and Marionettes", "doll, puppet, marionette"),
    ("beast", "Monster Relics", "monster, creature, relic"),
]
FORMS = ["sabre", "talisman", "buckler", "scepter", "hook", "relic"]
PALETTES = ["brass", "moonstone", "enamel_red", "enamel_blue", "copper_patina", "neon_cyan"]


def cube(lines: list[str], offset: int, center: tuple[float, float, float], half: tuple[float, float, float]) -> int:
    x, y, z = center
    a, b, c = half
    vertices = [
        (x-a,y-b,z-c),(x+a,y-b,z-c),(x+a,y+b,z-c),(x-a,y+b,z-c),
        (x-a,y-b,z+c),(x+a,y-b,z+c),(x+a,y+b,z+c),(x-a,y+b,z+c),
    ]
    for vx, vy, vz in vertices:
        lines.append(f"v {vx:.5f} {vy:.5f} {vz:.5f}")
    faces = [(1,4,3,2),(1,2,6,5),(2,3,7,6),(3,4,8,7),(4,1,5,8),(5,6,7,8)]
    for face in faces:
        lines.append("f " + " ".join(str(offset + i) for i in face))
    return offset + 8


def blade(lines: list[str], offset: int, width: float, length: float, depth: float) -> int:
    points = [(-width/2,-0.05,-depth/2),(width/2,-0.05,-depth/2),(width/2,-0.05,depth/2),(-width/2,-0.05,depth/2),
              (0.0,length,-depth/2),(0.0,length,depth/2)]
    for x,y,z in points:
        lines.append(f"v {x:.5f} {y:.5f} {z:.5f}")
    for face in [(1,4,3,2),(1,2,5),(2,3,6,5),(3,4,6),(4,1,5,6)]:
        lines.append("f " + " ".join(str(offset+i) for i in face))
    return offset + len(points)


def octahedron(lines: list[str], offset: int, radius: float) -> int:
    pts = [(0,radius,0),(radius,0,0),(0,0,radius),(-radius,0,0),(0,0,-radius),(0,-radius,0)]
    for x,y,z in pts:
        lines.append(f"v {x:.5f} {y+0.12:.5f} {z:.5f}")
    for f in [(1,2,3),(1,3,4),(1,4,5),(1,5,2),(6,3,2),(6,4,3),(6,5,4),(6,2,5)]:
        lines.append("f " + " ".join(str(offset+i) for i in f))
    return offset + len(pts)


def mesh(name: str, form: str, material: str, seed: int) -> str:
    rng = random.Random(seed)
    lines = [f"# Procedural low-poly {form}: {name}", f"usemtl {material}"]
    at = 1
    width = rng.uniform(0.035, 0.075)
    length = rng.uniform(0.16, 0.27)
    if form in ("sabre", "hook"):
        at = blade(lines, at, width, length, rng.uniform(0.018, 0.035))
        at = cube(lines, at, (0, -0.07, 0), (0.075, 0.014, 0.045))
        at = cube(lines, at, (0, -0.17, 0), (0.018, 0.075, 0.018))
        if form == "hook":
            at = cube(lines, at, (0.038, 0.12, 0), (0.022, 0.075, 0.018))
            at = cube(lines, at, (0.065, 0.17, 0), (0.038, 0.018, 0.018))
    elif form == "talisman":
        at = octahedron(lines, at, rng.uniform(0.075, 0.12))
        at = cube(lines, at, (0, -0.12, 0), (0.012, 0.06, 0.012))
    elif form == "buckler":
        at = cube(lines, at, (0, 0, 0), (rng.uniform(0.09,0.13), rng.uniform(0.12,0.16), 0.025))
        at = octahedron(lines, at, 0.045)
    elif form == "scepter":
        at = cube(lines, at, (0, -0.02, 0), (0.018, 0.18, 0.018))
        at = octahedron(lines, at, rng.uniform(0.055, 0.09))
        at = cube(lines, at, (0, -0.19, 0), (0.04, 0.018, 0.035))
    else:
        at = cube(lines, at, (0, 0, 0), (0.09, 0.09, 0.055))
        at = octahedron(lines, at, rng.uniform(0.04, 0.07))
        at = cube(lines, at, (0, -0.13, 0), (0.025, 0.05, 0.025))
    return "\n".join(lines) + "\n"


def metadata(name: str, display: str, keywords: str, material: str) -> str:
    return (f"[asset]\nname = {display}\nname.fr = {display}\n"
            f"description = Procedural low-poly {display.lower()} accessory for a fantasy character\n"
            f"description.fr = Accessoire low-poly {display.lower()} pour personnage fantasy\n"
            "author = Musclorman\nai_generator = GitHub Copilot\nversion = 0.1.0\nlicense = CC0-1.0\n"
            f"[tags]\nkeywords = {keywords}, low-poly, generated\n"
            f"[material]\nname = {material}\n[technical]\nshading = flat\n")


def write_props(root: Path, count: int) -> None:
    for i in range(count):
        theme_id, theme, tags = THEMES[i % len(THEMES)]
        form = FORMS[(i // len(THEMES)) % len(FORMS)]
        material = PALETTES[(i * 7 + i // 11) % len(PALETTES)]
        slug = f"{theme_id}_{form}_{i+1:04d}"
        folder = root / "parts" / "holding_R" / slug
        folder.mkdir(parents=True, exist_ok=True)
        display = f"{theme} {form.title()} {i+1:04d}"
        (folder / "hand_R.obj").write_text(mesh(display, form, material, i + 4100), encoding="utf-8")
        (folder / f"{slug}.ini").write_text(metadata(slug, display, f"{tags}, {form}", material), encoding="utf-8")


def write_recipes(root: Path, count: int) -> None:
    heads = ["head_square", "head_wide", "head_round", "head_tall"]
    expressions = ["heroic", "determined", "confident", "eerie", "fierce", "regal"]
    tops = ["longsleeve", "coat", "tunic", "dress"]
    bottoms = ["pants_long", "robe_skirt", "pants_short", "pants_long"]
    colors = ["#315f9e", "#ba3944", "#4f9b88", "#7656a5", "#bc8c3d", "#24232b", "#40f4e8", "#c87972"]
    for i in range(count):
        theme_id, theme, tags = THEMES[i % len(THEMES)]
        slug = f"{theme_id}_adventurer_{i+1:03d}"
        accent = colors[(i * 3) % len(colors)]
        secondary = colors[(i * 5 + 2) % len(colors)]
        text = (f"[asset]\nname = {theme} Adventurer {i+1:03d}\nname.fr = Aventurier {theme} {i+1:03d}\n"
                f"description = Original {theme.lower()} character variant number {i+1}\n"
                f"description.fr = Variante de personnage {theme.lower()} numéro {i+1}\n"
                "author = Musclorman\nai_generator = GitHub Copilot\nversion = 0.1.0\nlicense = CC0-1.0\n"
                f"[tags]\nkeywords = {tags}, character, variant, low-poly\n"
                f"[parts]\nhead = {heads[i % len(heads)]}\neyes = eyes_round\n"
                f"top = {tops[i % len(tops)]}\nbottom = {bottoms[i % len(bottoms)]}\n"
                "shoes = boots\n"
                f"[face]\nexpression = {expressions[i % len(expressions)]}:0.55\n"
                f"[proportions]\ntorso.width = {0.92 + (i % 7) * 0.03:.2f}\n"
                f"arms.width = {0.94 + (i % 5) * 0.035:.2f}\nscale = 1.0\n"
                f"[colors]\nskin = #c58f68\ntop = {accent}\nbottom = {secondary}\ncloth = {colors[(i+4)%len(colors)]}\n")
        (root / "recipes" / f"{slug}.ini").write_text(text, encoding="utf-8")


def write_animations(root: Path, count: int) -> None:
    motions = ["guardian_stance", "spell_summon", "corsair_lookout", "doll_dance", "beast_snarl", "heroic_vow", "spectral_float", "victory_pose"]
    categories = ["action", "magic", "gesture", "combat", "idle"]
    for i in range(count):
        theme_id, theme, tags = THEMES[i % len(THEMES)]
        motion = motions[(i // len(THEMES)) % len(motions)]
        slug = f"{theme_id}_{motion}_{i+1:03d}"
        sign = -1 if i % 2 else 1
        lean = 6 + (i % 9) * 2
        arm = 18 + (i % 8) * 6
        duration = 1.2 + (i % 9) * 0.2
        category = categories[i % len(categories)]
        text = (f"[asset]\nname = {theme} {motion.replace('_',' ').title()} {i+1:03d}\n"
                f"name.fr = {motion.replace('_',' ').title()} {theme} {i+1:03d}\n"
                f"description = Original looping {motion.replace('_',' ')} animation for {theme.lower()} characters\n"
                f"description.fr = Animation en boucle {motion.replace('_',' ')} pour personnages {theme.lower()}\n"
                "author = Musclorman\nai_generator = GitHub Copilot\nversion = 0.1.0\nlicense = CC0-1.0\n"
                f"[tags]\nkeywords = {tags}, animation, {motion.replace('_',', ')}, low-poly\n"
                f"[animation]\nduration_seconds = {duration:.1f}\nframes = {int(duration*20)}\ncategory = {category}\n"
                "[options]\nflat_feet = yes\nbob_scale = legs\n[keyframes]\n"
                f"torso.rx = 0:0, 0.25:{sign*lean}, 0.75:{sign*lean}, 1:0\n"
                f"head.rz = 0:0, 0.25:{sign*(i%12+4)}, 0.75:{-sign*(i%12+4)}, 1:0\n"
                f"upperarm_L.rx = 0:0, 0.25:{-arm}, 0.75:{-arm}, 1:0\n"
                f"upperarm_R.rx = 0:0, 0.25:{arm}, 0.75:{arm}, 1:0\n"
                f"forearm_L.rx = 0:0, 0.25:{-arm//2}, 0.75:{-arm//2}, 1:0\n"
                f"forearm_R.rx = 0:0, 0.25:{arm//2}, 0.75:{arm//2}, 1:0\n"
                f"bob = 0:0, 0.25:{(i%5-2)*0.01:.2f}, 0.75:{(i%5-2)*0.01:.2f}, 1:0\n")
        (root / "animation_assets" / f"{slug}.ini").write_text(text, encoding="utf-8")


def update_index(root: Path, props: int, recipes: int, animations: int) -> None:
    path = root / "pack.ini"
    current = path.read_text(encoding="utf-8") if path.exists() else ""
    marker = "[generated_expansion]"
    if marker in current:
        current = current[:current.index(marker)].rstrip() + "\n\n"
    current += (f"{marker}\nprops_directory = parts/holding_R\nprops_count = {props}\n"
                f"recipes_directory = recipes\nrecipes_count = {recipes}\n"
                f"animations_directory = animation_assets\nanimations_count = {animations}\n"
                "generated_by = tools/generate_expansion.py\n")
    path.write_text(current, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (defaults to this checkout)")
    parser.add_argument("--props", type=int, default=1200)
    parser.add_argument("--recipes", type=int, default=120)
    parser.add_argument("--animations", type=int, default=200)
    args = parser.parse_args()
    if min(args.props, args.recipes, args.animations) < 0:
        parser.error("asset counts must be non-negative")
    root = args.root.resolve()
    write_props(root, args.props)
    write_recipes(root, args.recipes)
    write_animations(root, args.animations)
    update_index(root, args.props, args.recipes, args.animations)
    print(f"Generated {args.props} OBJ props, {args.recipes} recipes, and {args.animations} animations under {root}")


if __name__ == "__main__":
    main()

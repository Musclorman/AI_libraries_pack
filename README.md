# Expanded Humanoid Character Library

An asset overlay for `lowpoly_characters` 0.0.1. Includes expanded animal-folk and aquatic recipes, fantasy heroes and villains, pirates, dolls and puppets, custom heads and held props, expressions, animations, and material sets.

## 3D mesh stability

For asset-authoring rules that help prevent surface flicker (z-fighting) in current and future models, see [3D mesh stability](docs/3d-mesh-stability.md). This repository contains assets, not the 3D viewer; renderer-side depth-buffer or texture/shader bugs must be corrected in the viewer itself.

## Material pack

The material pack contains 2,337 definitions, including 2,100 new palette variants across twenty-one themes, stored under `materials/`. Each category file uses the same `[material.<id>]` fields as the compatible library's `materials.ini` (`color`, `metallic`, `roughness`, etc.). This overlay does not include its own `materials.ini` or root `pack.ini`; merge the category files into the compatible library's material index as required.

## Recipe variants

The `recipes/` directory includes 100 additional low-poly character recipes spanning ten original settings and ten professions, alongside variants extending the heroic fantasy, supernatural, superhero, pirate, doll/marionette, monster, and science-fiction archetypes.

The `animation_assets/` directory contains 1,016 animation clips, including 1,000 new variations across 25 motion families.

Install the character overlay by copying `parts/`, `recipes/`, `expressions/`, `animation_assets/`, and `materials/` into a compatible library checkout. Merge the material category files into that library's material index as its tooling requires. Stock variants referenced by recipes are provided by the base library.

Validate from the library root:

```bash
python asset_tool.py ini parts
python asset_tool.py ini recipes
python asset_tool.py ini expressions
python asset_tool.py ini animation_assets
python asset_tool.py validate parts
python asset_tool.py validate recipes
python asset_tool.py validate expressions
python asset_tool.py validate animation_assets
```

Run `python assemble.py recipes/<name>.ini` to assemble a recipe. Generated previews and GLBs are omitted and can be regenerated with the library tools.

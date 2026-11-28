# Expanded Humanoid Character Library

An asset overlay for `lowpoly_characters` 0.0.1. Includes expanded animal-folk and aquatic recipes, fantasy heroes and villains, pirates, dolls and puppets, custom heads and held props, expressions, animation assets, and a themed material library.

## Material pack

The 216 additional materials are stored under `materials/` and indexed by the root `pack.ini`. Each category file uses the same `[material.<id>]` fields as `materials.ini` (`color`, `metallic`, `roughness`, and optional `emissive`). The categories cover heroic fantasy, supernatural effects, superhero suits and armor, pirate gear, dolls and puppets, and monsters. Copy the desired category definitions into the compatible library's `materials.ini` when installing them alongside the character assets.

## Recipe variants

The `recipes/` directory now includes 24 additional character recipes that extend the existing heroic fantasy, supernatural, superhero, pirate, doll/marionette, and monster archetypes. The root `pack.ini` indexes this addition. Variants reuse the pack's established recipe format and base-library parts, so they can be assembled with the compatible character library.

Install the character overlay by copying `parts/`, `recipes/`, `expressions/`, `animation_assets/`, and `materials.ini` into a compatible library checkout. Stock variants referenced by recipes are from the library's default assets. The optional expanded materials are in `materials/`; see `pack.ini` for the category index.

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

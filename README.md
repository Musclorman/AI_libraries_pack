# Expanded Humanoid Character Library

An asset overlay for `lowpoly_characters` 0.0.1. Includes expanded animal-folk and aquatic recipes, fantasy heroes and villains, pirates, dolls and puppets, custom heads and held props, expressions, looping animations, and extra material definitions.

Install by copying `parts/`, `recipes/`, `expressions/`, `animation_assets/`, and `materials.ini` into a compatible library checkout. Stock variants referenced by recipes are from the library's `docs/asset_spec.json`; custom variants live here.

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

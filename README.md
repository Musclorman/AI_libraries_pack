# AI Libraries Pack

Low-poly character recipes and modular head assets for the `lowpoly_characters` library (0.0.1). This repository is an overlay: recipes intentionally reuse stock parts listed in `docs/asset_spec.json`; install/merge these `parts/` and `recipes/` directories into the library before assembling.

## Included characters

Alien, ghost, vampire, wolf-man, fish-man, cow-man, plant-man, reptile-man, chicken-man, prince, princess, king, queen, robot, cyborg, mecha, insectoid, and monster.

## Build

From the root of the `lowpoly_characters` library after copying these folders:

```bash
python asset_tool.py ini parts/head
python asset_tool.py ini recipes
python asset_tool.py validate parts/head
python asset_tool.py validate recipes
```

Then assemble a recipe, for example `python assemble.py recipes/alien.ini`. The stock library supplies the referenced body, apparel, and accessory variants. Custom heads use separate face features so the library's standard face defaults are applied automatically.

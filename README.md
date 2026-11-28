# AI Libraries Pack

Modular low-poly character recipes and custom parts for `lowpoly_characters` 0.0.1. This is an overlay: install or copy `parts/`, `recipes/`, `animation_assets/`, and `expressions/` into the library root. Recipes use stock variants from `docs/asset_spec.json` as well as the custom parts in this repository.

## Characters

Alien, ghost, vampire, wolf-man, fish-man, cow-man, plant-man, reptile-man, chicken-man, prince, princess, king, queen, robot, cyborg, mecha, insectoid, and monster.

## Custom assets

- Four bespoke angular character heads plus the initial set of creature heads.
- Gold royal crown, jeweled tiara, and medallion.
- `alien_greet`, `royal_salute`, and `monster_roar` animation assets.
- `curious`, `regal`, and `snarl` facial expressions.

## Install and validate

Copy the folders into the root of a compatible `lowpoly_characters` checkout, then run:

```bash
python asset_tool.py ini parts
python asset_tool.py ini recipes
python asset_tool.py ini animation_assets
python asset_tool.py ini expressions
python asset_tool.py validate parts
python asset_tool.py validate recipes
python asset_tool.py validate animation_assets
python asset_tool.py validate expressions
```

Assemble a character, for example: `python assemble.py recipes/alien.ini`. Preview assets and test custom animations with the corresponding tools in the library. Generated previews, characters, and GLBs are intentionally not committed.

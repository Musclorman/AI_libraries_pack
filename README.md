# AI Libraries Pack

Character recipes and modular low-poly parts for the `lowpoly_characters` 0.0.1 library. This repository is an overlay: copy `parts/`, `recipes/`, `expressions/`, and `animation_assets/` into a compatible library checkout. Stock apparel and accessories referenced by recipes are listed in that library's `docs/asset_spec.json`.

## Character themes

Creature and royal characters, cartoon/anime/clay/puppet/doll/clown characters, and the newest panda, aquatic, fantasy, superhero, pirate, athlete, robot, ninja, villager, and rabbit-folk recipes.

## Custom additions in this expansion

- Panda and shark-folk modular heads, pirate tricorn, and ninja hood.
- `heroic`, `playful`, and `focused` expressions.
- `ninja_ready`, `pirate_salute`, and `victory_pose` animations.

## Validate

From the root of a compatible `lowpoly_characters` checkout:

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

Generated previews and assembled models are not committed; regenerate them with the library tools.

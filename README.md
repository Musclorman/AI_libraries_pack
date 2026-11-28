# AI Libraries Pack

Modular low-poly character recipes and custom parts for `lowpoly_characters` 0.0.1. Install or copy `parts/`, `recipes/`, `animation_assets/`, and `expressions/` into a compatible library checkout. Recipes can use the library's stock variants listed in `docs/asset_spec.json`.

## Characters

Creature and royal characters from the earlier pack, plus dwarf, witch, dragonkin, mermaid, skeleton, and mushroom folk.

## Additional custom assets

- Custom dwarf head, witch hat, and crystal staff.
- `eerie`, `confident`, and `determined` facial expressions.
- `spellcast`, `dragon_roar`, and `float_loop` animations.

## Validate in the library checkout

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

Generated previews, assembled characters, and GLBs are not committed; regenerate them with the library tools.

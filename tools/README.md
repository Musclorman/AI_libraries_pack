# Procedural fantasy pack expansion

Run `python tools/generate_expansion.py` from a checkout of this repository to create:

- 1,200 individually addressable low-poly OBJ props (each with an asset INI) in `parts/holding_R/`;
- 120 themed recipe variants in `recipes/`;
- 200 animation INIs in `animation_assets/`;
- an updated `[generated_expansion]` index in the root `pack.ini`.

The generator is deterministic, uses only Python's standard library, and can be tuned with `--props`, `--recipes`, and `--animations`. For example, `python tools/generate_expansion.py --props 1500 --recipes 160 --animations 250`. It creates original procedural meshes and requires no downloaded assets.

After generation, validate from the compatible library root with `python asset_tool.py ini parts`, `python asset_tool.py ini recipes`, `python asset_tool.py ini animation_assets`, followed by the corresponding `validate` commands.

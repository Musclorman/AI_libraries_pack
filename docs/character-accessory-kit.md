# Modular character accessory kit

Reusable low-poly hats and handheld accessories for characters in this asset pack. The meshes use the same head/hand attachment conventions as the existing hat and held-prop assets.

## Included 3D parts

Hats (`parts/hat/<id>/`): `baseball_cap`, `knit_beanie`, `safety_helmet`, and `chef_toque`.

Handheld accessories (`parts/holding_R/<id>/`): `smartphone`, `tablet`, `travel_mug`, and `tool_pouch`.

## Using them in a character recipe

Add a hat under `[parts]` with `hat = <id>`, or choose a held accessory with `holding_R = <id>`. For example:

```ini
[parts]
hat = baseball_cap
holding_R = smartphone
```

These are optional, shareable building blocks rather than forced additions: choose a prop and headwear appropriate to each character's role, avoid assigning multiple competing values to the same attachment slot, and review the assembled model to confirm fit and grip alignment. The pack cannot automatically give every character a suitable hat or prop without changing each recipe and validating the attachment against that character's model.

Meshes are deliberately simple, flat-shaded OBJ geometry. See `docs/3d-mesh-stability.md` for mesh authoring guidance.

# Hand accessories (future slot)

This directory contains hand-worn accessory prototypes prepared for a future `hand_accessories` slot. The current library spec does not define this slot, so these variants are not yet selectable from recipes and are not claimed to pass the current slot validator.

## Attachment convention

Each prototype uses `hand_R.obj`, with the origin at the `hand_R` wrist pivot. Meshes are small, rigid, flat-shaded OBJ pieces in meters, positioned around the back of the hand/wrist. Materials use names supported by `docs/asset_spec.json`.

For future integration, add `hand_accessories` to the library slot list and map the slot variant to the corresponding hand bone. Mirror/re-export geometry for `hand_L` if the runtime does not mirror accessories automatically.

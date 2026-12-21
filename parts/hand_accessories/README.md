# Hand accessories (future slot)

This directory contains 28 original prototypes and 300 additional distinct, procedurally generated low-poly handheld props prepared for a future `hand_accessories` slot. The collection includes tools, fictional weapons, containers, books, instruments, utility props, and decorative items. The current library spec does not define this slot, so these assets are not yet selectable from recipes and are not claimed to pass the current slot validator.

## Attachment convention

Each asset uses `hand_R.obj` in the existing `hand_R` coordinate frame. Wearable prototypes sit around the back of the hand/wrist; handheld props place their grip near the hand anchor. Meshes are small, rigid, flat-shaded OBJ pieces in meters. Material names follow the compatible library's existing OBJ conventions.

For future integration, add `hand_accessories` to the library slot list and map the slot variant to the corresponding hand bone. Mirror/re-export geometry for `hand_L` if the runtime does not mirror accessories automatically.

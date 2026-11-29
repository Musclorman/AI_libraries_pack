# 3D mesh stability and z-fighting

This repository is an asset pack, not the 3D viewer or renderer. OBJ assets contain geometry and material assignments; they cannot change the viewer's depth-buffer configuration. If surfaces flicker while a model is rotated, first determine whether the cause is z-fighting (two surfaces compete for the same depth-buffer value) or a texture/material/shader issue.

## Rules for existing and future assets

- Do not leave duplicate faces or coincident, overlapping surfaces in an OBJ. When two parts meet, join them or remove the hidden internal faces rather than placing both faces on the same plane.
- Avoid duplicate vertices and faces when exporting or merging meshes. Check that OBJ face indices are valid and that each visible surface has consistent winding and normals.
- Keep separate geometry only when it is intentionally animated or independently movable. Leave a small, visually appropriate gap between independently moving surfaces; do not use coplanar geometry as a decal.
- For markings that must sit on a surface, use the viewer's supported decal/material solution or a small deliberate offset. Do not rely on coincident polygons.
- Re-export and inspect each asset from multiple angles, including grazing angles, after mesh edits. Repeat after changing materials or combining parts.

## Viewer / renderer integration

The viewer should use a depth buffer with an appropriate precision and camera near/far range. Avoid an unnecessarily tiny near plane or excessively distant far plane; together they reduce depth precision and make z-fighting more likely. Ensure opaque surfaces use a consistent depth test and write depth. For intentionally layered overlays, use a supported polygon offset/decal path rather than disabling depth testing for the whole model. Transparent materials require a separate, deliberate sorting/depth-write policy.

These are complementary safeguards: renderer settings cannot reliably fix coincident geometry, and mesh cleanup cannot correct a faulty texture sampler, shader, or transparency setup. Diagnose the reported symptom in the viewer before changing assets broadly.

## French

Ce dépôt contient des ressources, pas le visualiseur ni son moteur de rendu. Les fichiers OBJ définissent la géométrie et les matériaux, mais ne permettent pas de régler le tampon de profondeur du visualiseur. Un scintillement pendant la rotation peut être du *z-fighting* (deux surfaces se disputent la même valeur de profondeur), mais aussi provenir des textures, des matériaux ou des shaders.

Pour les ressources existantes et futures : ne laissez pas de faces dupliquées ni de surfaces coplanaires superposées ; supprimez les faces internes cachées lorsque des pièces se rejoignent ; vérifiez les indices, l'orientation et les normales des faces ; gardez un espace adapté entre les pièces mobiles ; et utilisez le système de décalage/décalque pris en charge par le visualiseur pour les détails posés sur une surface. Inspectez chaque modèle sous plusieurs angles, notamment en vue rasante.

Côté visualiseur, utilisez un tampon de profondeur adapté, réduisez l'écart inutile entre les plans proche et lointain de la caméra, et réservez le décalage de polygone aux superpositions intentionnelles. Ces mesures ne remplacent pas le nettoyage du maillage. Une correction complète du clignotement dans le visualiseur nécessite son code source et un exemple de modèle affecté.

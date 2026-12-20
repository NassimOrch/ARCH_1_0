# Notes de livraison / Release notes

## Français

- Le livrable est une seule archive ZIP. La taille réelle sera indiquée dans le message de livraison ; le seuil de découpage est 200 000 000 octets.
- Si une version dépasse ce seuil, `scripts/split_release.py` produit des morceaux et un manifeste `.parts.json`. `scripts/reassemble_release.py` reconstitue l'archive et vérifie la taille, le SHA-256 de chaque morceau, le SHA-256 global et le CRC ZIP.
- Le mécanisme de découpage/réassemblage a été testé sur une archive ZIP de test en trois parties, puis le fichier de test a été retiré du projet.
- Après extraction, lancer `python scripts/verify_release.py` pour vérifier les empreintes de tous les fichiers livrés et la séparation des données.
- Sur Windows, `verify_release.bat` effectue ce contrôle.
- Les `.bat` sont fournis, mais l'environnement de génération était Linux : ils n'ont pas été exécutés sur une machine Windows réelle.

## English

- The deliverable is a single ZIP archive. Its actual size is stated in the delivery message; the splitting threshold is 200,000,000 bytes.
- If a future build exceeds that threshold, `scripts/split_release.py` writes parts and a `.parts.json` manifest. `scripts/reassemble_release.py` reassembles the archive and verifies each part's size/SHA-256, the complete archive SHA-256 and ZIP CRC.
- The split/reassembly process was tested on a disposable three-part ZIP, and the test archive was removed from the project afterwards.
- After extraction, run `python scripts/verify_release.py` to verify all delivered file checksums and the data partition.
- On Windows, `verify_release.bat` runs this verification.
- The `.bat` launchers are included, but the build environment was Linux: they were not executed on a physical Windows machine.

# ARCH 1.0 / 2.0 — prototype de recherche exécutable

## Ce qui est livré

Ce dépôt contient un prototype entraîné de l’architecture ARCH, un pipeline de génération caractère par caractère, une interface locale de chat, les scripts de reconstruction des expériences, les checkpoints et les sorties complètes du test de génération. Il s’agit d’une implémentation de recherche des mécanismes centraux décrits dans `Arch_1_0.tex` et `Arch_2_0.tex`, pas d’une réalisation exhaustive de toutes les variantes spéculatives figurant dans les textes.

## Démarrage Windows

1. Extraire l’archive ZIP dans un dossier local.
2. Double-cliquer sur `setup_windows.bat` (première utilisation).
3. Double-cliquer sur `start_chat.bat`.

L’interface s’ouvre sur `http://127.0.0.1:7860`. Le serveur écoute uniquement en local.

Fichiers utiles :
- `start_chat.bat` : lance l’interface de chat.
- `setup_windows.bat` : crée `.venv`, installe PyTorch CPU et les dépendances.
- `train_model.bat` : relance un entraînement depuis zéro (écrase les checkpoints courants).
- `run_tests.bat` : exécute les tests unitaires.
- `evaluate_holdout.bat` : relance l’évaluation verrouillée sur le holdout interne et réécrit les rapports de génération.

## Entraînement livré

- Corpus d’entraînement source : 147 documents.
- Partition d’apprentissage : 125 documents.
- Holdout interne : 22 documents, retirés du TRAIN avant l’apprentissage.
- Validation source : 33 documents.
- Test OOD source de 76 documents : référencé par l’audit, mais absent des archives fournies ; aucun résultat OOD n’est revendiqué.
- Appareil d’entraînement : CPU (PyTorch 2.10.0+cpu), sans GPU.
- Curriculum exécuté : phase 1 char/st, phase 2 hiérarchie complète, phase 3 continuation du modèle complet avec les termes CCM/CRC actifs. La phase 3 réutilise la même perte composite et n'est pas une calibration CRC isolée.
- 600 mises à jour (200 par phase), batch 16, séquence 64, dimension 64.
- Paramètres : 151 182.
- Meilleure cross-entropy validation : 2,55775.
- Évaluation finale de validation (24 mini-lots) : 2,61939.
- Holdout interne verrouillé : cross-entropy 2,66896, perplexité 14,425.
- Générations conservées : 66 (3 prompts par document), 128 caractères demandés par cas.

Les mesures ne démontrent ni une supériorité sur un Transformer ni une accélération comparée. Le débit mesuré (566,8 caractères/s) est une mesure de génération groupée sur le CPU de l’environnement d’exécution ; ce n’est pas une comparaison contrôlée avec un modèle de référence.

## Architecture implémentée

1. **Dynamic DToken** : séquence de caractères Unicode sans BPE, représentée par cinq niveaux causaux : char, st (segment de trois caractères), emb (préfixe du mot courant), HME (contexte causal local) et méta-caractéristiques.
2. **dTokSpace** : banques de prototypes apprenables, sélection sparse top-k par niveau et perte d’alignement/commitment.
3. **HMCTC / HLCTC-S** : contrôle des niveaux actifs et pondération selon le contexte. En phase 1, seuls char/st sont activés.
4. **Super Attention (Arch 1.0)** : branches Q/K/V indépendantes pour char, st, emb et HME, avec masque causal ; fusion par poids HLCTC.
5. **DperD** : décomposition en blocs latents et activation top-2.
6. **Attention-Revers / CordeDLia (Arch 2.0)** : interactions locales causales fondées sur position, orientation, tension, couleur et chaleur ; force inversement proportionnelle au carré de la distance cordale.
7. **CCM / CRC** : attraction, résonance récursive, tension, compétition inter-niveaux, pré-alignement et champ de résonance contextuelle.
8. **MPS-ADN** : quantification multi-projection et reconstruction latente.
9. **HME refine** : raffinement non linéaire de la représentation.
10. **NUCLEUS-6 (prototype local)** : inspection d’entrée TSN, normalisation conservatrice Sandbox, contrôle de valeurs finies, cache COF borné, empreinte ADN et journal MetaSpace chaîné par hash.

## Résultat de génération : lecture honnête

Le modèle réduit bien la loss sur le corpus fourni, et l’inférence fonctionne. Cependant, les 66 réponses du holdout sont souvent incohérentes et ne démontrent pas encore une capacité de dialogue utile. L’interface est fournie pour inspection expérimentale, pas comme assistant prêt pour la production. Les prompts, continuations de référence et sorties complètes sont dans `reports/generation_review.txt` et `.jsonl`.

## Limites et mécanismes non revendiqués

- Le modèle est caractère-par-caractère et petit ; il n’est pas un modèle de milliards de paramètres.
- La Super Attention utilise des Q/K/V et a un coût quadratique dans la longueur de contexte ; elle ne doit pas être présentée comme une accélération gratuite.
- Attention-Revers est ici une approximation locale causale des équations de cordes, pas une validation de toutes les propriétés géométriques théoriques.
- La fusion topologique complète de cordes, les variantes KAN/RAG/LoRA, la distillation multi-modèle, le VPU spécialisé matériel, le clavier adaptatif en ligne, la plasticité en production, la PKI/quorum distribué, et les systèmes mobiles multi-agents ne sont pas implémentés en intégralité.
- Les affirmations d’AGI, de supériorité sur les Transformers, de réduction de latence ou de mémoire contenues dans les textes sources restent des hypothèses ; elles ne sont pas validées par cette expérience.
- L’archive source ne contenait pas le jeu OOD de 76 documents annoncé dans l’audit. Il est explicitement absent de cette livraison.

## Reproductibilité et intégrité

- Configurations : `artifacts/config.json`.
- Checkpoint sélectionné par validation : `artifacts/arch_model.pt`.
- Checkpoints de fin de chaque phase : `artifacts/phase_1.pt` à `phase_3.pt`.
- Tokenizer : `artifacts/tokenizer.json`.
- Historique : `reports/train_history.json`.
- Métriques holdout : `reports/holdout_metrics.json`.
- Prompts/réponses : `reports/generation_review.jsonl` et `.txt`.
- Données/splits : `data/`.
- Sources théoriques : `docs/sources/`.
- Tests : `tests/`.

Les SHA-256 et le manifeste de livraison se trouvent dans `MANIFEST.sha256` et `release_manifest.json`. Exécuter `python scripts/verify_release.py` après extraction.

## Source méthodologique

Le fichier `docs/sources/prompt.txt` est conservé comme protocole directeur. Il impose notamment l’absence de fuite de test, la conservation des résultats négatifs et l’interdiction de transformer des estimations en gains mesurés.

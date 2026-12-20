# Audit des datasets supplémentaires / Additional dataset audit

## Français

### Inventaire constaté

Le répertoire source `dataset/` a été conservé dans la livraison. Il contient 19 archives ZIP et deux fichiers JSONL :

- `abalone.zip`
- `anonymous+microsoft+web+data.zip`
- `artificial+characters.zip`
- `chess+domain+theories.zip`
- `chess+king+rook+vs+king+knight.zip`
- `chess+king+rook+vs+king+pawn.zip`
- `chess+king+rook+vs+king.zip`
- `computer+hardware.zip`
- `cosmopedia-main.zip`
- `covertype.zip`
- `datasets_arff.zip`
- `heart+disease.zip`
- `internet+advertisements.zip`
- `iris.zip`
- `letter+recognition.zip`
- `logic+theorist.zip`
- `mechanical+analysis.zip`
- `smsspamcollection.zip`
- `wine+quality.zip`

À cela s'ajoutent `batch_dataset.jsonl` et `Screenplay_dataset.jsonl`.

### Contrôles des fichiers conversationnels

| Source | Lignes / enregistrements | Constat |
|---|---:|---|
| `batch_dataset.jsonl` | 784 lignes | 783 enregistrements JSON valides ; dernière ligne (784) malformée ; 783 identifiants uniques, mais seulement 17 contenus textuels de conversation distincts dans l'échantillon inspecté. |
| `Screenplay_dataset.jsonl` | 4 000 lignes | 2 000 identifiants distincts, chacun répété deux fois ; seulement 17 contenus conversationnels distincts dans l'échantillon inspecté. |

Les deux fichiers sont en anglais et les entrées structurées utilisent les rôles system/user/assistant ainsi que des catégories. Des champs `thinking` existent dans des lignes ; ils ne doivent pas être convertis automatiquement en cibles d'entraînement. Les métadonnées, identifiants et catégories ne rendent pas deux copies textuellement identiques indépendantes. Avant tout entraînement, dédupliquer au niveau du contenu, séparer les conversations par source, inspecter les licences et retirer les champs internes non destinés à la génération.

### Nature des archives ZIP

Une grande partie du lot est constituée de données tabulaires/classification ou de domaines spécialisés (UCI et ARFF, abalone, covertype, computer hardware, heart disease, internet advertisements, iris, letter recognition, wine quality, chess, logic theorist, mechanical analysis, artificial characters). Ce ne sont pas spontanément des corpus de texte naturel. Les utiliser pour un LM demanderait une représentation sérialisée stable, une tâche de prédiction définie, le traitement des labels, la séparation train/validation/test et des contrôles de fuite.

`cosmopedia-main.zip` contient un dépôt/code et une licence Apache-2.0, mais pas le corpus massif Cosmopedia lui-même. Le README du dépôt évoque un corpus généré de très grande taille ; cela ne signifie pas que les exemples complets sont inclus dans l'archive fournie ici.

`smsspamcollection.zip` contient un corpus de SMS annoncé à 5 574 messages, ainsi qu'un fichier d'augmentation plus volumineux. Ce corpus est un domaine spécifique, en anglais, avec des labels spam/ham ; il ne doit pas être mélangé sans précaution à un corpus conversationnel généraliste.

### Décision d'entraînement

**Aucun de ces datasets auxiliaires n'a été utilisé pour modifier ou réentraîner `weights.pt` dans cette livraison.** Ce choix est volontaire : les contenus sont hétérogènes, certains fichiers sont dupliqués, une ligne JSONL est invalide, les sources et licences ne sont pas toutes établies de façon homogène, et plusieurs archives ne sont pas des corpus textuels. Les ajouter artificiellement au corpus aurait contaminé le protocole et rendu les résultats moins interprétables.

Le checkpoint livré reste celui de la variante 0.22, entraîné sur le corpus propre inclus dans `training_data/` (147 documents d'entraînement et 33 documents de validation). Les 25 documents de calibration servent à la calibration PCH/proposeur ; les 8 documents monitor sont utilisés pour le rapport de développement hybride et ont déjà participé à la sélection historique du checkpoint. Aucun de ces chiffres ne doit être attribué aux ZIP auxiliaires.

Les fichiers auxiliaires sont distribués pour permettre une phase suivante de curation et de tests ciblés. Leur présence dans le dossier `dataset/` ne signifie pas qu'ils ont été appris par le modèle.

## English

### Observed inventory

The source `dataset/` folder is preserved in this release. It contains 19 ZIP archives and two JSONL files:

- `abalone.zip`
- `anonymous+microsoft+web+data.zip`
- `artificial+characters.zip`
- `chess+domain+theories.zip`
- `chess+king+rook+vs+king+knight.zip`
- `chess+king+rook+vs+king+pawn.zip`
- `chess+king+rook+vs+king.zip`
- `computer+hardware.zip`
- `cosmopedia-main.zip`
- `covertype.zip`
- `datasets_arff.zip`
- `heart+disease.zip`
- `internet+advertisements.zip`
- `iris.zip`
- `letter+recognition.zip`
- `logic+theorist.zip`
- `mechanical+analysis.zip`
- `smsspamcollection.zip`
- `wine+quality.zip`

The two JSONL files are `batch_dataset.jsonl` and `Screenplay_dataset.jsonl`.

### Conversation-file checks

| Source | Lines / records | Finding |
|---|---:|---|
| `batch_dataset.jsonl` | 784 lines | 783 valid JSON records; line 784 is malformed; 783 unique IDs but only 17 distinct conversation text bodies in the inspected sample. |
| `Screenplay_dataset.jsonl` | 4,000 lines | 2,000 distinct IDs, each repeated twice; only 17 distinct conversation bodies in the inspected sample. |

Both files are English. Structured entries use system/user/assistant roles and category labels. Some rows contain `thinking` fields; these should not automatically become training targets. IDs, metadata and labels do not make identical text copies independent samples. Before training, deduplicate by content, separate sources, inspect licenses, and remove internal fields not intended for generation.

### Nature of ZIP archives

Much of the collection consists of tabular/classification or specialized-domain material (UCI and ARFF, abalone, covertype, computer hardware, heart disease, internet advertisements, iris, letter recognition, wine quality, chess, logic theorist, mechanical analysis and artificial characters). These are not naturally general-purpose text corpora. Language-model use would require a stable serialization, a defined prediction task, label handling, train/validation/test isolation and leakage checks.

`cosmopedia-main.zip` contains repository/code and an Apache-2.0 license, but not the large Cosmopedia corpus itself. The repository README describes a much larger generated corpus; that does not mean the full examples are present in the supplied ZIP.

`smsspamcollection.zip` contains a corpus described as 5,574 SMS messages, plus a larger augmented file. It is a narrow English spam/ham dataset and should not be mixed blindly into general conversational training.

### Training decision

**None of these auxiliary datasets was used to modify or retrain `weights.pt` in this release.** This is intentional: the files are heterogeneous, some content is duplicated, one JSONL line is invalid, provenance/licensing is not uniformly established, and several archives are not text corpora. Artificially concatenating them would contaminate the protocol and make results harder to interpret.

The delivered checkpoint remains variant 0.22, trained on the clean corpus included under `training_data/` (147 training documents and 33 validation documents). The 25 calibration documents are used for PCH/proposer calibration; the eight monitor documents are used in the hybrid development report and had already participated in historical checkpoint selection. None of these figures should be attributed to the auxiliary ZIP files.

The auxiliary files are included to support a later curation and task-specific evaluation phase. Their presence under `dataset/` does not mean the model learned from them.

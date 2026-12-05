# NSI Terminale — POO, « diviser pour régner », files, bases de données, traitement de données en tables, réseaux et TD : cours et exercices résolus

Notebooks Jupyter : chaque question est résolue, testée et accompagnée d'une **explication pédagogique**, avec les erreurs fréquentes à éviter.

Pour chaque question, trois blocs toujours séparés : **📝 ÉNONCÉ** (recopié du sujet), **✅ RÉSOLUTION** (la réponse attendue) et **💡 EXPLICATION PÉDAGOGIQUE** (à ne pas recopier).

## Contenu

```
01_POO_Programmation_Orientee_Objet/
├── POO_Cours_et_Exercices_Heros_de_Troie.pdf      sujet
├── heros.py, angle.py, instant.py                 fichiers distribués avec le cours
├── POO_Ex1_Heros_de_Troie_resolution.ipynb        classes, attributs, méthodes, composition
├── POO_Ex2_Angle_resolution.ipynb                 implémenter une API, méthodes spéciales
└── POO_Ex3_Instant_resolution.ipynb               méthodes statiques
02_Diviser_pour_regner_Transcription_PDF/          transcription fidèle du polycopié
02_Diviser_pour_regner_Resolutions/
├── DPR_Ex1_Mots_mysterieux_dichotomie.ipynb       recherche dichotomique
├── DPR_Ex2_Tri_fusion.ipynb                       fusion, tri fusion récursif et itératif
├── DPR_Ex3_Exponentiation_rapide.ipynb            compter les multiplications
├── DPR_Ex4_Ex5_Logarithme_et_croissance.ipynb     log binaire, ordres de grandeur
├── DPR_Ex6_Pavage_triominos.ipynb                 pavage récursif d'une grille 2^k × 2^k
├── DPR_Ex7_Rotation_image.ipynb                   rotation d'image avec / sans tableau
├── DPR_Ex8_Plus_proche_paire_de_points.ipynb      plus courte distance en n log(n)
└── dico.txt, mots.txt, turnbuffon.png             fichiers distribués avec le cours
03_Files_Structure_de_donnees/
├── Files_Cours_et_Exercices.pdf                   sujet
├── file.py                                        la classe File (exercice 1), importée par les autres notebooks
├── FILES_Ex1_Classe_File.ipynb                    implémenter une file (FIFO)
├── FILES_Ex2_Passe_ton_tour_occurrences.ipynb     file auxiliaire, parcourir une file sans la modifier
├── FILES_Ex3_Permutations.ipynb                   modifier une file en place
├── FILES_Ex4_Recherche_et_doublons.ipynb          recherche, file auxiliaire
├── FILES_Ex5_VIN_first.ipynb                      répartir les éléments selon un critère
├── FILES_Ex6_Pile_avec_deux_files.ipynb           une pile (LIFO) avec deux files
└── FILES_Ex7_Nombres_de_Hamming.ipynb             force brute, trois files, optimisation
04_SGBD_Bases_de_donnees/
├── Bases_de_donnees_Cours_et_Exercices.pdf        sujet
├── airports_sql/                                  données de l'exercice 2 (archive airports_sql.zip du cours)
├── countries.csv, velib.sql                       données des exercices 1 et 3 (reconstituées, voir ci-dessous)
├── location_voitures.sql                          données inventées pour tester l'exercice 7
├── SGBD_Ex1_Creation_table_import.ipynb           CREATE TABLE, INSERT, générer un script SQL en Python
├── SGBD_Ex2_Aeroports.ipynb                       SELECT, WHERE, agrégats, jointures, requêtes imbriquées
├── SGBD_Ex3_Velib.ipynb                           jointure par clé étrangère, ORDER BY
├── SGBD_Ex4_Ex5_Cles_primaires.ipynb              choisir une clé primaire
├── SGBD_Ex6_Achats_cles_etrangeres.ipynb          clés étrangères, intégrité référentielle
└── SGBD_Ex7_Location_voitures.ipynb               UPDATE, IS NULL, jointures sur 4 relations
05_Traitement_donnees_Carburant/
├── Prix_du_carburant_Exercices.pdf                sujet
├── prix-des-carburants-en-france-flux-instantane-v2.csv   données du sujet
├── extrait_stations.csv                           extrait de 6 stations, utilisé par le cours
├── CARB_00_Cours_a_lire_avant.ipynb               lire un CSV, filtrer, trier, moyenne (programme de Première)
└── CARB_Activite_Prix_du_carburant.ipynb          SP95 le moins cher, gazole moyen par département
06_Reseaux/
├── RES_00_Cours_a_lire_avant.pdf                    cours à télécharger : binaire, IPv4, masque, routage, RIP, OSPF, couches
├── RES_00_Cours_a_lire_avant.md                     le même cours, lisible directement sur GitHub
├── images/                                          figures du cours
├── webserver.py                                     mini serveur web distribué avec le cours (client/serveur, HTTP)
├── Architecture_des_reseaux_Cours_et_Exercices.pdf   sujet
├── RES_Correction_Architecture_des_reseaux.ipynb     adresses MAC et IPv4, masque, tables de routage, NAT
├── Protocoles_de_routage_Cours_et_Exercices.pdf     sujet
└── RES_Correction_Protocoles_de_routage.ipynb       RIP (sauts, comptage à l'infini), OSPF (coûts, Dijkstra)
07_TD2_Chaines_listes_dictionnaires/
├── TD2_Enonce.pdf                                   sujet
└── TD2_Correction.ipynb                             chaînes, compression, paires, anagrammes, dictionnaires
```

## Utilisation

- **Sur son ordinateur :** lancer `jupyter notebook` dans le dossier, ouvrir un notebook, puis *Cell → Run All*.
- Les notebooks n'utilisent **que Python standard** (aucune bibliothèque à installer).
- Les fichiers distribués avec le cours sont placés à côté des notebooks : `heros.py`, `angle.py` et `instant.py` pour la POO (les corrections des exercices 2 et 3 passent les tests contenus dans `angle.py` et `instant.py`), `dico.txt` et `mots.txt` pour l'exercice 1 de « diviser pour régner », `turnbuffon.png` pour l'exercice 7.
- Exercice 7 : le module `turnbuffon.py` (pygame) est simulé dans le notebook. La fin du notebook explique comment utiliser le vrai module. Les deux méthodes de rotation ont été vérifiées sur la vraie image `turnbuffon.png`.
- Files : garder `file.py` dans le même dossier que les notebooks (ils font `from file import File`). Les solutions n'utilisent ni liste python ni boucle `for` : on parcourt une file avec `while not f.est_vide()` et une file auxiliaire.
- Bases de données : comme en classe, les requêtes SQL sont à taper dans la **console H2**. Chaque requête des notebooks a été exécutée dans H2 et le résultat de H2 est recopié sous la requête : les notebooks ne contiennent pas de code à exécuter, sauf le script Python de l'exercice 1 (b). Les libertés prises par rapport au sujet sont signalées par « ⚠️ Liberté prise ». Pour l'exercice 2, créer dans H2 les index indiqués à la question 1, sinon les jointures sont très lentes.
- Bases de données : `countries.csv` (exercice 1) a été reconstitué à partir des données de l'exercice 2, et `velib.sql` (exercice 3) à partir des données ouvertes Vélib' Métropole (instantané du 14 novembre 2026), car ces fichiers ne sont pas disponibles en ligne. La question 5 de l'exercice 2 et l'exercice 8 (IMDb) attendent la publication de leurs données.
- Prix du carburant : garder les deux fichiers CSV dans le même dossier que les notebooks. Les résultats correspondent au fichier téléchargé le 2 décembre 2026 (flux instantané : une autre version du fichier donnera d'autres nombres). Le fichier contient des valeurs avec un `;` entre guillemets : un simple `split(";")` décale les colonnes, la correction utilise un découpage qui respecte les guillemets.
- Réseaux : les exercices se font surtout à la main (binaire, masques, tables de routage). Les quelques cellules Python servent seulement à vérifier les calculs. Routage : la convention de métrique RIP (0 pour un réseau directement relié) est signalée comme « ⚠️ Liberté prise ».

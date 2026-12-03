# Données géographiques

## Quelles données ?

Le modèle `Canteen` stock un certain nombre de données géographiques.

|Nom|Type|Description|Exemple|
|-|-|-|-|
|city_insee_code|chaîne de caractères|Code Insee de la ville dans laquelle se trouve la cantine|38185|
|city|chaîne de caractères|Ville dans laquelle se trouve la cantine|Grenoble|
|postal_code|chaîne de caractères|Code postal de la ville dans laquelle se trouve la cantine|38000|
|epci|chaîne de caractères|Code EPCI dans lequel se trouve la cantine|200040715|
|epci_lib|chaîne de caractères|Libellé de l'EPCI dans lequel se trouve la cantine|Grenoble-Alpes-Métropole|
|pat_list|liste de chaînes de caractères|Identifiants des PAT (Projets Alimentaires Territoriaux) de la commune de la cantine (une commune peut appartenir à plusieurs PAT)|["1294", "1295"]|
|pat_lib_list|liste de chaînes de caractères|Libellés des PAT de la commune de la cantine|["PAT du Département de l'Isère", "Projet Alimentaire inter Territorial de la Grande région grenobloise"]|
|department|chaîne de caractères|Code Insee du département dans lequel se trouve la cantine|38|
|department_lib|chaîne de caractères|Libellé du département dans lequel se trouve la cantine|Isère|
|region|chaîne de caractères|Code Insee de la région dans lequel se trouve la cantine|84|
|region_lib|chaîne de caractères|Libellé de la région dans lequel se trouve la cantine|Auvergne-Rhône-Alpes|

Le "pivot" est le champ `city_insee_code`. De là en découle, grâce aux APIs, tous les autres champs.

## Quelles API ?

### Recherche Entreprises

* Cantines avec SIRET : elle nous permet de récupérer le code Insee de l'établissement (pré-rempli par le frontend à la création, ou récupéré par le signal `post_save` s'il manque), ainsi que son état administratif (`siret_etat_administratif`, `siret_inconnu`)
* Cantines avec SIREN (sans SIRET) : elle ne fournit que le nom de l'unité légale. Ses données géographiques sont celles du siège, pas de la cantine : elles ne sont pas utilisées. La commune est choisie par l'utilisateur (via le code postal, API Découpage Administratif)

Une partie de ces informations administratives est stockée dans le champ `recherche_entreprises_data` (voir la FAQ ci-dessous).

Plus d'infos dans [common/api/recherche_entreprises.py](../common/api/recherche_entreprises.py).

### Découpage Administratif

Le jeu de données [Découpage administratif](https://www.data.gouv.fr/datasets/decoupage-administratif-1) de data.gouv.fr nous permet de récupérer l'ensemble des communes (dont les arrondissements), EPCI, départements & régions. Ce sont les fichiers JSON du package `@etalab/decoupage-administratif`, également utilisés par l'API [geo.api.gouv.fr](https://geo.api.gouv.fr/decoupage-administratif).

Le millésime est figé (comme pour les PAT) : `DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR` & `DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS` (1 ressource par niveau).

À noter : le frontend utilise encore l'API geo.api.gouv.fr en direct pour la recherche de communes (par code postal ou par nom).

Plus d'infos dans [common/api/datagouv/decoupage_administratif.py](../common/api/datagouv/decoupage_administratif.py).

### Data Gouv

Elle nous permet de récupérer l'ensemble des PAT (Projets Alimentaires Territoriaux).

Plus d'infos dans [common/api/datagouv/pat.py](../common/api/datagouv/pat.py).

### Autres

On stocke actuellement en dur la liste des départements et des régions ([data/models/geo.py](../data/models/geo.py)).

## Comment ça marche ?

* Un signal `post_save` est envoyé à la création d'une cantine, quand son `siret` ou son `city_insee_code` change, ou après `reset_geo_fields()` (voir `set_should_fill_geo_fields()`)
* Si la cantine a un `siret` mais pas de `city_insee_code`, on appelle `update_canteen_geo_fields_from_siret`
* Si la cantine a un `city_insee_code` (`siret` ou `siren_unite_legale`), on appelle `update_canteen_geo_data_from_insee_code`, qui remplit les données géographiques manquantes (sans écraser les existantes)

## FAQ

### Pourquoi stocker les libellés ?

* Pour éviter de devoir stocker l'ensemble des données et faire des mapping à la volée
* Pour avoir les même données disponibles partout (App, Admin, Metabase, Open Data)

### Pourquoi stocker la liste des départements et des régions, mais pas celle des communes, des EPCI et des PAT ?

Côté backend, les départements & régions sont stockés en dur ([data/models/geo.py](../data/models/geo.py)), alors que les communes & EPCI viennent du jeu de données Découpage Administratif, et les PAT du jeu de données PAT (data.gouv.fr, avec du cache).

* Taille : une centaine de départements & une vingtaine de régions, contre ~35 000 communes, ~1 250 EPCI & ~450 PAT
* Fréquence de MAJ : les départements & régions ne changent (quasiment) jamais, contre une MAJ annuelle des communes & EPCI (fusions de communes, périmètres des EPCI) et semestrielle des PAT
* Logique métier : les départements & régions servent de `choices` aux champs du modèle (validation), et le code s'appuie sur certaines valeurs (groupes EGalim des régions d'outre-mer, filtres des statistiques, mapping entre départements et régions). Aucune logique ne dépend d'une commune, d'un EPCI ou d'un PAT en particulier
* Pas besoin d'appel API pour récupérer les libellés des départements & régions

À noter : les cantines stockent leurs propres valeurs (`city`, `epci`, `pat_list`, avec leurs libellés), et le frontend stocke toutes les listes en JSON (`2024-frontend/src/data/`, voir les MAJ ci-dessous).

### Pourquoi on utilise du cache ?

* Pour éviter de faire des appels API à chaque fois qu'on a besoin de récupérer les données géographiques
* Vu que les données géo "Découpage Administratif" et "PAT" changent peu (MAJ annuelle des communes & EPCI, semestrielle des PAT)

### Comment compléter les données géographiques manquantes ?

Lancer la commande `python manage.py canteen_update_geo_data_using_city_insee_code` ("apply") : elle remplit les champs vides des cantines ayant un `city_insee_code`, sans écraser les valeurs existantes.

### Comment remplir le champ `recherche_entreprises_data` ?

Lancer la commande `python manage.py canteen_update_recherche_entreprises_data_using_siret_or_siren` ("apply") : 1 appel API par Siret (ou Siren pour les cantines sans Siret) distinct.

* Siret : données de l'unité légale & de l'établissement (`etat_administratif`, `date_fermeture`, `activite_principale`, + `nature_juridique` pour l'unité légale, + `adresse`, `latitude` & `longitude` pour l'établissement)
* Siren : données de l'unité légale uniquement (son siège n'est pas la cantine)
* `status` : `ok` ou `not_found` (Siret / Siren inconnu). En cas d'erreur API, la cantine n'est pas modifiée : relancer avec `--only-missing` (ne traite que les cantines jamais récupérées, ou dont le Siret / Siren a changé)

Les champs stockés sont listés dans [common/api/recherche_entreprises.py](../common/api/recherche_entreprises.py) (`RECHERCHE_ENTREPRISES_DATA_*_FIELDS`), à compléter selon les besoins.

### Comment gérer la MAJ annuelle des communes, EPCI, départements & régions ?

voir [common/api/datagouv/decoupage_administratif.py](../common/api/datagouv/decoupage_administratif.py)

Le nouveau millésime est publié quelques semaines après le 1er janvier (package `@etalab/decoupage-administratif`), puis ajouté sur data.gouv.fr (ressources « Données … <année> »).

* Backend : mettre à jour `DECOUPAGE_ADMINISTRATIF_DATAGOUV_YEAR` & `DECOUPAGE_ADMINISTRATIF_DATAGOUV_RESOURCE_IDS` (le cache est indexé par ressource : pas besoin de le vider)
* Frontend : regénérer les fichiers JSON avec `python manage.py generate_geo_data_to_json --scope <scope>`, puis les copier dans `2024-frontend/src/data/` :
  * `--scope city` : `city.json` → `communes.json`
  * `--scope epci` : `epci.json` → `epcis.json`
  * `--scope department` : `department.json` → `departements.json`
  * `--scope region` : `region.json` → `regions.json`
* Frontend (legacy) : `frontend/src/departments.json` est maintenu à la main (format différent)
* Cantines existantes : `canteen_update_geo_data_using_city_insee_code` ne remplit que les champs vides, sauf avec `--overwrite` (uniquement pour les PAT & EPCI pour l'instant) : `python manage.py canteen_update_geo_data_using_city_insee_code --fields epci epci_lib --overwrite` ("apply")

Limites connues (pas d'outil pour l'instant) :

* les départements & régions des cantines existantes ne sont pas mis à jour (`--overwrite` non disponible)
* les fusions de communes (communes nouvelles, au 1er janvier) : l'ancien `city_insee_code` disparaît du jeu de données, les données géo de la cantine ne sont plus complétées (le fichier des communes contient pourtant les `anciensCodes`, non utilisés pour l'instant)

### Comment gérer la MAJ des PAT ?

Le jeu de données est mis à jour 2 fois par an. Voir [common/api/datagouv/pat.py](../common/api/datagouv/pat.py)

* mettre à jour le fichier source : `PAT_DATAGOUV_DATE`, `PAT_DATAGOUV_RESOURCE_ID` & `PAT_DATAGOUV_CSV_URL` (prendre le CSV ISO-8859-1)
* frontend : regénérer `2024-frontend/src/data/pats.json` avec `python manage.py generate_geo_data_to_json --scope pat` (`pat.json` → `pats.json`)
* pas besoin de vider le cache : il est indexé par ressource (`PAT_DATAGOUV_RESOURCE_ID`)
* lancer la commande de mise à jour des cantines : `python manage.py canteen_update_geo_data_using_city_insee_code --fields pat_list pat_lib_list --overwrite` ("apply")

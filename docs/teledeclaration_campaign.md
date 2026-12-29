# Campagne de télédéclaration

## Avant la campagne

* créer le dossier et les fichiers pour l'année dans `teledeclaration/<année>` : `champs.json` et `campagne.json` (dates de la campagne, lien Légifrance, version du justificatif PDF, `with_1td1site`)
* `with_1td1site` dans `campagne.json` : `true` si les stats de l'Observatoire de l'année utilisent les TD générées pour les satellites des groupes (voir 1TD1Site ci-dessous)
* modifier l'année du fichier de configuration importé dans [services/tunnelTeledeclaration.js](../2024-frontend/src/services/tunnelTeledeclaration.js)
* ajouter l'année dans `TELEDECLARATION_YEARS` dans [models/diagnostic_teledeclaration_fields.py](../data/models/diagnostic_teledeclaration_fields.py)
* ajouter les groupes de champs dans [models/diagnostic_teledeclaration_field_groups.py](../data/models/diagnostic_teledeclaration_field_groups.py)
* ajouter le nouveau champ `Canteen.declaration_donnees_YEAR`
* modifier les endroits avec `# TODO teledeclaration_campaign`
* open data, registre des cantines : ajouter la colonne `declaration_donnees_<année>` dans [schema_cantines.json](../data/schemas/export_opendata/schema_cantines.json) et dans `CanteenOpenDataSerializer`, avec une entrée dans [CHANGELOG_CANTINES.MD](../data/schemas/CHANGELOG_CANTINES.MD). La colonne reste vide tant que le rapport n'est pas publié (voir « Publication des données »), elle peut donc être ajoutée avant la campagne
* dbt, cantines : ajouter la colonne `declaration_donnees_<année>` dans `stg_canteens_all`, `mart_cantines`, `mart_petites_structures` et [marts/schema.yml](../dbt/models/marts/schema.yml). Nécessaire pour les tableaux de bord pendant la campagne
* dbt, `mart_teledeclarations` : ajouter les colonnes de l'année (`declaration_donnees_<année>`, `cantine_declaration_donnees_<année>` et les colonnes multi-années `iso_…`)
* Metabase : vérifier que la DGAL a téléversé la ligne de la nouvelle campagne dans le calendrier des campagnes (`spe_campagnes`, lu par `stg_spe_campagnes`)
* dans [clevercloud/cron.json](../clevercloud/cron.json) : mettre à jour l'année de `canteen_fill_declaration_donnees_year_field --year YEAR` (pas de commentaire possible dans un fichier JSON)
    * ⚠️ TODO : ne pas passer ce cron sur la nouvelle année tant que les TD des satellites (1TD1Site) ne sont pas générées en temps réel. La commande se base sur ces TD générées (même queryset que l'Observatoire) : pendant la campagne, elle repasserait les satellites des groupes à `False`. En attendant, le champ est mis à jour en direct lors de la télédéclaration / annulation

## Pendant la campagne

### Exports

Modifier la fréquence des exports Metabase & Open Data, voir [clevercloud/cron.json](../clevercloud/cron.json) et [docs/cron.md](./cron.md)

### 1TD1Site

1. remplir les champs `invalid_warning_reason_list` &  `warning_reason_list`
    ```
    python manage.py diagnostic_fill_invalid_warning_reason_list --year YYYY --apply
    ```
2. créer les TD "fantômes" pour les cantines RSAT
    ```
    python manage.py teledeclaration_generate_1td1site --year YYYY --apply
    ```

TODO: temps réel au moment du save/cancel des TD

## Après la campagne

### Publication des données

Les données d'une année ne sont publiques qu'une fois le rapport (bilan statistique annuel) publié.

L'interrupteur : `rapport_parlement_url` dans `teledeclaration/<année>/campagne.json` (voir `is_report_published` dans [models/diagnostic_teledeclaration_dates.py](../data/models/diagnostic_teledeclaration_dates.py)). Tant qu'il est vide :

* Observatoire : le détail des stats de l'année est masqué
* Open data, registre des cantines : la colonne `declaration_donnees_<année>` est vide
* Open data, télédéclarations : le fichier 1TD1Site de l'année n'est pas exporté

Une fois le rapport publié :

1. renseigner `rapport_parlement_url` et mettre en production
2. lancer l'export : `python manage.py export_dataset --model Teledeclaration --destination opendata --year <année> --mode 1td1site` (un seul fichier par lancement : `--year` et `--mode` sont obligatoires)
3. créer à la main, sur data.gouv.fr, les ressources (CSV et XLSX) qui pointent vers les nouveaux fichiers

TODO (dbt)

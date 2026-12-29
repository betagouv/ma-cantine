# Tâches régulières (crons)

Les tâches régulières (export des données, mise à jour des contacts Brevo, dbt...) sont lancées par les [crons de Clever Cloud](https://www.clever.cloud/developers/doc/manage/cron/).

- les tâches sont des commandes de management (`MaCantineBaseCommand`, dans [macantine/management/commands](../macantine/management/commands))
- leur fréquence est définie dans [clevercloud/cron.json](../clevercloud/cron.json)
- chaque cron appelle [clevercloud/cron.sh](../clevercloud/cron.sh), qui lance `python manage.py <commande> [<options>] --trigger cron`
  - chaque exécution est enregistrée dans le journal d'événements (EventLog, catégorie `COMMAND`, `data.trigger` = `cron`), visible dans l'admin Django : début, fin, logs, succès ou échec
  - en cas d'erreur, l'exception est envoyée à Sentry (avec le tag `command`)
  - avec l'option `--prod-only` (avant le nom de la commande), la commande n'est pas lancée si `ENVIRONMENT` n'est pas `prod`

## Planning

⚠️ Les serveurs Clever Cloud sont en UTC : les horaires de `cron.json` sont en UTC. Ils ont été choisis pour correspondre à l'heure de Paris en été (UTC+2) : en hiver (UTC+1), les tâches tournent donc 1h plus tôt (l'ordre des tâches est conservé).

| Commande | UTC (`cron.json`) | Paris (été) | Paris (hiver) | Prod uniquement | Remarque |
|---|---|---|---|---|---|
| `canteen_fill_declaration_donnees_year_field --year YEAR` | toutes les 6h à :10 (4h, 10h, 16h, 22h) | 0h10, 6h10, 12h10, 18h10 | 23h10, 5h10, 11h10, 17h10 | | Liée à la campagne (année à mettre à jour, voir le TODO 1TD1Site dans [teledeclaration_campaign.md](./teledeclaration_campaign.md)). Nécessaire pour `user_update_data` |
| `user_update_data` | 22h20 | 0h20 | 23h20 | | Nécessaire pour `user_update_brevo_contacts` |
| `user_update_brevo_contacts` | 22h30 | 0h30 | 23h30 | ✅ | |
| `export_dataset --model Raw --destination analysis` | 23h00 | 1h00 | 0h00 | ✅ | Nécessaire pour `dbt_run` |
| `dbt_run` | 23h30 | 1h30 | 0h30 | ✅ | |
| `export_dataset --model Canteen --destination opendata` | 0h00 | 2h00 | 1h00 | ✅ | Toutes les 6h pendant la campagne |
| `history_delete_old_records` | 1h00 | 3h00 | 2h00 | | |
| `invitation_cleanup --apply` | 1h15 | 3h15 | 2h15 | | Annule les invitations en attente qui ne peuvent plus être acceptées |

## En local

Les crons ne tournent pas en local (ni dans Docker). Pour lancer une tâche : `python manage.py <commande> [<options>]`

## En production

Le fichier `cron.json` est déployé sur toutes les applications Clever Cloud qui utilisent ce dépôt (staging, demo, prod). Les crons ne tournent que sur les applications où `CRON_ENABLED=True` : les applications web de staging et de prod (pas de demo).

Il n'y a pas d'application dédiée aux tâches (l'ancienne application "celery") : les crons tournent sur l'application web, principalement la nuit (environ 1h de tâches par nuit en prod). Si une tâche consomme trop de mémoire, elle peut ralentir l'application web : surveiller les métriques de l'application Clever Cloud.

### Variables d'environnement

À renseigner sur l'application web (en plus des variables habituelles) :

1. Fonctionnement des crons :
    1. `CRON_ENABLED=True`
1. Export des données vers le data warehouse (cf `macantine/etl/README.md`):
    1. `DATA_WARE_HOUSE_USER= Optionnel - l'utilisateur de la base postgres utilisée pour les analsyes stats`
    1. `DATA_WARE_HOUSE_PASSWORD= Optionnel - le mot de passe de la base de postgres utilisée pour les analsyes stats`
    1. `DATA_WARE_HOUSE_HOST=Optionnel - le host de la base postgres utilisée pour les analsyes stats`
    1. `DATA_WARE_HOUSE_PORT= Optionnel - le port de la base postgres utilisée pour les analsyes stats`
    1. `DATA_WARE_HOUSE_DB= Optionnel - le nom de la db de la base postgres utilisée pour les analsyes stats`
1. Mise à jour des contacts Brevo
    1. `SENDINBLUE_API_KEY= La clé API de SendInBlue`

### Points d'attention

- les crons sont installés sur chaque instance de l'application : `cron.sh` ne les lance que sur la première (`INSTANCE_NUMBER=0`)
- si le "zero downtime deployment" est activé, les crons de l'ancienne et de la nouvelle instance peuvent se chevaucher pendant quelques minutes
- une tâche en cours lors d'un redéploiement est interrompue : elle n'est pas relancée (et n'apparaît pas dans le journal d'événements), il faut la relancer à la main
- rien n'empêche 2 exécutions de la même tâche de se chevaucher (si une tâche dure plus longtemps que l'intervalle entre 2 exécutions)
- les logs des crons sont visibles dans les logs de l'application Clever Cloud
- les crons partagent la mémoire et le CPU de l'application web : la taille de l'application doit suffire pour la tâche la plus lourde (en plus du trafic web)
- une tâche tuée par manque de mémoire (`Killed` dans les logs) ne laisse pas de trace : rien dans le journal d'événements, ni dans Sentry. Seuls les logs Clever Cloud le montrent
- si une ligne de `cron.json` est invalide, aucun cron ne tourne, mais le déploiement réussit quand même : vérifier `Invalid crontab file, can't install` dans les logs après chaque modification

## Lancer une tâche manuellement

1. Se connecter au serveur via ssh `ssh ssh@sshgateway-clevercloud-customers.services.clever-cloud.com`
2. Se déplacer dans le dossier de l'app `cd app_XXXX`
3. Lancer la commande : `python manage.py <commande> [<options>]` (`--trigger` vaut `manual` par défaut)

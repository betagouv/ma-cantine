# Journal des modifications

Ressources :
- [CHANGELOG recommendations](https://keepachangelog.com/)
- [Conventional commits](https://www.conventionalcommits.org/en/v1.0.0/)
- [release-please](https://github.com/google-github-actions/release-please-action) (automated releases)
- [Semantic Versioning](https://semver.org/) & [Calendar Versioning](https://calver.org/)

## [2026.71.0](https://github.com/betagouv/ma-cantine/compare/v2026.70.1...v2026.71.0) (2027-01-01)


### Nouveautés

* **Connexion:** l'email doit être confirmé pour se connecter ([#7052](https://github.com/betagouv/ma-cantine/issues/7052)) ([38d230c](https://github.com/betagouv/ma-cantine/commit/38d230c0b288bc21b14201c5f9ac0a8bc5a911b7))
* **Inscription:** l'utilisateur n'est plus connecté après son inscription, il doit d'abord confirmer son email ([#8087](https://github.com/betagouv/ma-cantine/issues/8087)) ([9de8434](https://github.com/betagouv/ma-cantine/commit/9de84344daef2c24a6fa702235e713a666a1f333))


### Améliorations

* **Connexion:** le lien magique confirme l'adresse email de l'utilisateur ([#8074](https://github.com/betagouv/ma-cantine/issues/8074)) ([8627415](https://github.com/betagouv/ma-cantine/commit/8627415dd0af80a7af0bd2ae4b72b9f9da5041b9))
* **dbt:** mart_spe_pilotage, direction, dates de modification, seuils EGalim par année et volet gaspillage ([#8071](https://github.com/betagouv/ma-cantine/issues/8071)) ([0fbea41](https://github.com/betagouv/ma-cantine/commit/0fbea412e05346ea6f7f60ae33c59c0e0f0cbbf1))
* **Inscription:** affiche un message de succès après la confirmation de l'email ([#8089](https://github.com/betagouv/ma-cantine/issues/8089)) ([e4d9851](https://github.com/betagouv/ma-cantine/commit/e4d9851c8eda7ef99c631630975a20ea4ab9e02a))
* **Inscription:** supprime la redirection automatique des comptes développeur ([#8077](https://github.com/betagouv/ma-cantine/issues/8077)) ([6fd7c1d](https://github.com/betagouv/ma-cantine/commit/6fd7c1dd8f84166ba03023aa201667a3dc7e0ca0))
* **Inscription:** supprime la redirection vers la page d'origine après l'inscription ([#8083](https://github.com/betagouv/ma-cantine/issues/8083)) ([2e12677](https://github.com/betagouv/ma-cantine/commit/2e126775f309c2baab0fdcee0a2cd5dfd02bb5f7))
* **Réinitialisation mot de passe:** l'email de réinitialisation utilise le modèle des autres emails ma cantine ([#8079](https://github.com/betagouv/ma-cantine/issues/8079)) ([c57474e](https://github.com/betagouv/ma-cantine/commit/c57474ea3736fb88febf21a0c1fc22fe482aa787))
* **Réinitialisation mot de passe:** la réinitialisation du mot de passe confirme l'adresse email de l'utilisateur ([#8080](https://github.com/betagouv/ma-cantine/issues/8080)) ([e80b8aa](https://github.com/betagouv/ma-cantine/commit/e80b8aa0f4cd8826a013da1a007cfad838bd1ad6))


### Corrections (bugs, typos...)

* **Diagnostics:** reprise de valeur_viandes_volailles_france : la valeur télédéclarée remplace une valeur différente, et CSV de sauvegarde ([#8066](https://github.com/betagouv/ma-cantine/issues/8066)) ([8ae9f41](https://github.com/betagouv/ma-cantine/commit/8ae9f410aff06c19db5c02d6072d7c0c1617aaca))
* **Diagnostics:** reprise de valeur_viandes_volailles_france : reporter la valeur sur les bilans générés 1TD1Site (sans relancer la génération) ([#8068](https://github.com/betagouv/ma-cantine/issues/8068)) ([016e152](https://github.com/betagouv/ma-cantine/commit/016e152fb02199da66de7a4e86f31f8a454fbe8c))
* **Inscription:** l'email de confirmation est envoyé même si l'adresse est saisie avec des majuscules ([#8084](https://github.com/betagouv/ma-cantine/issues/8084)) ([d2726b9](https://github.com/betagouv/ma-cantine/commit/d2726b912550aa1eaccf1c3c7e35e3ed5c8d0cec))
* **Inscription:** une adresse email contenant un « / » ne provoque plus d'erreur 500 ([#8085](https://github.com/betagouv/ma-cantine/issues/8085)) ([7257189](https://github.com/betagouv/ma-cantine/commit/72571891b31014730850fb696de3dfd1edf5a22e))
* **Réinitialisation mot de passe:** Sécurité : le lien de réinitialisation expire au bout d'une heure ([#8078](https://github.com/betagouv/ma-cantine/issues/8078)) ([3792fd2](https://github.com/betagouv/ma-cantine/commit/3792fd259d580f6bd673f5b9fa43b31041928807))
* **Sécurité:** Admin: retire la création de magic tokens (connexion à la place d'un utilisateur) ([#8073](https://github.com/betagouv/ma-cantine/issues/8073)) ([3ad3a8e](https://github.com/betagouv/ma-cantine/commit/3ad3a8e4e466e96f57bc95341a0fd2db325f92c2))
* **Sécurité:** le changement d'email invalide les liens magiques déjà envoyés ([#8076](https://github.com/betagouv/ma-cantine/issues/8076)) ([a803b53](https://github.com/betagouv/ma-cantine/commit/a803b53b1fe10735158a9235a8938e6c5ea4647c))


### Technique

* **Connexion:** rend explicite la durée de validité des liens magiques (5 minutes) ([#8081](https://github.com/betagouv/ma-cantine/issues/8081)) ([eaf9bf9](https://github.com/betagouv/ma-cantine/commit/eaf9bf94f1939d9a25390f378fec118405bdaf4d))


### Documentation

* **AGENTS.md:** ajoute les conventions Git & PR, corrige les liens vers la documentation ([#8069](https://github.com/betagouv/ma-cantine/issues/8069)) ([603c32a](https://github.com/betagouv/ma-cantine/commit/603c32a2307cd00381689148222db556a1087047))
* **dbt:** décrire toutes les colonnes des marts et les afficher dans Metabase ([#8072](https://github.com/betagouv/ma-cantine/issues/8072)) ([a92b17b](https://github.com/betagouv/ma-cantine/commit/a92b17bcc6e8418d40a2cc9883336816b3d4a299))

## [2026.70.1](https://github.com/betagouv/ma-cantine/compare/v2026.70.0...v2026.70.1) (2026-12-29)


### Améliorations

* **Bilans:** nouvel endpoint récapitulatif pour une année (/diagnostics/recap/&lt;year&gt;), même sans bilan ([#8017](https://github.com/betagouv/ma-cantine/issues/8017)) ([e7bda67](https://github.com/betagouv/ma-cantine/commit/e7bda67c7c9849bc4d0b43d4248af27678370f23))
* **Bilans:** publicly_visible : se baser sur le ministère du snapshot à partir de 2023 (comme dbt/Metabase) ([#8058](https://github.com/betagouv/ma-cantine/issues/8058)) ([3b706a9](https://github.com/betagouv/ma-cantine/commit/3b706a996ace8c59ae804f38f79fc1fdc76844dc))
* **Bilans:** récapitulatif : bilan télédéclaré du groupe pour une cantine rattachée (pourcentages appro et couverts, avant 1TD1Site) ([#8018](https://github.com/betagouv/ma-cantine/issues/8018)) ([58c00b0](https://github.com/betagouv/ma-cantine/commit/58c00b0cf6284b847f3b5ce69559eb661df3effe))
* **Bilans:** récapitulatif : objectifs des volets thématiques du bilan généré par 1TD1Site et du bilan du groupe ([#8019](https://github.com/betagouv/ma-cantine/issues/8019)) ([6ceb2f8](https://github.com/betagouv/ma-cantine/commit/6ceb2f8dc456497e4c23c0b17da6272d3d2964e9))
* **Cantines:** declaration_donnees_YEAR : même queryset que l'Observatoire pour les années 1TD1Site (valid_td_site_by_year) ([#8049](https://github.com/betagouv/ma-cantine/issues/8049)) ([9ff3883](https://github.com/betagouv/ma-cantine/commit/9ff388377b74584788e531de59823533faf86b1d))
* **dbt:** Cantines : ajout de la colonne declaration_donnees_2026 ([#8053](https://github.com/betagouv/ma-cantine/issues/8053)) ([486188d](https://github.com/betagouv/ma-cantine/commit/486188db7101124f9ddf71c114456d3ab75548a9))
* **Observatoire:** viandes et poissons EGalim : même échantillon que le rapport et l'open data (2 familles et montants EGalim renseignés) ([#8059](https://github.com/betagouv/ma-cantine/issues/8059)) ([df13dda](https://github.com/betagouv/ma-cantine/commit/df13dda9ce096a6e835ffc1862991ba8512b5154))
* **Open Data:** Cantines : colonne declaration_donnees_2026, vide tant que le rapport de la campagne n'est pas publié ([#8051](https://github.com/betagouv/ma-cantine/issues/8051)) ([078f1ad](https://github.com/betagouv/ma-cantine/commit/078f1ad03c2a862f863b77044b734e9eeaf1ca3a))
* **Open Data:** export_dataset : --year et --mode obligatoires pour les télédéclarations (un fichier par lancement) ([#8055](https://github.com/betagouv/ma-cantine/issues/8055)) ([1aed172](https://github.com/betagouv/ma-cantine/commit/1aed172ac1b4927a7235bad069a65c6bb7ce426e))
* **Open Data:** TD 1TD1Site : colonne teledeclaration_ratio_viandes_poissons_egalim (même échantillon que le rapport) ([#8057](https://github.com/betagouv/ma-cantine/issues/8057)) ([507eb9b](https://github.com/betagouv/ma-cantine/commit/507eb9b1d207664734a347d0f04cfd8884866b9a))
* **Open Data:** TD 1TD1Site : exporter les années dont le rapport est publié (plus de liste à la main) ([#8052](https://github.com/betagouv/ma-cantine/issues/8052)) ([35101b3](https://github.com/betagouv/ma-cantine/commit/35101b3d3cdd51c018e94ed24b4e954185ca2619))
* **Open Data:** Télédéclarations : données géo issues du snapshot de la cantine (plus de recalcul via le code INSEE) ([#8044](https://github.com/betagouv/ma-cantine/issues/8044)) ([61bdc72](https://github.com/betagouv/ma-cantine/commit/61bdc72d28bd83171922e5f12de8e4ba647926e3))
* **Open Data:** Télédéclarations : nouvel export 1TD1Site (1 ligne par site, même queryset que l'Observatoire) ([#8046](https://github.com/betagouv/ma-cantine/issues/8046)) ([c54b6b3](https://github.com/betagouv/ma-cantine/commit/c54b6b32a4e9d7b907e164dee997e660249c9012))
* **Open Data:** Télédéclarations 1TD1Site : schéma dédié, nouvelles colonnes teledeclaration_id & canteen_city ([#8047](https://github.com/betagouv/ma-cantine/issues/8047)) ([5ebaf22](https://github.com/betagouv/ma-cantine/commit/5ebaf22aa91cede32a5a4b51cd577665166919cb))
* **Sessions:** Sécurité: durée de session réduite de 1 an à 2 semaines (défaut Django) ([#8031](https://github.com/betagouv/ma-cantine/issues/8031)) ([ebb8dc4](https://github.com/betagouv/ma-cantine/commit/ebb8dc4ba70feb949f9603cbc7e8889745fa6386))
* **Sessions:** session renouvelée au plus une fois par jour par LastSeenMiddleware (expiration glissante) ([#8032](https://github.com/betagouv/ma-cantine/issues/8032)) ([59600b0](https://github.com/betagouv/ma-cantine/commit/59600b0c43f24ad90b1ddda246b661c5409bfffc))
* **Utilisateurs:** nouveau champ last_seen (dernière activité, mis à jour au plus une fois par jour) ([#8028](https://github.com/betagouv/ma-cantine/issues/8028)) ([b4a48b2](https://github.com/betagouv/ma-cantine/commit/b4a48b29078d8224bae142b55565040448f6168d))
* **Utilisateurs:** synchro Brevo : n'envoyer que les contacts dont les données ont changé (User.brevo_snapshot) ([#8034](https://github.com/betagouv/ma-cantine/issues/8034)) ([276ac10](https://github.com/betagouv/ma-cantine/commit/276ac1004bd393ff5a54ba4e46942657cf48c614))
* **Utilisateurs:** user_update_data : ne mettre à jour User.data que si les stats ont changé ([#8016](https://github.com/betagouv/ma-cantine/issues/8016)) ([855eab2](https://github.com/betagouv/ma-cantine/commit/855eab27e8d2cef49bd441a9e806983a4df96267))


### Corrections (bugs, typos...)

* **Diagnostics:** commande pour reprendre valeur_viandes_volailles_france depuis les anciennes télédéclarations (valeurs supprimées en 12/2025) ([#8061](https://github.com/betagouv/ma-cantine/issues/8061)) ([a869e76](https://github.com/betagouv/ma-cantine/commit/a869e76fcf6a42b21685eb4e70e8ac813c627d15))
* **Diagnostics:** publicly_visible : ne plus masquer les bilans dont le snapshot n'a pas de ministère (Observatoire 2021 vide) ([#8065](https://github.com/betagouv/ma-cantine/issues/8065)) ([2906017](https://github.com/betagouv/ma-cantine/commit/29060171dba48453a4a683dbd1fa9ef847ba720d))
* **Observatoire:** calculer le taux de viandes origine France sur l'échantillon du rapport (viandes &gt; 0 et valeur France renseignée) ([#8062](https://github.com/betagouv/ma-cantine/issues/8062)) ([300a19a](https://github.com/betagouv/ma-cantine/commit/300a19a021c92738c8d963650f8a9bc1628e15cb))
* **Tests:** SKIP_TESTS_THAT_REQUIRE_INTERNET ne vaut vrai que pour "True" (comme les autres réglages booléens) ([#8042](https://github.com/betagouv/ma-cantine/issues/8042)) ([bff3219](https://github.com/betagouv/ma-cantine/commit/bff32199dd6b1aae2894aacbf16f7a59accf433c))
* **Utilisateurs:** valeur par défaut False (booléen) au lieu de la chaîne "False" ([#8040](https://github.com/betagouv/ma-cantine/issues/8040)) ([388398e](https://github.com/betagouv/ma-cantine/commit/388398e2829f79bcc4d6491740862f01d7ad4ec2))


### Technique

* **PAT:** nouveau mapping id → nom (map_pats_id_name) ([#8043](https://github.com/betagouv/ma-cantine/issues/8043)) ([cc7da11](https://github.com/betagouv/ma-cantine/commit/cc7da11d7b8e51aed072c251e89af99c291a16ee))
* **Télédéclaration:** helper is_report_published (rapport_parlement_url de campagne.json) ([#8050](https://github.com/betagouv/ma-cantine/issues/8050)) ([07b8ed9](https://github.com/betagouv/ma-cantine/commit/07b8ed9c5d4a685f1aaf9d9a723929f8c39b886f))


### Documentation

* **Télédéclaration:** avant la campagne : étapes open data, dbt et Metabase ([#8056](https://github.com/betagouv/ma-cantine/issues/8056)) ([1940c39](https://github.com/betagouv/ma-cantine/commit/1940c393722269368c94664ba9d5aa6da300e25b))

## [2026.70.0](https://github.com/betagouv/ma-cantine/compare/v2026.69.0...v2026.70.0) (2026-12-22)


### Nouveautés

* **Achats:** bloquer temporairement les achats en 2027 ([#7994](https://github.com/betagouv/ma-cantine/issues/7994)) ([0552db9](https://github.com/betagouv/ma-cantine/commit/0552db9ebdb87fef3544b439a854b4e7d89b75b0))
* **Gaspillage:** bloquer temporairement les évaluations du gaspillage alimentaire en 2027 ([#7991](https://github.com/betagouv/ma-cantine/issues/7991)) ([2d90fb3](https://github.com/betagouv/ma-cantine/commit/2d90fb34e4e0f6eda6dfb7ac2867f98fda8696ae))


### Améliorations

* **Bilans:** à partir de 2026, une cantine rattachée à un groupe peut déclarer 0 couverts (couverts additionnels) ([#7959](https://github.com/betagouv/ma-cantine/issues/7959)) ([ca85439](https://github.com/betagouv/ma-cantine/commit/ca85439c80809f31ff4d8cc57badbada665729f6))
* **Bilans:** récapitulatif : nombre de couverts (brut) du bilan de la cantine et du bilan généré par 1TD1Site ([#7969](https://github.com/betagouv/ma-cantine/issues/7969)) ([39381a0](https://github.com/betagouv/ma-cantine/commit/39381a00962b55d41d772c65ea5d512a01c770c6))
* **Brevo:** créer le contact dès la création de l'utilisateur (au lieu d'attendre la synchro de la nuit) ([#8010](https://github.com/betagouv/ma-cantine/issues/8010)) ([a648943](https://github.com/betagouv/ma-cantine/commit/a6489434b1185585bd7727c25802a8d8b723bbfc))
* **Brevo:** ne plus synchroniser les utilisateurs désactivés ([#8011](https://github.com/betagouv/ma-cantine/issues/8011)) ([d9cdb2e](https://github.com/betagouv/ma-cantine/commit/d9cdb2ea5d416f0c3a80ff7fc2b9f43dd115e925))
* **Brevo:** supprimer le contact à la suppression de l'utilisateur ([#8012](https://github.com/betagouv/ma-cantine/issues/8012)) ([aacd0b9](https://github.com/betagouv/ma-cantine/commit/aacd0b920c8d287598668328001a5fb0739baa2f))
* **Couvers groupes:** rend la somme des couverts du groupe obligatoire et même minimum que les autres ([#7966](https://github.com/betagouv/ma-cantine/issues/7966)) ([3c6ec75](https://github.com/betagouv/ma-cantine/commit/3c6ec7598255b0771db4f17928498f347c5cd6b6))
* **Invitations groupe:** change un message d'erreur ([#7961](https://github.com/betagouv/ma-cantine/issues/7961)) ([e5295a7](https://github.com/betagouv/ma-cantine/commit/e5295a770f1430503b575c95ac7e9ffe5922a88b))
* **Newsletter:** inscription uniquement en prod (formulaire masqué & pas d'appel à Brevo ailleurs) ([#8006](https://github.com/betagouv/ma-cantine/issues/8006)) ([6b7e358](https://github.com/betagouv/ma-cantine/commit/6b7e3582a3e661f44e24e8d66cbbaea41215731e))
* **Observatoire:** brancher 1TD1Site pour 2026 ([#7970](https://github.com/betagouv/ma-cantine/issues/7970)) ([9dea850](https://github.com/betagouv/ma-cantine/commit/9dea850813b2415581857d7f473abb356637842b))
* **Télédéclaration:** affiche le logo du commerce équitable ([#7954](https://github.com/betagouv/ma-cantine/issues/7954)) ([999f4ee](https://github.com/betagouv/ma-cantine/commit/999f4eedcb2867fad0dadde622f79db4f294118d))
* **Télédéclaration:** ajoute des groupes pour les volets thématiques ([#7952](https://github.com/betagouv/ma-cantine/issues/7952)) ([386a4e5](https://github.com/betagouv/ma-cantine/commit/386a4e5d3b263c2377b5be44565c6b82da1075e5))
* **Télédéclaration:** améliore l'affichage du badge optionnel et du composant coût repas ([#7973](https://github.com/betagouv/ma-cantine/issues/7973)) ([18b33a4](https://github.com/betagouv/ma-cantine/commit/18b33a4dfa09dd211f5bc5f23ffa150c7a3d0800))
* **Télédéclaration:** Campagne 2026 : dates de correction (12 au 30 avril 2027) ([#7986](https://github.com/betagouv/ma-cantine/issues/7986)) ([3e2e81c](https://github.com/betagouv/ma-cantine/commit/3e2e81c0692c668d795046e807d239ac52f3f0e5))
* **Télédéclaration:** créé des groupes pour les étapes local + origine ([#7951](https://github.com/betagouv/ma-cantine/issues/7951)) ([15f8c39](https://github.com/betagouv/ma-cantine/commit/15f8c39f2f262886829fefa5cc0ada2d6701f954))
* **Télédéclaration:** déplace les groupes de champs approvisionnement dans la config json ([#7950](https://github.com/betagouv/ma-cantine/issues/7950)) ([79143ce](https://github.com/betagouv/ma-cantine/commit/79143ce6309d9b2b599c364438ceada6ef7a587a))
* **Télédéclaration:** diverses corrections suite à la nouvelle configuration ([#7968](https://github.com/betagouv/ma-cantine/issues/7968)) ([24625bc](https://github.com/betagouv/ma-cantine/commit/24625bcf68fb45f2e5b29cbbafd2af0229b250fb))
* **Télédéclaration:** permet de réinitialiser des étapes des approvisionnements ([#7953](https://github.com/betagouv/ma-cantine/issues/7953)) ([43417e8](https://github.com/betagouv/ma-cantine/commit/43417e8ef6cb0f597a5876e299a7ca6f8725be71))
* **Télédéclaration:** réordonne les champs de la TD simplifiée ([#8004](https://github.com/betagouv/ma-cantine/issues/8004)) ([d570a95](https://github.com/betagouv/ma-cantine/commit/d570a95b24c8512967c614312e42f5c29f7f639a))
* **Télédéclaration:** simplifie le code avec la nouvelle structure ([#7949](https://github.com/betagouv/ma-cantine/issues/7949)) ([77810d3](https://github.com/betagouv/ma-cantine/commit/77810d37e6d1bffb1c0fc78ccfae3ac5c47d25b3))
* **Utilisateurs:** Admin : section dédiée pour la confirmation de l'adresse email ([#7997](https://github.com/betagouv/ma-cantine/issues/7997)) ([d965fba](https://github.com/betagouv/ma-cantine/commit/d965fbabbaa9a4dd021cd553ae72a8f2b0781719))
* **Utilisateurs:** MonComptePro : confirmer l'adresse email & afficher les champs dans l'admin ([#7996](https://github.com/betagouv/ma-cantine/issues/7996)) ([f2ace79](https://github.com/betagouv/ma-cantine/commit/f2ace7993a87f146bb96762570996a0771bf777e))


### Corrections (bugs, typos...)

* **Cantines:** Formulaire: retire le champ nombre de repas par an (cantine et groupe) ([#8002](https://github.com/betagouv/ma-cantine/issues/8002)) ([b0aa9ee](https://github.com/betagouv/ma-cantine/commit/b0aa9ee09bedbdd950f2a515100c0fd77db68880))
* **Cantines:** Imports: rend le champ nombre de repas annuels optionnel  ([#8000](https://github.com/betagouv/ma-cantine/issues/8000)) ([fce3ab9](https://github.com/betagouv/ma-cantine/commit/fce3ab93a5be25c2a455839dc5b19ab669adb155))
* **Cantines:** rend le champ "Nombre de repas annuels" optionnel ([#7999](https://github.com/betagouv/ma-cantine/issues/7999)) ([4a4b153](https://github.com/betagouv/ma-cantine/commit/4a4b1530a83ab78d1c118f54b8c519ca91c62155))
* **Gaspillage:** Factory: générer des dates de période en 2026 max ([#7993](https://github.com/betagouv/ma-cantine/issues/7993)) ([b022985](https://github.com/betagouv/ma-cantine/commit/b022985c378e3639f95a228af1e4cf350ab177b5))
* **Newsletter:** erreurs Brevo à l'inscription : ne plus planter si la réponse n'est pas du JSON & corriger le log ([#8005](https://github.com/betagouv/ma-cantine/issues/8005)) ([f058e9d](https://github.com/betagouv/ma-cantine/commit/f058e9dd8fbbaf5101cdc669ee09abe8cba09763))
* **Sécurité:** API: initialData réservé à la session web (pas de contournement des scopes OAuth) ([#7944](https://github.com/betagouv/ma-cantine/issues/7944)) ([d5bb86e](https://github.com/betagouv/ma-cantine/commit/d5bb86e54e7aefdd64d66f09f6353bdeaa584e47))
* **Sécurité:** API: ne pas permettre l'usage de l'API par un compte inactif ([#7981](https://github.com/betagouv/ma-cantine/issues/7981)) ([65b0078](https://github.com/betagouv/ma-cantine/commit/65b0078f82703474c9ab687ebdeac08d3ff82f3b))
* **Sécurité:** API: réserver les actions anti-gaspi à l'application web ([#7942](https://github.com/betagouv/ma-cantine/issues/7942)) ([0f9844b](https://github.com/betagouv/ma-cantine/commit/0f9844b5d9f0a1a56cbb13de6103d22a37a8ec72))
* **Sécurité:** API: réserver les avis à l'application web ([#7943](https://github.com/betagouv/ma-cantine/issues/7943)) ([2f394b1](https://github.com/betagouv/ma-cantine/commit/2f394b146d73552e8e8ef27d8486e1260d7ac919))
* **Sécurité:** API: réserver les résumés d'achats à l'application web ([#7941](https://github.com/betagouv/ma-cantine/issues/7941)) ([b81ef7b](https://github.com/betagouv/ma-cantine/commit/b81ef7b58d4b76fb33c5abbb39363ab85a0b752f))
* **Sécurité:** API: unlink satellite ne renvoie plus la fiche complète du groupe (204) ([#7957](https://github.com/betagouv/ma-cantine/issues/7957)) ([cf2d8a2](https://github.com/betagouv/ma-cantine/commit/cf2d8a2748161c2fb2085de4622b2dd26e192416))
* **Sécurité:** Factures: retirer le JavaScript des PDF avant stockage ([#7976](https://github.com/betagouv/ma-cantine/issues/7976)) ([837a20f](https://github.com/betagouv/ma-cantine/commit/837a20fb23e89f35033ac2faa282ce2e023442b9))
* **Télédéclaration:** corrige l'affichage des erreurs de l'étape "Couvert groupe" ([#7958](https://github.com/betagouv/ma-cantine/issues/7958)) ([29ea22a](https://github.com/betagouv/ma-cantine/commit/29ea22a2d61d3b004398063030c954c89d3ed407))
* **Télédéclaration:** corrige les champs obligatoires de la TD détaillée ([#7974](https://github.com/betagouv/ma-cantine/issues/7974)) ([d29d3c2](https://github.com/betagouv/ma-cantine/commit/d29d3c2748c4ec608e2633ae2a0410fb97617fe8))


### Technique

* **Cache:** pré-remplit les caches des dépendances sur staging, réutilisables par toutes les PR ([#7979](https://github.com/betagouv/ma-cantine/issues/7979)) ([54e18d7](https://github.com/betagouv/ma-cantine/commit/54e18d702131719113150aecbf4b83ac47c400b5))
* **Emails:** déplacer les fonctions d'envoi d'email dans common/utils/mail.py ([#7995](https://github.com/betagouv/ma-cantine/issues/7995)) ([71dd7ea](https://github.com/betagouv/ma-cantine/commit/71dd7ea66b04eb03cd8954e1595a77d38f920cf5))
* **Imports:** déplacer common/utils/file_import.py dans imports/utils/ ([#7990](https://github.com/betagouv/ma-cantine/issues/7990)) ([a606df7](https://github.com/betagouv/ma-cantine/commit/a606df7a7c7b885c86024a5a3a175439af269e23))
* **Imports:** déplacer la commande generate_import_schema dans l'app imports ([#7987](https://github.com/betagouv/ma-cantine/issues/7987)) ([c24345c](https://github.com/betagouv/ma-cantine/commit/c24345cb12242e83fbe8602d590eb1bc379c3b31))
* **Imports:** déplacer les schémas dans l'app imports (imports/schemas/) ([#7982](https://github.com/betagouv/ma-cantine/issues/7982)) ([1ca883c](https://github.com/betagouv/ma-cantine/commit/1ca883c118459da26fa5571b96dd9d6c227e011c))
* **Imports:** supprimer EmailDiagnosticImportFileView (formulaire d'aide retiré du frontend dans [#5873](https://github.com/betagouv/ma-cantine/issues/5873)) ([#7989](https://github.com/betagouv/ma-cantine/issues/7989)) ([7c8968c](https://github.com/betagouv/ma-cantine/commit/7c8968c009354c5faf761d769acfcf7e631dcc93))
* **Imports:** supprimer les anciens schémas diagnostics*.json (plus utilisés) & le tableau obsolète du README des schémas ([#7983](https://github.com/betagouv/ma-cantine/issues/7983)) ([2c0d7b6](https://github.com/betagouv/ma-cantine/commit/2c0d7b616d3b28b59ab5ad49c3cbcfe7162fefdb))
* **Imports:** Tests: déplacer les helpers assert_import_*_created dans imports/tests/utils.py ([#7988](https://github.com/betagouv/ma-cantine/issues/7988)) ([adb2641](https://github.com/betagouv/ma-cantine/commit/adb2641e93957998758aadfc1f602d0730e29026))
* **Migrations:** vérifie qu'aucune migration ne manque ([#7962](https://github.com/betagouv/ma-cantine/issues/7962)) ([857d84a](https://github.com/betagouv/ma-cantine/commit/857d84ab00c08a12f3afa2e6cc6b7b100d83bdd4))
* **Observatoire:** 1TD1Site : déclarer les années concernées dans teledeclaration/&lt;année&gt;/campagne.json ([#7971](https://github.com/betagouv/ma-cantine/issues/7971)) ([97b6532](https://github.com/betagouv/ma-cantine/commit/97b6532ad5dc76c46fc08ff99a8b951eb70f26b2))
* **pre-commit:** eslint utilise le eslint de 2024-frontend/node_modules ([#7964](https://github.com/betagouv/ma-cantine/issues/7964)) ([b55bf0d](https://github.com/betagouv/ma-cantine/commit/b55bf0df1adc32faf0354b7c86fc6a6c8c317145))
* **pre-commit:** lance les hooks pre-commit sur les fichiers modifiés des PR ([#7963](https://github.com/betagouv/ma-cantine/issues/7963)) ([0784333](https://github.com/betagouv/ma-cantine/commit/078433362aee35369086c0bdf483f637883d7367))
* **pre-commit:** met en cache les environnements des hooks ([#7978](https://github.com/betagouv/ma-cantine/issues/7978)) ([f533e58](https://github.com/betagouv/ma-cantine/commit/f533e588b12948b73c9349136de4d2d3adb160cb))
* **pre-commit:** Sécurité: ajoute `Talisman` pour inspecter les commits ([#7965](https://github.com/betagouv/ma-cantine/issues/7965)) ([c2a1c02](https://github.com/betagouv/ma-cantine/commit/c2a1c021ed3adb4cd7061ed51a85c0913f2f01d9))
* **release-please:** le check des titres de PR passe de pull_request_target à pull_request ([#7980](https://github.com/betagouv/ma-cantine/issues/7980)) ([8d5c42f](https://github.com/betagouv/ma-cantine/commit/8d5c42fdd94356e0ecf12516cda2754a60b26c21))
* **Télédéclaration:** détaille la structure du tunnel et ajoute le conditionnel ([#7947](https://github.com/betagouv/ma-cantine/issues/7947)) ([ce58172](https://github.com/betagouv/ma-cantine/commit/ce5817224490cbed7d0339143c57a2e95b63dfab))
* **Télédéclaration:** sépare la structure du tunnel et la surcouche des champs en 2 fichiers ([#7946](https://github.com/betagouv/ma-cantine/issues/7946)) ([29eacba](https://github.com/betagouv/ma-cantine/commit/29eacbacee3610585cba0d61cf49d9d580edcc5b))
* **Utilisateurs:** déplacer le signal post_save de data/signals.py dans le modèle User ([#8009](https://github.com/betagouv/ma-cantine/issues/8009)) ([f590114](https://github.com/betagouv/ma-cantine/commit/f590114f57d59199f00de8eb5479eabb138088b6))


### Documentation

* **Open Data:** Cantines: aligner la description de active_on_ma_cantine sur le code, & dbt : « cantine non supprimée » ([#7985](https://github.com/betagouv/ma-cantine/issues/7985)) ([8d4eecc](https://github.com/betagouv/ma-cantine/commit/8d4eecccb8daf2e7df69b56d1d244cbf63a2e2e9))

## [2026.69.0](https://github.com/betagouv/ma-cantine/compare/v2026.68.0...v2026.69.0) (2026-12-14)


### Nouveautés

* **Sécurité:** Achats: scan les factures via un antivirus ([#7876](https://github.com/betagouv/ma-cantine/issues/7876)) ([6cf1d75](https://github.com/betagouv/ma-cantine/commit/6cf1d75ada87c3116a8f5ad586343cddbb6ed503))
* **Sécurité:** Inscription: Ne pas autoriser les mots de passe trop simple ([#7932](https://github.com/betagouv/ma-cantine/issues/7932)) ([51f21d3](https://github.com/betagouv/ma-cantine/commit/51f21d3f0dce57b006288e5fb3afe6d4ee6271b6))


### Améliorations

* **Sécurité:** Connexion via lien magique: empêcher de deviner les emails déjà présent ([#7933](https://github.com/betagouv/ma-cantine/issues/7933)) ([02d5081](https://github.com/betagouv/ma-cantine/commit/02d5081473431a6571307e24e65002e465b651a9))


### Corrections (bugs, typos...)

* **1TD1Site:** ne pas planter quand un satellite n'a pas de nombre_repas_an et qu'une valeur appro vaut 0 ([#7939](https://github.com/betagouv/ma-cantine/issues/7939)) ([2243ef3](https://github.com/betagouv/ma-cantine/commit/2243ef3a8e6c17fd6f67eebeba67e5145b6f3eac))
* **Imports:** corrige les fautes de frappe des pages d'import et des messages de validation ([#7940](https://github.com/betagouv/ma-cantine/issues/7940)) ([f500d0c](https://github.com/betagouv/ma-cantine/commit/f500d0c89e98aa07406c8412cf7897e09b550f60))
* **Sécurité:** Achats: limite la taille des factures à 10 Mo (vérifié côté API) ([#7936](https://github.com/betagouv/ma-cantine/issues/7936)) ([bf2c3ba](https://github.com/betagouv/ma-cantine/commit/bf2c3ba6e3e6ea8e74126f73835450230dc67422))
* **Sécurité:** Achats: n'accepte que les factures PDF, JPEG ou PNG (vérifié côté API) ([#7935](https://github.com/betagouv/ma-cantine/issues/7935)) ([03c4014](https://github.com/betagouv/ma-cantine/commit/03c40141fc6e419f3feeb9d4856e0a8417c9cd4e))
* **Sécurité:** Admin: nettoyer le HTML des champs riches (CKEditor) à l'enregistrement (éviter une attaque stored-XSS) ([#7930](https://github.com/betagouv/ma-cantine/issues/7930)) ([a32a29e](https://github.com/betagouv/ma-cantine/commit/a32a29eee8a6cdb9d5d2220a7ff432a416bea8ce))


### Technique

* **Fichiers:** fusionne CSV_IMPORT_MAX_SIZE et INVOICE_MAX_SIZE en UPLOAD_MAX_SIZE ([#7938](https://github.com/betagouv/ma-cantine/issues/7938)) ([478a025](https://github.com/betagouv/ma-cantine/commit/478a025fda97e77112ad590f8eecd938d2d6266d))

## [2026.68.0](https://github.com/betagouv/ma-cantine/compare/v2026.67.0...v2026.68.0) (2026-12-11)


### Nouveautés

* **Télédéclaration:** ajoute le bloc de remplissage automatique dans la page "Mode de Saisie" ([#7908](https://github.com/betagouv/ma-cantine/issues/7908)) ([8982998](https://github.com/betagouv/ma-cantine/commit/89829983a0649585d492aaef10cd1e5a7bd3380d))
* **Télédéclaration:** ajoute une modale après le pré-remplissage automatique ([#7909](https://github.com/betagouv/ma-cantine/issues/7909)) ([b35f0db](https://github.com/betagouv/ma-cantine/commit/b35f0db8cbb08abbd51a591d0877e1bb86d8abb6))


### Améliorations

* **1TD1Site:** gérer 2026 dans le script de génération (répartition selon le nombre_repas_an des satellites) ([#7904](https://github.com/betagouv/ma-cantine/issues/7904)) ([39a9485](https://github.com/betagouv/ma-cantine/commit/39a9485abc0bf1dc880196b2ad6610cf402d25a0))
* **Bilans:** à partir de 2026, une cantine rattachée à un groupe doit utiliser la saisie détaillée ([#7926](https://github.com/betagouv/ma-cantine/issues/7926)) ([695049e](https://github.com/betagouv/ma-cantine/commit/695049e9fbcaff94ac531555226cd75dfd54862e))
* **Cantines:** recherche_entreprises_data : stocke aussi le code NAF 2025 (activite_principale_naf25) ([#7911](https://github.com/betagouv/ma-cantine/issues/7911)) ([89849f3](https://github.com/betagouv/ma-cantine/commit/89849f3c8b43eae2cf9c6f42bb8657fa1e8a0ef1))
* **Cantines:** recherche_entreprises_data : stocke aussi le siège de l'unité légale (adresse, coordonnées, commune) ([#7901](https://github.com/betagouv/ma-cantine/issues/7901)) ([69cf133](https://github.com/betagouv/ma-cantine/commit/69cf1333a1f09cf3f70f7db94c23c75e8e84b654))
* **Cantines:** recherche_entreprises_data : stocke aussi les codes UAI & FINESS ([#7916](https://github.com/betagouv/ma-cantine/issues/7916)) ([a44fcc2](https://github.com/betagouv/ma-cantine/commit/a44fcc2d56c90bc1d9325fbca8fa8a2fa2d299d3))
* **Cantines:** recherche_entreprises_data : stocke aussi les noms (nom de l'unité légale, enseignes & nom commercial) ([#7914](https://github.com/betagouv/ma-cantine/issues/7914)) ([d0623be](https://github.com/betagouv/ma-cantine/commit/d0623bed07132dbb15bdcf0632a94f1625520585))
* **dbt:** mart_cantines, codes NAF 2025 & NAF du siège (API Recherche Entreprises) ([#7912](https://github.com/betagouv/ma-cantine/issues/7912)) ([b1f833f](https://github.com/betagouv/ma-cantine/commit/b1f833fe9d2d763319065fe5f744bfce03598de6))
* **dbt:** mart_cantines, codes UAI & FINESS de l'établissement & du siège (API Recherche Entreprises) ([#7917](https://github.com/betagouv/ma-cantine/issues/7917)) ([e0b63af](https://github.com/betagouv/ma-cantine/commit/e0b63aff5754b79cc593c2c3a43fa5327477d04b))
* **dbt:** mart_cantines, données du siège de l'unité légale (API Recherche Entreprises) ([#7902](https://github.com/betagouv/ma-cantine/issues/7902)) ([4c31970](https://github.com/betagouv/ma-cantine/commit/4c31970586d058dea420c6655dd3a7b02c402104))
* **dbt:** mart_cantines, noms de l'unité légale, de l'établissement & du siège (API Recherche Entreprises) ([#7915](https://github.com/betagouv/ma-cantine/issues/7915)) ([72dd97d](https://github.com/betagouv/ma-cantine/commit/72dd97d011187fb24572a9cfda158483c321ab6d))
* **Données géo:** canteen_update_geo_data_using_city_insee_code : option --skip-history ([#7910](https://github.com/betagouv/ma-cantine/issues/7910)) ([ba19a0c](https://github.com/betagouv/ma-cantine/commit/ba19a0c959750cd1e0567a88c18d273547be6b3d))
* **Formulaires:** change l'affichage de la mention "Optionnel" ([#7922](https://github.com/betagouv/ma-cantine/issues/7922)) ([520a213](https://github.com/betagouv/ma-cantine/commit/520a2133377d86e1e6cff7aee448b820f8922a66))
* **Historique:** nouvelle source COMMAND pour les modifications faites par une commande (manage.py) ([#7898](https://github.com/betagouv/ma-cantine/issues/7898)) ([7d1420b](https://github.com/betagouv/ma-cantine/commit/7d1420b4d09b64c718af8b36a1bbabe21422a018))
* **Télédécaration:** rend le bloc OSA achats liés réutilisable ([#7906](https://github.com/betagouv/ma-cantine/issues/7906)) ([e2d49ac](https://github.com/betagouv/ma-cantine/commit/e2d49ac35548096dcfe70145af21f8f121e50264))
* **Télédéclaration:** diverses améliorations ([#7921](https://github.com/betagouv/ma-cantine/issues/7921)) ([bb26ce4](https://github.com/betagouv/ma-cantine/commit/bb26ce4b2aa008c6abfeb3703cbce629e3193b5e))


### Corrections (bugs, typos...)

* **Invitations:** différents correctifs ([#7920](https://github.com/betagouv/ma-cantine/issues/7920)) ([b773abc](https://github.com/betagouv/ma-cantine/commit/b773abc867a3b99e2ee2869103fbab4cdf5a58cc))
* **Invitations:** ne bloque l'acceptation d'une cantine ayant télédéclaré que pendant la campagne ([#7931](https://github.com/betagouv/ma-cantine/issues/7931)) ([f62bbe7](https://github.com/betagouv/ma-cantine/commit/f62bbe76c58c6af1102320e332703664aef92614))
* **Télédéclaration:** supprime l'option de saisie automatique dans les types de saisie ([#7905](https://github.com/betagouv/ma-cantine/issues/7905)) ([30b98fd](https://github.com/betagouv/ma-cantine/commit/30b98fd4b18877a361c365f0918ef1fb9e5917a9))


### Technique

* **Diagnostics:** central_kitchen_diagnostic_mode devient un champ legacy en lecture seule ([#7924](https://github.com/betagouv/ma-cantine/issues/7924)) ([1ea41b1](https://github.com/betagouv/ma-cantine/commit/1ea41b18ffca6e2c323be06c61c531a9eec7479a))
* **Diagnostics:** status = SUBMITTED comme seule source pour savoir si un diagnostic est télédéclaré ([#7923](https://github.com/betagouv/ma-cantine/issues/7923)) ([82a1809](https://github.com/betagouv/ma-cantine/commit/82a180920a4181b707d0ef82b7397a28b41f85aa))
* **Données géo:** canteen_update_geo_data_using_city_insee_code : sauvegarde par lots (bulk_update_with_history) ([#7897](https://github.com/betagouv/ma-cantine/issues/7897)) ([2038433](https://github.com/betagouv/ma-cantine/commit/20384336c57fd4737f8d6c5adc0f8de0cadcf631))
* **Invitations:** supprime l'ancien endpoint `/link` (rattachement d'un satellite à un groupe) (remplacé par les invitations) ([#7927](https://github.com/betagouv/ma-cantine/issues/7927)) ([b8aaaae](https://github.com/betagouv/ma-cantine/commit/b8aaaae64c38eb6dd200fc2beff8e89401023839))

## [2026.67.0](https://github.com/betagouv/ma-cantine/compare/v2026.66.0...v2026.67.0) (2026-12-07)


### Nouveautés

* **dbt:** mart_cantines, données de l'API Recherche Entreprises (état, NAF, nature juridique, adresse, latitude, longitude) ([#7826](https://github.com/betagouv/ma-cantine/issues/7826)) ([d2db454](https://github.com/betagouv/ma-cantine/commit/d2db454e5c9b0c1258be0ecfa6a17df4aa1590e3))
* **Invitation:** ajoute la modale pour répondre à l'invitation ([#7840](https://github.com/betagouv/ma-cantine/issues/7840)) ([802f5f9](https://github.com/betagouv/ma-cantine/commit/802f5f9a1d483c4675feb83308dff1b26660f6f3))
* **Invitations:** affiche les invitations à rejoindre le groupe sur le tableau de bord ([#7838](https://github.com/betagouv/ma-cantine/issues/7838)) ([f9c4aa1](https://github.com/betagouv/ma-cantine/commit/f9c4aa1770bb96c8d9bd83e6e3aa0d5a7c93a92d))
* **Invitations:** affiche les invitations envoyées par le groupe ([#7828](https://github.com/betagouv/ma-cantine/issues/7828)) ([220b6d8](https://github.com/betagouv/ma-cantine/commit/220b6d821712286d7f8a8941029ec4bdd8b6f51c))
* **Invitations:** affiche les invitations sur la page de la cantine ([#7841](https://github.com/betagouv/ma-cantine/issues/7841)) ([4bf4c8b](https://github.com/betagouv/ma-cantine/commit/4bf4c8bbf59a7f3de1e333ade685c71cc2c834bc))
* **Invitations:** ajoute l'invitation à rejoindre une groupe ([#7794](https://github.com/betagouv/ma-cantine/issues/7794)) ([8b99037](https://github.com/betagouv/ma-cantine/commit/8b99037721f332582a1e55cf078d1c93cacfcd49))
* **Invitations:** permet d'annuler une invitation envoyée ([#7829](https://github.com/betagouv/ma-cantine/issues/7829)) ([d761c70](https://github.com/betagouv/ma-cantine/commit/d761c70c2ed4fbd18b8ed430eaca0e9d52f31c4b))
* **Login:** Limite le nombre de tentatives de connexion ([#7864](https://github.com/betagouv/ma-cantine/issues/7864)) ([e0f7919](https://github.com/betagouv/ma-cantine/commit/e0f7919cb2c8cb89cc74310b5105011fe06036f6))
* **Tâches asynchrones:** remplace Celery & Redis par cron.json ([#7285](https://github.com/betagouv/ma-cantine/issues/7285)) ([ae02910](https://github.com/betagouv/ma-cantine/commit/ae02910173180daa5187aec70e3bd0f9ebf0880e))


### Améliorations

* **Admin:** recherche par ID exact (et non plus « contient ») ([#7870](https://github.com/betagouv/ma-cantine/issues/7870)) ([d5ea2f5](https://github.com/betagouv/ma-cantine/commit/d5ea2f5b76b5adfca50ccb8776bdb64d2dbc20e8))
* **Admin:** recherche par nom (cantine, utilisateur…) insensible aux accents ([#7871](https://github.com/betagouv/ma-cantine/issues/7871)) ([f5c0acf](https://github.com/betagouv/ma-cantine/commit/f5c0acfde76190e10d56042980a6751e2bc34e71))
* **Admin:** recherche par SIRET / SIREN même avec des espaces, et uniquement en début de numéro ([#7869](https://github.com/betagouv/ma-cantine/issues/7869)) ([b23e21a](https://github.com/betagouv/ma-cantine/commit/b23e21ac3e60b8b30b7eaf028a5702f48c744a59))
* **Admin:** recherche sur les admins Message, Expés, ResourceAction & Review (+ textes d'aide) ([#7873](https://github.com/betagouv/ma-cantine/issues/7873)) ([478324b](https://github.com/betagouv/ma-cantine/commit/478324bfd2bfed9696fc8474a4d6ed63d36a50e6))
* **Données géo:** communes.json : ajoute les codes postaux (codesPostaux) ([#7880](https://github.com/betagouv/ma-cantine/issues/7880)) ([2814f66](https://github.com/betagouv/ma-cantine/commit/2814f669101edcb3bd59b99585bcde8021a5d324))
* **Données géo:** normalisation explicite des libellés géo (normalize_geo_label) & regénère pats.json ([#7843](https://github.com/betagouv/ma-cantine/issues/7843)) ([ddf917c](https://github.com/betagouv/ma-cantine/commit/ddf917ca9e41013a54aff29a3be3a7ca71ce794f))
* **Groupe:** Invitation : un groupe ayant télédéclaré ne peut pas envoyer d'invitation pendant la campagne ([#7849](https://github.com/betagouv/ma-cantine/issues/7849)) ([98ecb0b](https://github.com/betagouv/ma-cantine/commit/98ecb0b1507585cbab7d33df373fda3ab323ba9c))
* **Groupe:** Invitation : une cantine ayant télédéclaré ne peut pas accepter d'invitation pendant la campagne ([#7850](https://github.com/betagouv/ma-cantine/issues/7850)) ([89c4fa4](https://github.com/betagouv/ma-cantine/commit/89c4fa4c47508bbdc67dd0d1d9d1be43ed6e90ea))
* **Groupe:** Invitation : une cantine peut recevoir des invitations de plusieurs groupes (les autres sont refusées à l'acceptation) ([#7853](https://github.com/betagouv/ma-cantine/issues/7853)) ([d48a2d3](https://github.com/betagouv/ma-cantine/commit/d48a2d3dd5b0526a2cfc375838112576d1e0b8e4))
* **Invitation:** créé un fichier de configuration ([#7839](https://github.com/betagouv/ma-cantine/issues/7839)) ([a424987](https://github.com/betagouv/ma-cantine/commit/a424987aee5f6345a3a3d5b2da0976066b115536))
* **Invitations:** affiche un avertissement si le groupe a des invitations en attente avant de télédéclarer ([#7867](https://github.com/betagouv/ma-cantine/issues/7867)) ([98265a3](https://github.com/betagouv/ma-cantine/commit/98265a303c6d3a00e7179f4a3655fed131eaf92b))
* **Invitations:** corrections de textes ([#7866](https://github.com/betagouv/ma-cantine/issues/7866)) ([e956e43](https://github.com/betagouv/ma-cantine/commit/e956e43436a36dfe83bf6ffbdce1d14201244bd5))
* **Invitations:** différencie les cantines du groupe et celles invitées ([#7793](https://github.com/betagouv/ma-cantine/issues/7793)) ([fefeaba](https://github.com/betagouv/ma-cantine/commit/fefeaba41d0539377b2d945b848c5d87312ab8ae))
* **Invitations:** homogénéise l'utilisation des tableaux des cantines et de la barre de recherche ([#7830](https://github.com/betagouv/ma-cantine/issues/7830)) ([8144a96](https://github.com/betagouv/ma-cantine/commit/8144a96918084f43b4294a5a57a2849d88d45591))
* **Invitations:** tâche nocturne qui annule les invitations en attente qui ne peuvent plus être acceptées ([#7879](https://github.com/betagouv/ma-cantine/issues/7879)) ([ea9938b](https://github.com/betagouv/ma-cantine/commit/ea9938bc0d3cd7d1047f09a542f2e576b7fbc16a))
* **Télédéclaration:** déplace le bouton "Modifier ma télédéclaration" ([#7875](https://github.com/betagouv/ma-cantine/issues/7875)) ([7e388e7](https://github.com/betagouv/ma-cantine/commit/7e388e725f5ac9c0cff8250ed6b71985cd8cbd99))
* **Télédéclaration:** revoit l'affichage des accordéons ([#7877](https://github.com/betagouv/ma-cantine/issues/7877)) ([316fd4f](https://github.com/betagouv/ma-cantine/commit/316fd4fe910b9bd23a654cafe56246d6641902b5))


### Corrections (bugs, typos...)

* **Données géo:** PAT: décode le fichier en Windows-1252 (servi en utf-8), pour ne plus avoir de « � » dans les libellés ([#7842](https://github.com/betagouv/ma-cantine/issues/7842)) ([63f4600](https://github.com/betagouv/ma-cantine/commit/63f46008f613778ec07db6fb8b314f62214d5285))
* **Télédéclarations:** ajustements dans les formulaires ([#7882](https://github.com/betagouv/ma-cantine/issues/7882)) ([1ac82f4](https://github.com/betagouv/ma-cantine/commit/1ac82f499e5e9e2df19d849996fd29712e99f390))
* **Télédéclarations:** différents ajustements ([#7892](https://github.com/betagouv/ma-cantine/issues/7892)) ([0bf7c8b](https://github.com/betagouv/ma-cantine/commit/0bf7c8ba85ccfad6a44683768ca195c0d0bc6e20))


### Technique

* **Admin:** CanteenSearchMixin pour la recherche par cantine ([#7874](https://github.com/betagouv/ma-cantine/issues/7874)) ([520c4a2](https://github.com/betagouv/ma-cantine/commit/520c4a2d426ef0f8c605f6347d5c9e623ce7ab29))
* **Admin:** EventLog : filtre « déclenchement » (cron / manuel) pour les commandes ([#7857](https://github.com/betagouv/ma-cantine/issues/7857)) ([eb3a4ab](https://github.com/betagouv/ma-cantine/commit/eb3a4ab24939a86eba976efab61dcde79002a0f5))
* **Admin:** supprime les tests de l'admin (diagnostic, eventlog) ([#7868](https://github.com/betagouv/ma-cantine/issues/7868)) ([645fc00](https://github.com/betagouv/ma-cantine/commit/645fc00063a8c58145d6c865d9d178d8d06c918d))
* **Cantines:** messages d'erreur impersonnels (groupe télédéclaré avec son nom, ministère de tutelle) ([#7894](https://github.com/betagouv/ma-cantine/issues/7894)) ([8ac508e](https://github.com/betagouv/ma-cantine/commit/8ac508e59544bf485d02cd7260bb64bcf6072067))
* **CMS:** supprime l'API Wagtail v2 inutilisée (apicms/v1) ([#7824](https://github.com/betagouv/ma-cantine/issues/7824)) ([912e4fc](https://github.com/betagouv/ma-cantine/commit/912e4fc4f5abbdca8417dd5825c1e56b43e8a8c5))
* **deps-dev:** bump @vitejs/plugin-vue from 6.0.8 to 6.0.11 in /2024-frontend ([#7817](https://github.com/betagouv/ma-cantine/issues/7817)) ([af88d0f](https://github.com/betagouv/ma-cantine/commit/af88d0f322a5818d3a32defe055eb97f4102f7de))
* **deps-dev:** bump cross-spawn from 7.0.6 to 7.1.2 in /2024-frontend ([#7837](https://github.com/betagouv/ma-cantine/issues/7837)) ([f49b83b](https://github.com/betagouv/ma-cantine/commit/f49b83bd5f21198e408c7b40754759cfe5b05e8f))
* **deps-dev:** bump minimatch from 11.0.9 to 11.0.10 in /2024-frontend ([#7888](https://github.com/betagouv/ma-cantine/issues/7888)) ([e1e5dcf](https://github.com/betagouv/ma-cantine/commit/e1e5dcf574eb5582bc851d4f225cb2bd63503079))
* **deps:** bump @intlify/core-base and vue-i18n in /2024-frontend ([#7887](https://github.com/betagouv/ma-cantine/issues/7887)) ([b87c10d](https://github.com/betagouv/ma-cantine/commit/b87c10dd874891d8dc774e86307cec278ee79c9f))
* **deps:** bump @intlify/shared and vue-i18n in /2024-frontend ([#7890](https://github.com/betagouv/ma-cantine/issues/7890)) ([8ae5298](https://github.com/betagouv/ma-cantine/commit/8ae5298004ba5e19a7d997c8dadbeb75b4ec9783))
* **deps:** bump vue-router from 5.3.0 to 5.5.3 in /2024-frontend ([#7816](https://github.com/betagouv/ma-cantine/issues/7816)) ([4998588](https://github.com/betagouv/ma-cantine/commit/4998588985fddcda1f4181578e2131b5ed7831db))
* **deps:** met à jour django (5.2.20) ([#7895](https://github.com/betagouv/ma-cantine/issues/7895)) ([65cba7a](https://github.com/betagouv/ma-cantine/commit/65cba7aee8855deb5bd14da3045481518b23dc40))
* **Données géo:** commande canteen_update_geolocation_data_using_siret : remplit le code INSEE manquant & option --only-missing-city-insee-code ([#7883](https://github.com/betagouv/ma-cantine/issues/7883)) ([a2b5ba6](https://github.com/betagouv/ma-cantine/commit/a2b5ba6ed2062cbacffbe72a590db0ec364fc1cc))
* **Données géo:** découpe common/api/datagouv.py en un dossier (client, ma_cantine, pat) ([#7854](https://github.com/betagouv/ma-cantine/issues/7854)) ([b4f3e1f](https://github.com/betagouv/ma-cantine/commit/b4f3e1fcbb4c9c99089bebc8179579237ba3e8ad))
* **Données géo:** lance les tests de common/api (__init__.py manquant) et répare les 4 tests obsolètes ([#7844](https://github.com/betagouv/ma-cantine/issues/7844)) ([b6642cd](https://github.com/betagouv/ma-cantine/commit/b6642cdb3a236b12c9119ae00d75b04110f52eb6))
* **Données géo:** SIRET : interprétation commune de la réponse Recherche Entreprises (tâche & commande) ([#7884](https://github.com/betagouv/ma-cantine/issues/7884)) ([338cd1e](https://github.com/betagouv/ma-cantine/commit/338cd1eed625e2c74d1948835eda6dfa563151c6))
* **Données géo:** supprime communes_avec_epci.json & le scope city_with_epci (non utilisés) ([#7848](https://github.com/betagouv/ma-cantine/issues/7848)) ([34833c3](https://github.com/betagouv/ma-cantine/commit/34833c36296f98adc4df92e38adc6c68aa0b4f13))
* **Invitations:** message d'erreur dédié à l'acceptation si le groupe a télédéclaré, messages impersonnels ([#7893](https://github.com/betagouv/ma-cantine/issues/7893)) ([4d97d8d](https://github.com/betagouv/ma-cantine/commit/4d97d8d53cbf5706a7e4e8f18bc824af10b0817b))
* **Tâches asynchrones:** supprime les tables de django-celery-results ([#7858](https://github.com/betagouv/ma-cantine/issues/7858)) ([398ce35](https://github.com/betagouv/ma-cantine/commit/398ce35b6f810462ccb1cda65a32a2468f031d1d))
* **Utilisateurs:** déplace les tests de connexion dans web/tests ([#7896](https://github.com/betagouv/ma-cantine/issues/7896)) ([b47277a](https://github.com/betagouv/ma-cantine/commit/b47277a2e626af7fcf484f8cfe96fac2c6fca550))

## [2026.66.0](https://github.com/betagouv/ma-cantine/compare/v2026.65.0...v2026.66.0) (2026-12-02)


### Nouveautés

* **Groupe:** API : endpoint GET /invitations ([#7770](https://github.com/betagouv/ma-cantine/issues/7770)) ([66c45ac](https://github.com/betagouv/ma-cantine/commit/66c45ac88ca6669a3d5a3737e128470b5f402669))
* **Groupe:** API : endpoint POST /invitations (créer une invitation) ([#7773](https://github.com/betagouv/ma-cantine/issues/7773)) ([a3be4ce](https://github.com/betagouv/ma-cantine/commit/a3be4ce360390c9aee8813401541f547cc7a2e6b))
* **Groupe:** Invitation : accepter (modèle + endpoint POST /invitations/&lt;id&gt;/accept) ([#7771](https://github.com/betagouv/ma-cantine/issues/7771)) ([eb1f247](https://github.com/betagouv/ma-cantine/commit/eb1f247de28e577e1f3daedf4400815ed543ef73))
* **Groupe:** Invitation : annuler (modèle + endpoint POST /invitations/&lt;id&gt;/cancel) ([#7774](https://github.com/betagouv/ma-cantine/issues/7774)) ([cb491aa](https://github.com/betagouv/ma-cantine/commit/cb491aa3d05c5ca0e03b06214250975e5a76874b))
* **Groupe:** Invitation : refuser (modèle + endpoint POST /invitations/&lt;id&gt;/decline) ([#7772](https://github.com/betagouv/ma-cantine/issues/7772)) ([fb08840](https://github.com/betagouv/ma-cantine/commit/fb088408c35ea2967f335b14daac5f81bdd55927))
* **Groupe:** nouveau modèle Invitation (pour ajouter un restaurant satellite à un groupe) ([#7766](https://github.com/betagouv/ma-cantine/issues/7766)) ([e985aba](https://github.com/betagouv/ma-cantine/commit/e985abac73d2df4e033e879bf6f71a07f341d35a))
* **Télédéclaration:** Campagne 2026 : dates officielles & lien Légifrance ([#7810](https://github.com/betagouv/ma-cantine/issues/7810)) ([475a00a](https://github.com/betagouv/ma-cantine/commit/475a00a179055cc9764aa3eb8e0b946d66a07e4d))
* **Télédéclaration:** permettre d'annuler sa télédéclaration ([#7834](https://github.com/betagouv/ma-cantine/issues/7834)) ([3c6a4e0](https://github.com/betagouv/ma-cantine/commit/3c6a4e00c6c9f6f7685020d1ba8b9b1182423a34))


### Améliorations

* **Cantine:** création d'un composant pour le style de bloc de suppression ([#7831](https://github.com/betagouv/ma-cantine/issues/7831)) ([c54af2d](https://github.com/betagouv/ma-cantine/commit/c54af2d7e8f884c9231a7fa7c2fcef240ce8cb96))
* **Cantine:** déplace la page de suppression d'une cantine dans une modale ([#7832](https://github.com/betagouv/ma-cantine/issues/7832)) ([f533894](https://github.com/betagouv/ma-cantine/commit/f5338945e49dcf108a69249d983d27965989c9b8))
* **Cantines:** recherche_entreprises_data : stocke aussi l'adresse & les coordonnées (latitude, longitude) de l'établissement ([#7762](https://github.com/betagouv/ma-cantine/issues/7762)) ([2777bef](https://github.com/betagouv/ma-cantine/commit/2777bef620be9ad20e05ad4d37a508f566ff372f))
* **Groupe:** API : /invitations : ajoute la direction (envoyée / reçue) & son filtre ([#7775](https://github.com/betagouv/ma-cantine/issues/7775)) ([0a88941](https://github.com/betagouv/ma-cantine/commit/0a88941593f76dd74dfc7d385e0ccdc26f7f2b3f))
* **Groupe:** Invitation : ajoute les règles de validation ([#7767](https://github.com/betagouv/ma-cantine/issues/7767)) ([5f4505b](https://github.com/betagouv/ma-cantine/commit/5f4505bf4f283c8ee9f0d35b3dce6cf10c10a43e))
* **Open data:** export des cantines sans pandas (mémoire constante) ([#7796](https://github.com/betagouv/ma-cantine/issues/7796)) ([09e15bd](https://github.com/betagouv/ma-cantine/commit/09e15bde4ad124208d285fa3af2a56aeea9728f8))
* **Open data:** export des télédéclarations sans pandas ([#7797](https://github.com/betagouv/ma-cantine/issues/7797)) ([7e541c9](https://github.com/betagouv/ma-cantine/commit/7e541c9412f443b880630c757a0b2e84901351d9))


### Corrections (bugs, typos...)

* **Brevo:** commande user_update_brevo_contacts : contacts absents de Brevo marqués brevo_is_deleted, et lot relancé sans eux ([#7742](https://github.com/betagouv/ma-cantine/issues/7742)) ([d84763c](https://github.com/betagouv/ma-cantine/commit/d84763c4bcef54b8e4a076ed6057ef106789e667))
* **Diagnostics:** les bilans antérieurs à 2021 (ex : 2020) n'entraînent plus d'erreur 500 sur les cantines publiées ([#7827](https://github.com/betagouv/ma-cantine/issues/7827)) ([87dafec](https://github.com/betagouv/ma-cantine/commit/87dafec51c49faeed8c6d9765f14f3498cb8b0f1))


### Technique

* **Cantines:** commande canteen_fill_declaration_donnees_year_field : ne charge plus tous les diagnostics en mémoire ([#7792](https://github.com/betagouv/ma-cantine/issues/7792)) ([11a8546](https://github.com/betagouv/ma-cantine/commit/11a8546e4d7a0167f2f12b81847e1b168ffc4a28))
* **Cantines:** Données géo: renomme la commande de remplissage en canteen_update_geo_data_using_city_insee_code et y intègre la MAJ des PAT ([#7822](https://github.com/betagouv/ma-cantine/issues/7822)) ([520ae12](https://github.com/betagouv/ma-cantine/commit/520ae125291ea8ab550dfea5bdae971e085e6eaa))
* **Cantines:** renomme la commande canteen_update_recherche_entreprises_data en canteen_update_recherche_entreprises_data_using_siret_or_siren ([#7761](https://github.com/betagouv/ma-cantine/issues/7761)) ([a819f98](https://github.com/betagouv/ma-cantine/commit/a819f98f9898824fd93e1d09d81ed2a896a75b05))
* **CI:** adopter le lockfile des workflows GitHub Actions (actions.lock) ([#7758](https://github.com/betagouv/ma-cantine/issues/7758)) ([33ad98a](https://github.com/betagouv/ma-cantine/commit/33ad98a633c2c58fcd8d76655a928cfc270231a4))
* **CI:** màj des GitHub Actions vers leur dernière version majeure ([#7757](https://github.com/betagouv/ma-cantine/issues/7757)) ([2320f23](https://github.com/betagouv/ma-cantine/commit/2320f230a0d4d54dd9ea213ad696b0fdfbeef220))
* **deps-dev:** bump eslint from 10.12.0 to 10.15.0 in /2024-frontend ([#7783](https://github.com/betagouv/ma-cantine/issues/7783)) ([82f15c5](https://github.com/betagouv/ma-cantine/commit/82f15c5ab9d4a01edfab2bf9bd1a8eab07bafa3f))
* **deps-dev:** bump prettier from 3.9.9 to 3.10.1 in /2024-frontend ([#7786](https://github.com/betagouv/ma-cantine/issues/7786)) ([e2ca590](https://github.com/betagouv/ma-cantine/commit/e2ca59036c7288d0d908560009fb775dc3b729b1))
* **deps-dev:** bump sass-embedded from 1.105.0 to 1.108.2 in /2024-frontend ([#7781](https://github.com/betagouv/ma-cantine/issues/7781)) ([ed84f82](https://github.com/betagouv/ma-cantine/commit/ed84f82f28dfd76ce2b3126ddf758c5269fc009e))
* **deps:** bump django-magicauth à la v1.0.3 (correctif sécurité) ([#7801](https://github.com/betagouv/ma-cantine/issues/7801)) ([3ef765d](https://github.com/betagouv/ma-cantine/commit/3ef765d08ea50c4b79103f1cb147c50ed371c752))
* **deps:** Dependabot: màj mensuelle des GitHub Actions ([#7760](https://github.com/betagouv/ma-cantine/issues/7760)) ([a769897](https://github.com/betagouv/ma-cantine/commit/a7698978b34706725eed171484a77dd983a1b6a8))
* **deps:** déplace django-debug-toolbar dans les dépendances de dev ([#7805](https://github.com/betagouv/ma-cantine/issues/7805)) ([b9a39dc](https://github.com/betagouv/ma-cantine/commit/b9a39dc6046a05afdaf8dc25380fb00e3de81409))
* **deps:** déplace ipython dans les dépendances principales (shell_plus en prod) ([#7835](https://github.com/betagouv/ma-cantine/issues/7835)) ([c241acf](https://github.com/betagouv/ma-cantine/commit/c241acf23dcdacabcff2e6b02b50be63def45b13))
* **deps:** exporte requirements.txt sans les dépendances de dev (--no-dev) ([#7809](https://github.com/betagouv/ma-cantine/issues/7809)) ([112f9aa](https://github.com/betagouv/ma-cantine/commit/112f9aa1bd56f50d3717b006da4296ad3f98c5f3))
* **deps:** met à jour django-anymail (15.3) ([#7807](https://github.com/betagouv/ma-cantine/issues/7807)) ([ece1a08](https://github.com/betagouv/ma-cantine/commit/ece1a088aa422d59f6ed0d6832fbe3c7d12f4b1b))
* **deps:** met à jour django-debug-toolbar (8.0.0) ([#7804](https://github.com/betagouv/ma-cantine/issues/7804)) ([c8eb0c8](https://github.com/betagouv/ma-cantine/commit/c8eb0c8a8e41e3ee4c9c07427429332db0b511c0))
* **deps:** met à jour django-filter (26.2) & djangorestframework (3.18.3) ([#7806](https://github.com/betagouv/ma-cantine/issues/7806)) ([1568b1b](https://github.com/betagouv/ma-cantine/commit/1568b1b6aac48a29e140f897ffff303e0f42936b))
* **deps:** met à jour les dépendances vulnérables (svglib, soupsieve, opentelemetry-api, platformdirs, pydantic) & aiohttp, dbt-adapters, markdown-it-py ([#7803](https://github.com/betagouv/ma-cantine/issues/7803)) ([f69c521](https://github.com/betagouv/ma-cantine/commit/f69c521d56087dc3d90e390ea875a2dc1336440e))
* **deps:** supprime pandas & numpy ([#7798](https://github.com/betagouv/ma-cantine/issues/7798)) ([b596986](https://github.com/betagouv/ma-cantine/commit/b59698604e7d610f2ab0298422f0ecd9e3ff369c))
* **GitHub Actions:** vérifier le lockfile des workflows ([#7759](https://github.com/betagouv/ma-cantine/issues/7759)) ([4b1742f](https://github.com/betagouv/ma-cantine/commit/4b1742f76e7279920e3582a60d411029395052f3))
* **magicauth:** ajoute des tests sur la connexion par lien email ([#7800](https://github.com/betagouv/ma-cantine/issues/7800)) ([677be90](https://github.com/betagouv/ma-cantine/commit/677be902222c9dbf389f84329f6a35eb5a305dde))
* **Télédéclaration:** dates de campagne dans teledeclaration/&lt;année&gt;/campagne.json ([#7811](https://github.com/betagouv/ma-cantine/issues/7811)) ([ef4f20f](https://github.com/betagouv/ma-cantine/commit/ef4f20f2ac3e3b6d372d67479904c83985ad68ad))


### Documentation

* **Données géo:** compléter la doc (MAJ communes, EPCI & PAT, Recherche Entreprises, départements & régions) ([#7823](https://github.com/betagouv/ma-cantine/issues/7823)) ([844f8a6](https://github.com/betagouv/ma-cantine/commit/844f8a663a640e396271ce4bca24e8585744ab87))

## [2026.65.0](https://github.com/betagouv/ma-cantine/compare/v2026.64.0...v2026.65.0) (2026-11-24)


### Nouveautés

* **Diagnostics:** nombre de repas par an minimum 3 (cantines & satellites) ([#7747](https://github.com/betagouv/ma-cantine/issues/7747)) ([2454d85](https://github.com/betagouv/ma-cantine/commit/2454d8561afb1d9cdc3954774d3402cf0aa1ba1e))


### Améliorations

* **Bandeau démo:** positionne le bandeau au dessus du menu pour l'ancien frontend ([#7743](https://github.com/betagouv/ma-cantine/issues/7743)) ([c2e36d9](https://github.com/betagouv/ma-cantine/commit/c2e36d9f5dd4cf8b656ef6726110e807c8cd525b))
* **Cantines:** nouveau champ recherche_entreprises_data (données de l'unité légale & de l'établissement via l'API Recherche Entreprises) ([#7738](https://github.com/betagouv/ma-cantine/issues/7738)) ([e4c632d](https://github.com/betagouv/ma-cantine/commit/e4c632d3bab5819850ab614663a848da69bc600e))
* **Cantines:** nouvelle commande canteen_update_recherche_entreprises_data pour remplir le champ recherche_entreprises_data (via SIRET, ou SIREN) ([#7739](https://github.com/betagouv/ma-cantine/issues/7739)) ([8492846](https://github.com/betagouv/ma-cantine/commit/84928460bf0f3d75c74fdb9be4a63eb35c6e265e))
* **Cantines:** un groupe avec des cantines rattachées ne peut pas changer de type ([#7751](https://github.com/betagouv/ma-cantine/issues/7751)) ([869935e](https://github.com/betagouv/ma-cantine/commit/869935e4ecdec349554cbedb1a3cd5ca53d105f8))
* **Diagnostics:** Imports: indique le minimum de 3 repas par an dans les schémas des bilans 2026 ([#7748](https://github.com/betagouv/ma-cantine/issues/7748)) ([59a743e](https://github.com/betagouv/ma-cantine/commit/59a743ec30232a676be6cca76d9635bfd73a18e1))
* **EventLog:** Commandes : enregistrer la sortie (output, limitée à 10 000 caractères) ([#7723](https://github.com/betagouv/ma-cantine/issues/7723)) ([bd8ddb7](https://github.com/betagouv/ma-cantine/commit/bd8ddb75fb80aeb45cc7f19974e6c3036afc082a))
* **Imports:** créé un modèle pour gérer l'affichage des pages ([#7745](https://github.com/betagouv/ma-cantine/issues/7745)) ([13e2810](https://github.com/betagouv/ma-cantine/commit/13e281045d05eb2555610129fc31919a768e2734))
* **Page établissement:** ajouter une notification quand l'établissement a été modifié ([#7753](https://github.com/betagouv/ma-cantine/issues/7753)) ([cf5f10c](https://github.com/betagouv/ma-cantine/commit/cf5f10cb0f48d9a4caafbe9b419113c8495ae57e))
* **Secteurs:** ré-organise l'affichage entre la création de cantine et l'observatoire ([#7755](https://github.com/betagouv/ma-cantine/issues/7755)) ([cbcfa2c](https://github.com/betagouv/ma-cantine/commit/cbcfa2c9facd226dbf07ad30c4ba7c14e7831697))
* **Télédéclaration:** supprime les anciennes pages ([#7127](https://github.com/betagouv/ma-cantine/issues/7127)) ([59bcb9f](https://github.com/betagouv/ma-cantine/commit/59bcb9f73fd66db2ed5b53c6bbe283c5939e24f6))
* **Utilisateurs:** commande user_update_data : enregistre par lots (bulk_update), sans passer par User.save() ([#7731](https://github.com/betagouv/ma-cantine/issues/7731)) ([dca7f11](https://github.com/betagouv/ma-cantine/commit/dca7f11198f4ef2cb18ff711070d0ed619d8e043))


### Corrections (bugs, typos...)

* **Brevo:** commande user_update_brevo_contacts : seuil de 12h (au lieu de 24h) pour ne plus sauter de nuit ([#7734](https://github.com/betagouv/ma-cantine/issues/7734)) ([48178c9](https://github.com/betagouv/ma-cantine/commit/48178c9330ad98e80c73850853cb1dc6b78906bd))
* **Cantines:** commande canteen_update_geolocation_data_using_siret : ignore les erreurs API (au lieu de réinitialiser les données géo) & met toujours à jour les champs siret_* ([#7737](https://github.com/betagouv/ma-cantine/issues/7737)) ([f0b0a18](https://github.com/betagouv/ma-cantine/commit/f0b0a18f36320ef994c2e6b945414ce79e28d45e))
* **Imports:** supprime le tracking matomo ([#7744](https://github.com/betagouv/ma-cantine/issues/7744)) ([682221c](https://github.com/betagouv/ma-cantine/commit/682221cde1706e79db855dcd2adb1fd70ccee544))
* **Télédéclaration:** ordonne les satellites du snapshot par id ([#7754](https://github.com/betagouv/ma-cantine/issues/7754)) ([cf8e492](https://github.com/betagouv/ma-cantine/commit/cf8e4923a906a8762cad8c3c82988513d5b6522f))


### Technique

* **Brevo:** commande user_update_brevo_contacts : log des compteurs corrigé (comptés avant la synchro) & itertools.batched ([#7735](https://github.com/betagouv/ma-cantine/issues/7735)) ([7d8b67a](https://github.com/betagouv/ma-cantine/commit/7d8b67ac4c7d485fdb08acbfe3240cbdfd3bc4f5))
* **Brevo:** commande user_update_brevo_contacts : met à jour brevo_last_update_date sans passer par User.save() ([#7733](https://github.com/betagouv/ma-cantine/issues/7733)) ([b0be25e](https://github.com/betagouv/ma-cantine/commit/b0be25ebcb9fc26d1c853b9f197006605a411464))
* **Cantines:** déplace la règle de suppression d'un groupe dans les validateurs ([#7752](https://github.com/betagouv/ma-cantine/issues/7752)) ([a9fe08f](https://github.com/betagouv/ma-cantine/commit/a9fe08f6be171e176e997dadc9fa41e8070e786d))
* **deps:** met à jour dbt-core (1.12.7) & pip (26.3) (vulnérabilités) ([#7726](https://github.com/betagouv/ma-cantine/issues/7726)) ([72b742c](https://github.com/betagouv/ma-cantine/commit/72b742cff10ee7010439c8f26d580d970c39892f))
* **Diagnostics:** select_related canteen dans diagnostic_fill_computed_fields ([#7750](https://github.com/betagouv/ma-cantine/issues/7750)) ([86a226c](https://github.com/betagouv/ma-cantine/commit/86a226c3b96cad46ad42440f25815ca7ed6b8900))
* **EventLog:** supprimer le modèle CommandLog (remplacé par EventLog COMMAND) ([#7724](https://github.com/betagouv/ma-cantine/issues/7724)) ([b635d96](https://github.com/betagouv/ma-cantine/commit/b635d967ba729302f257133fdc133929eca53e0a))
* **python:** passage à Python 3.12 ([#7727](https://github.com/betagouv/ma-cantine/issues/7727)) ([8abb331](https://github.com/betagouv/ma-cantine/commit/8abb3313f20cebab08c52a1984192a2369d7e4e7))
* **Utilisateurs:** commande user_update_data : supprime le prefetch inutile des cantines & diagnostics ([#7730](https://github.com/betagouv/ma-cantine/issues/7730)) ([16f8f83](https://github.com/betagouv/ma-cantine/commit/16f8f833bc6552ff4e80944d1a6574364008771d))

## [2026.64.0](https://github.com/betagouv/ma-cantine/compare/v2026.63.0...v2026.64.0) (2026-11-20)


### Nouveautés

* **Groupe:** permet de rattacher une cantine site à un groupe ([#7690](https://github.com/betagouv/ma-cantine/issues/7690)) ([0a51e4a](https://github.com/betagouv/ma-cantine/commit/0a51e4a0883c37dcd87f42bbb63ca3267de1110a))


### Améliorations

* **Admin:** Partenaires: afficher les types d'acteur (TextChoices) et leurs valeurs ([#7709](https://github.com/betagouv/ma-cantine/issues/7709)) ([93fb9ef](https://github.com/betagouv/ma-cantine/commit/93fb9eff3db179b9cb2617ae6eb719a3f0cbe832))
* **dbt:** mart_cantines, nouvelle colonne nb_gestionnaires ([#7682](https://github.com/betagouv/ma-cantine/issues/7682)) ([eb8ef19](https://github.com/betagouv/ma-cantine/commit/eb8ef198f747f70284439334eb04e7f8456a27fe))
* **dbt:** mart_cantines, nouvelle colonne nb_secteurs ([#7706](https://github.com/betagouv/ma-cantine/issues/7706)) ([7305525](https://github.com/betagouv/ma-cantine/commit/73055256d7e36479c8be7b521635e27067e0b10b))
* **dbt:** mart_imports, nouvelles colonnes fichier_nom & fichier_extension ([#7718](https://github.com/betagouv/ma-cantine/issues/7718)) ([30b71a5](https://github.com/betagouv/ma-cantine/commit/30b71a5c05ca66477f01c6f264bce083c6a793cd))
* **ETL:** ajouter les partenaires dans les exports bruts (partners_raw, sans les coordonnées de contact) ([#7711](https://github.com/betagouv/ma-cantine/issues/7711)) ([71ee40c](https://github.com/betagouv/ma-cantine/commit/71ee40cae30a57b9f7ec29beeecf273f35750fd8))
* **EventLog:** Imports : enregistrer le nom du fichier importé (succès & échec) ([#7717](https://github.com/betagouv/ma-cantine/issues/7717)) ([44cf2d0](https://github.com/betagouv/ma-cantine/commit/44cf2d031cc55c4691b2ab944d5614d7d86fc316))
* **Groupe:** le badge & le tableau de bord traitent une cantine site dans un groupe comme un satellite ([#7702](https://github.com/betagouv/ma-cantine/issues/7702)) ([20cb909](https://github.com/betagouv/ma-cantine/commit/20cb909d179102c07c74c49e536c86f77af603ef))
* **Groupe:** remplace les termes des cantines / restaurants satellites liés au groupe ([#7691](https://github.com/betagouv/ma-cantine/issues/7691)) ([bc0e9ae](https://github.com/betagouv/ma-cantine/commit/bc0e9ae836c590977c931ef3e36c0ee412335fab))
* **Groupe:** une cantine site dans un groupe a les mêmes actions & règles d'appro qu'un satellite ([#7701](https://github.com/betagouv/ma-cantine/issues/7701)) ([1068ec2](https://github.com/betagouv/ma-cantine/commit/1068ec2e19b8f7b9b3722481f149bb2f1f1be7b0))
* **Partenaires:** migrer le champ 'types' d'une relation (M2M) vers un champ liste (ArrayField) [1/2] ([#7708](https://github.com/betagouv/ma-cantine/issues/7708)) ([e71e7e7](https://github.com/betagouv/ma-cantine/commit/e71e7e7f6df57e8177e1b5e1dacf6398dacdfd41))


### Corrections (bugs, typos...)

* **Démo:** affiche plus distinctement l'environnement de démonstration ([#7707](https://github.com/betagouv/ma-cantine/issues/7707)) ([1137956](https://github.com/betagouv/ma-cantine/commit/113795678313513df3e8bf4d7e912504d75b9ff7))
* **Imports:** Cantines: bloque la modification d'une cantine si son groupe actuel a télédéclaré pendant la campagne ([#7697](https://github.com/betagouv/ma-cantine/issues/7697)) ([b5d99f7](https://github.com/betagouv/ma-cantine/commit/b5d99f7eec4175944934335d2aa6369034fb9b9e))
* **Télédéclaration:** corrige l'affichage du message pour les groupes ([#7700](https://github.com/betagouv/ma-cantine/issues/7700)) ([cae068b](https://github.com/betagouv/ma-cantine/commit/cae068bb764bd6b279445e4f89ef2ca3f21824c2))


### Technique

* **API:** Cantines: supprimer l'endpoint canteenSummaries (plus utilisé) ([#7715](https://github.com/betagouv/ma-cantine/issues/7715)) ([eeb4422](https://github.com/betagouv/ma-cantine/commit/eeb442274a54e23c91bd00fbf19873f2533613f5))
* **Groupe:** centralise dans le modèle la règle de changement de groupe pendant la campagne ([#7698](https://github.com/betagouv/ma-cantine/issues/7698)) ([4328354](https://github.com/betagouv/ma-cantine/commit/4328354fa67a5beade1d06f35c289a6f6bcdeb2d))
* **Partenaires:** filtre par type d'acteur sur les codes plutôt que les libellés ([#7721](https://github.com/betagouv/ma-cantine/issues/7721)) ([5d4361f](https://github.com/betagouv/ma-cantine/commit/5d4361fb3e7d69aba7fd6f9d10a205a19cb728aa))
* **Partenaires:** supprimer les anciens champs M2M 'types' et 'sectors_m2m' et le modèle PartnerTypeM2M [2/2] ([#7710](https://github.com/betagouv/ma-cantine/issues/7710)) ([2c8af98](https://github.com/betagouv/ma-cantine/commit/2c8af987e2d1b115f35de4f125a0d0f1bf73fcf7))
* **Secteurs:** ne plus lire l'ancien champ 'sectors_m2m' des cantines (API, pagination, affiche) ([#7714](https://github.com/betagouv/ma-cantine/issues/7714)) ([63242e9](https://github.com/betagouv/ma-cantine/commit/63242e9ba1590fc51f9a04abdf8f563c6ca97294))
* **Secteurs:** supprimer l'ancien champ M2M 'sectors_m2m' des cantines et le modèle SectorM2M ([#7716](https://github.com/betagouv/ma-cantine/issues/7716)) ([72d8829](https://github.com/betagouv/ma-cantine/commit/72d88297ef0db2efb25b62796451931610ac7dca))
* **Tests:** helpers pour figer les dates de campagne, dérivées de CAMPAIGN_DATES ([#7722](https://github.com/betagouv/ma-cantine/issues/7722)) ([06b3b9a](https://github.com/betagouv/ma-cantine/commit/06b3b9aa0ed2460ae2e1e9c639592606ad1da89e))

## [2026.63.0](https://github.com/betagouv/ma-cantine/compare/v2026.62.1...v2026.63.0) (2026-11-19)


### Nouveautés

* **Cantine:** ajoute le bouton pour se détacher d'un groupe ([#7689](https://github.com/betagouv/ma-cantine/issues/7689)) ([880a972](https://github.com/betagouv/ma-cantine/commit/880a97281ce35f2790dee801c535ae3358ecc7f7))
* **Groupe:** permet à une cantine rattachée à un groupe de se détacher ([#7687](https://github.com/betagouv/ma-cantine/issues/7687)) ([29380fd](https://github.com/betagouv/ma-cantine/commit/29380fd5a5b3b8bef566582055da22863dca9efc))


### Améliorations

* **Groupe:** permet d'utiliser une année de campagne personnalisée pour ajouter ou supprimer des satellites d'un groupe ([#7686](https://github.com/betagouv/ma-cantine/issues/7686)) ([7975c9f](https://github.com/betagouv/ma-cantine/commit/7975c9fe08d8ae68e5c53f54105102afa88b9a3a))


### Technique

* **Commandes:** logs de progression : enumerate(start=1) pour ne plus logger « 0 traités » au premier élément ([#7695](https://github.com/betagouv/ma-cantine/issues/7695)) ([23a0c7e](https://github.com/betagouv/ma-cantine/commit/23a0c7e308a5596f6ad66b540ef9c8cf9913c3f4))
* **Diagnostics:** commande diagnostic_fill_computed_fields : mode dry run par défaut (--apply), met à jour seulement les bilans modifiés ([#7692](https://github.com/betagouv/ma-cantine/issues/7692)) ([1cc252f](https://github.com/betagouv/ma-cantine/commit/1cc252f533325a84498d973d706d1753134ac644))


### Documentation

* **ADR:** achats : noms de champs en français ([#7582](https://github.com/betagouv/ma-cantine/issues/7582)) ([399d566](https://github.com/betagouv/ma-cantine/commit/399d566b642442ce01420b6447d9a46d72b5bd39))
* **ADR:** volet approvisionnement : noms de champs en français ([#7561](https://github.com/betagouv/ma-cantine/issues/7561)) ([7eee7f9](https://github.com/betagouv/ma-cantine/commit/7eee7f947426aa1cfd0f9dc0894fa1eec167d395))
* **ADR:** volets thématiques : noms de champs & valeurs de choix en français ([#7552](https://github.com/betagouv/ma-cantine/issues/7552)) ([65ff46c](https://github.com/betagouv/ma-cantine/commit/65ff46cfb5da28c12422510436bd213f010d602e))

## [2026.62.1](https://github.com/betagouv/ma-cantine/compare/v2026.62.0...v2026.62.1) (2026-11-18)


### Améliorations

* **Cantines:** nouveau champ calculé 'is_clean' ([#7391](https://github.com/betagouv/ma-cantine/issues/7391)) ([484590f](https://github.com/betagouv/ma-cantine/commit/484590fbe7b6b5fde357e9d6bb2aa9d58f7365a3))
* **Cantines:** nouvelle commande canteen_fill_computed_fields (is_filled, is_clean, is_petite_structure), remplace les commandes existantes ([#7672](https://github.com/betagouv/ma-cantine/issues/7672)) ([64a9b51](https://github.com/betagouv/ma-cantine/commit/64a9b51d5a32a0f39910b9d7ed152fb52b6839fa))
* **Diagnostics:** action « Compléter le diagnostic » si le bilan est rempli mais pas valide (is_clean) ([#7679](https://github.com/betagouv/ma-cantine/issues/7679)) ([edb529e](https://github.com/betagouv/ma-cantine/commit/edb529e5fa8a62240cd9dbecbf17466cf78e6624))
* **Diagnostics:** Groupe: nombre_repas_an facultatif (rempli seulement via API ou import), la somme des satellites est utilisée à la place ([#7662](https://github.com/betagouv/ma-cantine/issues/7662)) ([ed38271](https://github.com/betagouv/ma-cantine/commit/ed382712345f8aeee27682019482cbcbd2dee379))
* **Diagnostics:** Groupe: pré-remplit satellites_nombre_repas_an_list avec le nombre de repas par an des nouveaux satellites ([#7651](https://github.com/betagouv/ma-cantine/issues/7651)) ([6ed9ab6](https://github.com/betagouv/ma-cantine/commit/6ed9ab6e7f53d8cfcdc260d77f2cc24637511f8c))
* **Diagnostics:** Groupe: satellites_nombre_repas_an_sum devient un champ calculé (stocké) ([#7663](https://github.com/betagouv/ma-cantine/issues/7663)) ([e9bd93e](https://github.com/betagouv/ma-cantine/commit/e9bd93e3fb25f8555c5f35c2874e829ca59f9a1d))
* **Diagnostics:** Groupe: si nombre_repas_an est vide, utilise la somme des satellites pour le nombre de repas par an (et le coût repas) ([#7661](https://github.com/betagouv/ma-cantine/issues/7661)) ([ca981b2](https://github.com/betagouv/ma-cantine/commit/ca981b2e2d97f7723a4e051a4150a2fa03698e27))
* **Diagnostics:** Groupe: synchronise satellites_nombre_repas_an_list quand un satellite est rattaché, détaché ou supprimé ([#7653](https://github.com/betagouv/ma-cantine/issues/7653)) ([f01bfce](https://github.com/betagouv/ma-cantine/commit/f01bfce3651919db1f690bebc2d3a75a38e3c6be))
* **Diagnostics:** nouveau champ calculé is_clean (règles ne dépendant que du bilan) ([#7678](https://github.com/betagouv/ma-cantine/issues/7678)) ([4d46b52](https://github.com/betagouv/ma-cantine/commit/4d46b52ee66a49b28eae2c3a210d66cc3a3ea70e))
* **Groupe:** affiche les cantines rattachées au groupe en erreur ([#7680](https://github.com/betagouv/ma-cantine/issues/7680)) ([04d1d83](https://github.com/betagouv/ma-cantine/commit/04d1d831b4509b4a8fa027ab393a1f36da226bce))
* inverse l'affichage obligatoire / optionnel dans les champs de formulaires vue3 ([#7685](https://github.com/betagouv/ma-cantine/issues/7685)) ([410aa39](https://github.com/betagouv/ma-cantine/commit/410aa39ca2ea48d129aaaaaf6569cb38d472599b))
* **Télédéclaration:** centralise l'affichage des macarons et change leurs couleurs ([#7671](https://github.com/betagouv/ma-cantine/issues/7671)) ([31f3c38](https://github.com/betagouv/ma-cantine/commit/31f3c3857af2e2916126f8eba1dba92de99c45f9))
* **Télédéclaration:** Couvert Groupe: amélioration des wordings ([#7681](https://github.com/betagouv/ma-cantine/issues/7681)) ([9073883](https://github.com/betagouv/ma-cantine/commit/90738839c41b83e0cc155d17b1914d1541cc8a2d))
* **Télédéclaration:** Couverts Groupe: affiche le détail dans le justificatif et le récapitulatif ([#7675](https://github.com/betagouv/ma-cantine/issues/7675)) ([399b390](https://github.com/betagouv/ma-cantine/commit/399b3904b8d4d3c753ed97c84b1ac6ff27a76f51))
* **Télédéclaration:** différents correctifs sur la page de la télédéclaration en cours ([#7673](https://github.com/betagouv/ma-cantine/issues/7673)) ([2258cce](https://github.com/betagouv/ma-cantine/commit/2258cced4a4eb48b8bc449e155164cba02217735))
* **Télédéclaration:** Groupe: les satellites doivent aussi être valides (is_clean) pour télédéclarer ([#7677](https://github.com/betagouv/ma-cantine/issues/7677)) ([1c802a1](https://github.com/betagouv/ma-cantine/commit/1c802a130e62ddd62a5e08c16c3065ae825576fc))
* **Télédéclaration:** la cantine doit être valide (is_clean) pour télédéclarer, sinon action « Compléter les infos de la cantine » ([#7676](https://github.com/betagouv/ma-cantine/issues/7676)) ([0083dca](https://github.com/betagouv/ma-cantine/commit/0083dcaec821b65fa8bff0bedada1029308e8de7))
* **Télédéclaration:** repasse sur les textes ([#7683](https://github.com/betagouv/ma-cantine/issues/7683)) ([488361a](https://github.com/betagouv/ma-cantine/commit/488361abb7926ccbb014b6e3b68f0277554f889f))
* **Télédéclaration:** Volets thématiques: améliore les messages les textes d'information ([#7667](https://github.com/betagouv/ma-cantine/issues/7667)) ([4f21bf3](https://github.com/betagouv/ma-cantine/commit/4f21bf3f61fbfc8968d41214beb185b9375aae9e))


### Corrections (bugs, typos...)

* **Canteen:** change le libellée des petites structures ([#7668](https://github.com/betagouv/ma-cantine/issues/7668)) ([4f5a025](https://github.com/betagouv/ma-cantine/commit/4f5a02521bcbecfa5a9e55337e63e7fdeff36951))
* **Diagnostic:** corrige test is_clean ([#7684](https://github.com/betagouv/ma-cantine/issues/7684)) ([168dc80](https://github.com/betagouv/ma-cantine/commit/168dc80790a22d735ff5515e187e97e4818902c3))
* **Diagnostics:** la validation ignore les champs appro ne correspondant pas au type de bilan (sans les vider) ([#7670](https://github.com/betagouv/ma-cantine/issues/7670)) ([0191347](https://github.com/betagouv/ma-cantine/commit/0191347c53699f83b7471e38bfe1b1b532124046))


### Technique

* **Diagnostics:** validateurs : fusionne les 2 validateurs de satellites_nombre_repas_an_list (seulement pour les groupes) ([#7660](https://github.com/betagouv/ma-cantine/issues/7660)) ([52d71ba](https://github.com/betagouv/ma-cantine/commit/52d71bac9e1d41c7c9d9ef835182f9583616c524))

## [2026.62.0](https://github.com/betagouv/ma-cantine/compare/v2026.61.1...v2026.62.0) (2026-11-17)


### Nouveautés

* **API:** Bilans (v2): l'année n'est plus demandée à la création (année de la campagne en cours, comme les imports) & création uniquement pendant la campagne ([#7664](https://github.com/betagouv/ma-cantine/issues/7664)) ([61e8c4d](https://github.com/betagouv/ma-cantine/commit/61e8c4d8ef537b87adbe87d3be945087eda592eb))
* **API:** Bilans (v2): modification du bilan & de ses volets uniquement pendant la campagne, et pour le bilan de l'année de la campagne en cours ([#7665](https://github.com/betagouv/ma-cantine/issues/7665)) ([342e90a](https://github.com/betagouv/ma-cantine/commit/342e90a6f8312511358a0940b617faed84f489b9))
* **Diagnostics:** Groupe: API: endpoint pour lire le nombre de repas par an des satellites ([#7623](https://github.com/betagouv/ma-cantine/issues/7623)) ([818737d](https://github.com/betagouv/ma-cantine/commit/818737d990d0d68be5464b61f0911b8b606fcb48))
* **Diagnostics:** Groupe: API: endpoint pour modifier le nombre de repas par an d'un satellite ([#7626](https://github.com/betagouv/ma-cantine/issues/7626)) ([a2f64b3](https://github.com/betagouv/ma-cantine/commit/a2f64b323493cf4ce715f45174a0c595ff3e7be3))
* **Diagnostics:** Groupe: nouveau champ satellites_nombre_repas_an_list (nombre de repas par an de chaque satellite) ([#7621](https://github.com/betagouv/ma-cantine/issues/7621)) ([2f60cc6](https://github.com/betagouv/ma-cantine/commit/2f60cc62d72ab11edc5db462eda0fc9a11e6fc7f))
* **Télédéclaration:** Couverts Groupe: création de la page pour le router ([#7638](https://github.com/betagouv/ma-cantine/issues/7638)) ([f15a480](https://github.com/betagouv/ma-cantine/commit/f15a48018805b2d0c60f087e3786defabbda427a))
* **Télédéclaration:** Justificatif: ajoute la version 2026 ([#7634](https://github.com/betagouv/ma-cantine/issues/7634)) ([81827d9](https://github.com/betagouv/ma-cantine/commit/81827d9091fc3c936f18701bd88ca99358118384))


### Améliorations

* **dbt:** mart_petites_structures, pilotage de l'expérimentation « Petites structures » par les DRAAF ([#7652](https://github.com/betagouv/ma-cantine/issues/7652)) ([ed92f41](https://github.com/betagouv/ma-cantine/commit/ed92f41f23398f9ba674287017788410f7cf2c62))
* **Diagnostics:** Groupe: nouvelle propriété satellites_nombre_repas_an_sum (admin & API) ([#7627](https://github.com/betagouv/ma-cantine/issues/7627)) ([9f09b9c](https://github.com/betagouv/ma-cantine/commit/9f09b9ccdd514410c8b85a36232de278601be6da))
* **Diagnostics:** Groupe: satellites_nombre_repas_an_list synchronisé avec la liste des satellites à chaque sauvegarde ([#7622](https://github.com/betagouv/ma-cantine/issues/7622)) ([5fb0bab](https://github.com/betagouv/ma-cantine/commit/5fb0babc845ea0beed03106b53f97a6266f04689))
* **Diagnostics:** Groupe: validation du nombre de repas par an des satellites (obligatoire, somme égale au nombre de repas par an du groupe) ([#7629](https://github.com/betagouv/ma-cantine/issues/7629)) ([85ba9c9](https://github.com/betagouv/ma-cantine/commit/85ba9c99562773e262abf2e506bb3bb3642b87da))
* **Diagnostics:** Volet diversification: plan_diversification_en_place optionnel sous 200 repas par jour (2026) ([#7564](https://github.com/betagouv/ma-cantine/issues/7564)) ([9d6841d](https://github.com/betagouv/ma-cantine/commit/9d6841d323dba9b9c719bb6c78cbaa6b069d3acb))
* **Diagnostics:** Volet gaspillage: dons_convention optionnel sous 3000 repas par jour (2026) ([#7563](https://github.com/betagouv/ma-cantine/issues/7563)) ([1745034](https://github.com/betagouv/ma-cantine/commit/1745034ebe9cbad6ed458aec121b55cb5ad552a4))
* **Diagnostics:** Volet information: information_part_pat & information_consultation_qualite optionnels selon la cantine (PAT, secteurs) ([#7562](https://github.com/betagouv/ma-cantine/issues/7562)) ([14f4f57](https://github.com/betagouv/ma-cantine/commit/14f4f5773d37fd786c58e417f7692f725f547cd8))
* **Diagnostics:** Volet plastique: bouteilles & contenants optionnels selon les secteurs de la cantine (2026) ([#7573](https://github.com/betagouv/ma-cantine/issues/7573)) ([5aa6735](https://github.com/betagouv/ma-cantine/commit/5aa67356f418980365530150eb01ed1a5995a650))
* **Télédéclaration:** affiche le coût repas sur la page récapitulatif ([#7648](https://github.com/betagouv/ma-cantine/issues/7648)) ([7b56ec0](https://github.com/betagouv/ma-cantine/commit/7b56ec02247c8ab61d16cc4616d56f54f9e23e78))
* **Télédéclaration:** ajouter l'option non-concerné ([#7637](https://github.com/betagouv/ma-cantine/issues/7637)) ([48674a3](https://github.com/betagouv/ma-cantine/commit/48674a3ec88f2233296d2bff4761d7adfba22d31))
* **Télédéclaration:** après un enregistrement backend rafraichit totalement les informations du frontend ([#7644](https://github.com/betagouv/ma-cantine/issues/7644)) ([9f0896e](https://github.com/betagouv/ma-cantine/commit/9f0896ec445d39bc11b07c0f7367289bb8fbcb22))
* **Télédéclaration:** Couverts Groupe: affiche le nombre de repas renseigné par API ou import ([#7646](https://github.com/betagouv/ma-cantine/issues/7646)) ([95401f0](https://github.com/betagouv/ma-cantine/commit/95401f06dbe9cfe3302b99cd142162290f4c1e62))
* **Télédéclaration:** Couverts Groupe: affiche le tableau ([#7642](https://github.com/betagouv/ma-cantine/issues/7642)) ([3265ae3](https://github.com/betagouv/ma-cantine/commit/3265ae33b95a1ffd27ae53b7f800529027c7b147))
* **Télédéclaration:** Couverts Groupe: affiche les erreurs de l'étape ([#7650](https://github.com/betagouv/ma-cantine/issues/7650)) ([bd6e8f8](https://github.com/betagouv/ma-cantine/commit/bd6e8f828273dc22aaa98bd872395436a43f63dd))
* **Télédéclaration:** Couverts Groupe: enregistre le nombre de repas an d'une cantine ([#7643](https://github.com/betagouv/ma-cantine/issues/7643)) ([7f5253a](https://github.com/betagouv/ma-cantine/commit/7f5253aefa7954ef8cf612381e5368c55a043209))
* **Télédéclaration:** Couverts Groupe: enregistre les couverts des cantines dans le store ([#7641](https://github.com/betagouv/ma-cantine/issues/7641)) ([de1a176](https://github.com/betagouv/ma-cantine/commit/de1a17668d05acc72f40f893fb4ca5415f251d29))
* **Télédéclaration:** Couverts Groupe: intègre le contenu hors tableau de la page ([#7639](https://github.com/betagouv/ma-cantine/issues/7639)) ([06ac95f](https://github.com/betagouv/ma-cantine/commit/06ac95f3fad84b1abd18c742e9dc77e6228e7c96))
* **Télédéclaration:** Groupe: met à jour les pages et modale télédéclaration ([#7645](https://github.com/betagouv/ma-cantine/issues/7645)) ([c2c9bb5](https://github.com/betagouv/ma-cantine/commit/c2c9bb5f67bec2a0a68b118e5a3614cf53b2e600))
* **Télédéclaration:** homogéniése les blocs "Coût repas" et "Nombre de couverts annuels des groupes" ([#7647](https://github.com/betagouv/ma-cantine/issues/7647)) ([c4976f9](https://github.com/betagouv/ma-cantine/commit/c4976f9bc0f4388418df0184a66341c234759a45))
* **Télédéclaration:** indique non finalisé au lieu de "erreur" pour les volets thématiques ([#7620](https://github.com/betagouv/ma-cantine/issues/7620)) ([8ec6fa9](https://github.com/betagouv/ma-cantine/commit/8ec6fa9960d004202f76685f0c61bf5c517a728f))
* **Télédéclaration:** Justificatif: ajoute le champ description et OSA sur le justificatif ([#7636](https://github.com/betagouv/ma-cantine/issues/7636)) ([3b1a5c5](https://github.com/betagouv/ma-cantine/commit/3b1a5c57047d75135bdbc24fee78d45ffd43ee8f))
* **Télédéclaration:** Justificatif: ré-organise les fichiers par années ([#7633](https://github.com/betagouv/ma-cantine/issues/7633)) ([555c6ac](https://github.com/betagouv/ma-cantine/commit/555c6acd1fc5f473c9576fa83204a504ae3c0ff0))


### Corrections (bugs, typos...)

* **Télédéclaration:** Badge: corrige le badge végétarien pour 200 non inclu ([#7631](https://github.com/betagouv/ma-cantine/issues/7631)) ([2ed40a2](https://github.com/betagouv/ma-cantine/commit/2ed40a29c68fb25e09fdb5c9c7377c6a0c3778e1))
* **Télédéclaration:** diverses corrections de wordings ([#7659](https://github.com/betagouv/ma-cantine/issues/7659)) ([2b29ed3](https://github.com/betagouv/ma-cantine/commit/2b29ed3b3b3c941066a3ed8d8020e8b879c35857))
* **Télédéclaration:** recettage des liens du volet approvisionnement ([#7655](https://github.com/betagouv/ma-cantine/issues/7655)) ([c492bb5](https://github.com/betagouv/ma-cantine/commit/c492bb58491415cc00489947df9fbc8d73ccbc08))
* **Télédéclaration:** recettage fonctionnel du volet "Approvisionnement" ([#7654](https://github.com/betagouv/ma-cantine/issues/7654)) ([7171cb6](https://github.com/betagouv/ma-cantine/commit/7171cb63e70a3f8b017bff10e53ae106211f15cf))
* **Télédéclaration:** recettage première repasse sur les champs ([#7657](https://github.com/betagouv/ma-cantine/issues/7657)) ([def5d83](https://github.com/betagouv/ma-cantine/commit/def5d83028d5b5fcf2df3f2eb91d054574822733))

## [2026.61.1](https://github.com/betagouv/ma-cantine/compare/v2026.61.0...v2026.61.1) (2026-11-13)


### Améliorations

* **Cantines:** Données géo: commande pour compléter les champs géo manquants à partir du code INSEE ([#7617](https://github.com/betagouv/ma-cantine/issues/7617)) ([cbfe954](https://github.com/betagouv/ma-cantine/commit/cbfe954620cc485642dced258a6d4b8ff714bdb9))
* **dbt:** mart_spe_pilotage, origine France des viandes, source de saisie et date de mise à jour ([#7566](https://github.com/betagouv/ma-cantine/issues/7566)) ([c30097e](https://github.com/betagouv/ma-cantine/commit/c30097e769a56feba4ddcafab5af366415da8f5c))
* **Diagnostics:** Volet plastique: nouvelle question vente_emporter (L'établissement propose des repas à emporter) ([#7604](https://github.com/betagouv/ma-cantine/issues/7604)) ([2c345ef](https://github.com/betagouv/ma-cantine/commit/2c345efe020297085c9dc9688caa0d440c70f505))
* **Diagnostics:** Volets thématiques: règles de validation entre champs liés (2026) ([#7606](https://github.com/betagouv/ma-cantine/issues/7606)) ([82fcf23](https://github.com/betagouv/ma-cantine/commit/82fcf2330853655b7ebd8e3dd28b49877d1c526c))
* **Imports:** Bilans: accepter le point ou la virgule comme séparateur décimal ([#7613](https://github.com/betagouv/ma-cantine/issues/7613)) ([4296f28](https://github.com/betagouv/ma-cantine/commit/4296f282a0f251295c1d75cae06a20e59ae8f6cf))
* **Imports:** Bilans: enlever les espaces du SIRET (comme pour les autres imports) ([#7614](https://github.com/betagouv/ma-cantine/issues/7614)) ([bfb19d7](https://github.com/betagouv/ma-cantine/commit/bfb19d7c18518ce718d67e70ae00b35eecba98f1))
* **Imports:** erreurs Validata : afficher le titre de la colonne (au lieu de son nom) ([#7610](https://github.com/betagouv/ma-cantine/issues/7610)) ([04333d5](https://github.com/betagouv/ma-cantine/commit/04333d5f62adbe07d19dfe3679c4b21962e26497))
* **Imports:** SIRET : rajouter les 0 initiaux perdus dans Excel (cellule au format nombre) ([#7615](https://github.com/betagouv/ma-cantine/issues/7615)) ([a6a9fd0](https://github.com/betagouv/ma-cantine/commit/a6a9fd00f748d97595e52459ba1a0d3482f2f340))


### Corrections (bugs, typos...)

* **Cantines:** Données géo: remplir aussi les cantines SIRET créées avec un code INSEE (ou dont la commune change) ([#7603](https://github.com/betagouv/ma-cantine/issues/7603)) ([e5b4cf8](https://github.com/betagouv/ma-cantine/commit/e5b4cf868dfe71b67a3ce0c78ac927d8917d9322))
* **Imports:** Bilans: une valeur 0 n'est plus considérée comme vide (fichiers Excel) ([#7611](https://github.com/betagouv/ma-cantine/issues/7611)) ([8cd7094](https://github.com/betagouv/ma-cantine/commit/8cd7094c545c65e540d8205e3b883595fb81205b))
* **Télédéclaration:** champs.json 2025 : les champs Fermier non applicables (bilan détaillé) ne sont plus obligatoires ([#7609](https://github.com/betagouv/ma-cantine/issues/7609)) ([e95e73e](https://github.com/betagouv/ma-cantine/commit/e95e73e3fb865da61daa31d8b561d42e4e38e8c0))


### Technique

* **Diagnostics:** Validateurs: un fichier par volet (approvisionnement & volets thématiques) ([#7560](https://github.com/betagouv/ma-cantine/issues/7560)) ([d9a3290](https://github.com/betagouv/ma-cantine/commit/d9a3290ed967a7beee215efc05e64d1b18c77a16))
* **Imports:** utiliser les noms des champs de champs.json dans les messages d'erreur des imports de bilans ([#7608](https://github.com/betagouv/ma-cantine/issues/7608)) ([45d4b88](https://github.com/betagouv/ma-cantine/commit/45d4b8866fc1c11f262467493465daa23d6a43a8))

## [2026.61.0](https://github.com/betagouv/ma-cantine/compare/v2026.60.0...v2026.61.0) (2026-11-11)


### Nouveautés

* **Achats:** API: famille_produits facultatif pour les cantines « petite structure » ([#7593](https://github.com/betagouv/ma-cantine/issues/7593)) ([23aced1](https://github.com/betagouv/ma-cantine/commit/23aced14adbdd9f21861ed85a48bd3bfb3b1630c))
* **API:** Bilans: ouvre l'API v2 (bilan & volets) aux éditeurs via OAuth2 & l'ajoute à la documentation ([#7577](https://github.com/betagouv/ma-cantine/issues/7577)) ([aab9f02](https://github.com/betagouv/ma-cantine/commit/aab9f023f0c8262ed472e78cfdb0ce684e43900e))
* **Cantines:** Admin: affiche & filtre sur le champ is_petite_structure ([#7586](https://github.com/betagouv/ma-cantine/issues/7586)) ([ac57071](https://github.com/betagouv/ma-cantine/commit/ac57071e091f3fe764b52657250f899ccc8758fd))
* **Cantines:** API: expose le champ is_petite_structure (lecture seule) ([#7587](https://github.com/betagouv/ma-cantine/issues/7587)) ([895ad22](https://github.com/betagouv/ma-cantine/commit/895ad226f612f15809998f399f14f66fae828da1))
* **Cantines:** nouveau champ calculé is_petite_structure (expérimentation « Petites structures ») ([#7584](https://github.com/betagouv/ma-cantine/issues/7584)) ([2bebfe3](https://github.com/betagouv/ma-cantine/commit/2bebfe39d15bb266536adb5a1900a22b60c52abf))
* **dbt:** mart_cantines, nouvelle colonne is_petite_structure ([#7588](https://github.com/betagouv/ma-cantine/issues/7588)) ([e845e3d](https://github.com/betagouv/ma-cantine/commit/e845e3de0ee77566c9ecb2d02cc479f352159ef8))
* **Diagnostic:** ajoute le calcule des badges par années pour les volets thématiques ([#7579](https://github.com/betagouv/ma-cantine/issues/7579)) ([98e1951](https://github.com/betagouv/ma-cantine/commit/98e1951cdb48bfca2062bc3caf737a0078a684f0))


### Améliorations

* **Achats:** intégre les modifications pour les Petites Structures ([#7595](https://github.com/betagouv/ma-cantine/issues/7595)) ([53a4bfc](https://github.com/betagouv/ma-cantine/commit/53a4bfcb1efba7958aa1a9bcbd5064e86ce36715))
* **Diagnostic:** améliore le is_clean des volets thématiques  ([#7578](https://github.com/betagouv/ma-cantine/issues/7578)) ([5a00d6b](https://github.com/betagouv/ma-cantine/commit/5a00d6beae19c74f8c62f8ff34621a8df3620760))
* **Diagnostic:** corrige la propriété "est dans l'administration" pour le calcul des badges ([#7591](https://github.com/betagouv/ma-cantine/issues/7591)) ([a1c2fb6](https://github.com/betagouv/ma-cantine/commit/a1c2fb61a68c4c3abbe0e4fd699e855ea6453cda))
* **Télédéclaration:** dynamise le contenu du résumé du bilan en fonction des données du récapitulatif du bilan ([#7570](https://github.com/betagouv/ma-cantine/issues/7570)) ([99cf748](https://github.com/betagouv/ma-cantine/commit/99cf748003a5869b16f1140e1b6b430de319eec5))
* **Télédéclaration:** l'affichage de l'icone "check" valide d'un volet ou d'un group prend en compte la visite de la page ([#7571](https://github.com/betagouv/ma-cantine/issues/7571)) ([ac6565e](https://github.com/betagouv/ma-cantine/commit/ac6565ecdfcc1621ea4be6644b72375319d18233))


### Corrections (bugs, typos...)

* **API:** Bilans: les volets additionnels d'un bilan télédéclaré deviennent modifiables via l'API pendant la campagne ([#7576](https://github.com/betagouv/ma-cantine/issues/7576)) ([0a52249](https://github.com/betagouv/ma-cantine/commit/0a522499beb2953a407f5e2bf7d637cd67bee60c))
* **Imports:** Achats: corrige l'erreur lorsqu'un fournisseurs est vide ([#7594](https://github.com/betagouv/ma-cantine/issues/7594)) ([af7c299](https://github.com/betagouv/ma-cantine/commit/af7c29982163a70b4d9c50912e10ccdd5b41192a))


### Technique

* **Diagnostics:** renomme is_already_teledeclared & les constantes/fonction des volets modifiables après télédéclaration ([#7574](https://github.com/betagouv/ma-cantine/issues/7574)) ([55d66a7](https://github.com/betagouv/ma-cantine/commit/55d66a75611f33a7ee86ce06a0ad84b0fd882d17))

## [2026.60.0](https://github.com/betagouv/ma-cantine/compare/v2026.59.0...v2026.60.0) (2026-11-10)


### Nouveautés

* **Télédéclaration:** rend les icônes de la navigation dynamiques pour les volets thématiques ([#7545](https://github.com/betagouv/ma-cantine/issues/7545)) ([9d2a9b8](https://github.com/betagouv/ma-cantine/commit/9d2a9b8e406e0b8867d60fa2fe4d51a50abf81a0))


### Améliorations

* **Diagnostics:** ajoute un is_filled par volet ([#7532](https://github.com/betagouv/ma-cantine/issues/7532)) ([db0e222](https://github.com/betagouv/ma-cantine/commit/db0e222dab4490323967b06aa234014197af1f57))
* **Diagnostics:** API v2: retourne le is_filled de chaque volet dans son endpoint ([#7533](https://github.com/betagouv/ma-cantine/issues/7533)) ([663d3ef](https://github.com/betagouv/ma-cantine/commit/663d3efb179dd0e0469f1a7d01963369cc509ff1))
* **Diagnostics:** endpoint check: retourne le is_clean de chaque volet ([#7536](https://github.com/betagouv/ma-cantine/issues/7536)) ([fc02ec9](https://github.com/betagouv/ma-cantine/commit/fc02ec9b54b6fb1d896789ea73a338b6f52e79ae))
* **Diagnostics:** endpoint check: retourne le is_filled de chaque volet ([#7534](https://github.com/betagouv/ma-cantine/issues/7534)) ([6ee559d](https://github.com/betagouv/ma-cantine/commit/6ee559dcddf6407b8c803b8610e24376beff5bf6))
* **Imports:** Bilans (format 2026): enlève la colonne année_bilan (année de la campagne en cours) ([#7558](https://github.com/betagouv/ma-cantine/issues/7558)) ([a225c66](https://github.com/betagouv/ma-cantine/commit/a225c66a7231bcb8fcce1ab791e0fd1790159c8e))
* **Télédéclaration:** affiche les erreurs des volets thématiques ([#7548](https://github.com/betagouv/ma-cantine/issues/7548)) ([d21d204](https://github.com/betagouv/ma-cantine/commit/d21d20486168458b4eb6ac094f90b5b8fb501279))
* **Télédéclaration:** ajoute les validations des champs obligatoires des volets thématiques seulement au /check ([#7544](https://github.com/betagouv/ma-cantine/issues/7544)) ([0298b99](https://github.com/betagouv/ma-cantine/commit/0298b99e5273d0bafe6fe345b4cac0c753dde9c2))
* **Télédéclaration:** lancer les validateurs des volets thématiques uniquement s'ils ont déjà une valeur de renseignée ([#7549](https://github.com/betagouv/ma-cantine/issues/7549)) ([cd8c50a](https://github.com/betagouv/ma-cantine/commit/cd8c50a5fba5f3904f7e1c2a6a974fbeec6b8f2d))


### Corrections (bugs, typos...)

* **Télédéclaration:** à la réinitialisation d'un volet thématique supprime les erreurs affichées ([#7567](https://github.com/betagouv/ma-cantine/issues/7567)) ([de05ae9](https://github.com/betagouv/ma-cantine/commit/de05ae9c4227728233fcfecd5bbde9e2cc4d49cc))
* **Télédéclaration:** corrige l'utilisation du isClean général pour l'affichage des blocs et des macarons ([#7568](https://github.com/betagouv/ma-cantine/issues/7568)) ([96c42e7](https://github.com/betagouv/ma-cantine/commit/96c42e7d1bfc42740ab1419f79907f3d89aa8112))
* **Télédéclaration:** différentes améliorations après l'ajout des volets thématiques ([#7565](https://github.com/betagouv/ma-cantine/issues/7565)) ([3ad29d0](https://github.com/betagouv/ma-cantine/commit/3ad29d074fe9c62bff94e9a7b1d00bd00a2390c0))

## [2026.59.0](https://github.com/betagouv/ma-cantine/compare/v2026.58.0...v2026.59.0) (2026-11-10)


### Nouveautés

* **dbt:** mart_spe_pilotage, pilotage de la campagne de télédéclaration pour les RSPE ([#7448](https://github.com/betagouv/ma-cantine/issues/7448)) ([518eadd](https://github.com/betagouv/ma-cantine/commit/518eadd7ce1aaac3888c4b5e867f9df9bad8e1e3))
* **Diagnostics:** API v2: 1 url par volet (avec les champs actuels, aucun renommage ou ajout yet) ([#7435](https://github.com/betagouv/ma-cantine/issues/7435)) ([17fbba4](https://github.com/betagouv/ma-cantine/commit/17fbba406affebc4c9a1324f518cf10bde7b52ec))
* **Diagnostics:** API v2: la liste, la création et le détail renvoient aussi les champs de tous les volets ([#7509](https://github.com/betagouv/ma-cantine/issues/7509)) ([b39e344](https://github.com/betagouv/ma-cantine/commit/b39e3446d59676c974764eff83549822c511a829))
* **Diagnostics:** API v2: Volet approvisionnement: renvoyer le champ calculé cout_repas ([#7510](https://github.com/betagouv/ma-cantine/issues/7510)) ([e635d15](https://github.com/betagouv/ma-cantine/commit/e635d15487b9935e161e16e3a76d17874d06bae8))
* **Diagnostics:** Volet information: nouveaux champs 2026 (remplacent les anciens) ([#7520](https://github.com/betagouv/ma-cantine/issues/7520)) ([da8b94c](https://github.com/betagouv/ma-cantine/commit/da8b94ca9808396fa454df896d6ddd20ac03f66e))
* **Diagnostics:** Volet plastique: nouveaux champs 2026 (les champs identiques sont gardés) ([#7521](https://github.com/betagouv/ma-cantine/issues/7521)) ([d328aa8](https://github.com/betagouv/ma-cantine/commit/d328aa8268d134d1d297b8e7f1b89589286b6eb5))
* **Télédéclaration:** ajout du formulaire du volet information convives ([#7531](https://github.com/betagouv/ma-cantine/issues/7531)) ([9963b2e](https://github.com/betagouv/ma-cantine/commit/9963b2e7ddc368c97bb34c6d30e7f951b2785393))
* **Télédéclaration:** ajout du volet substitution plastique ([#7537](https://github.com/betagouv/ma-cantine/issues/7537)) ([d873376](https://github.com/betagouv/ma-cantine/commit/d87337649867443b3fbd2043ac148a657ee54b7b))
* **Télédéclaration:** création d'un fichier de configuration par année de TD ([#7496](https://github.com/betagouv/ma-cantine/issues/7496)) ([6571b5a](https://github.com/betagouv/ma-cantine/commit/6571b5a813e529d9de5eba8997aa02c003abe380))
* **Télédéclaration:** Gaspillage: ajouter le formulaire du volet ([#7527](https://github.com/betagouv/ma-cantine/issues/7527)) ([7d15968](https://github.com/betagouv/ma-cantine/commit/7d159681a685765d3f56f0b35d3335887eb64898))
* **Télédéclaration:** Menu végétarien: ajout du formulaire statique ([#7473](https://github.com/betagouv/ma-cantine/issues/7473)) ([11c35df](https://github.com/betagouv/ma-cantine/commit/11c35df781627fd3902a90b3bc425c1a5037d7ef))


### Améliorations

* **Diagnostics:** Admin: affiche les libellés à partir du fichier de configuration ([#7539](https://github.com/betagouv/ma-cantine/issues/7539)) ([a478e38](https://github.com/betagouv/ma-cantine/commit/a478e388814f4fa278b643f41a52c7b29d5ea5a1))
* **Diagnostics:** API: la documentation utilise les libellés les plus récents du fichier de configuration télédéclaration ([#7540](https://github.com/betagouv/ma-cantine/issues/7540)) ([016abce](https://github.com/betagouv/ma-cantine/commit/016abce404a2c906fdf43ab2e47b9e2c585a014f))
* **Imports:** Bilans: refuse le fichier entier hors de la période de la campagne ([#7557](https://github.com/betagouv/ma-cantine/issues/7557)) ([757b990](https://github.com/betagouv/ma-cantine/commit/757b99090192da7df790b8c1466088e9d1995035))
* **Télédéclaration:** ajoute l'ordre des champs dans le fichier de configuration ([#7526](https://github.com/betagouv/ma-cantine/issues/7526)) ([f915540](https://github.com/betagouv/ma-cantine/commit/f91554047a9033a79cc36b7d63078f03c645ac5c))
* **Télédéclaration:** améliorations diverses sur les étapes du tunnel ([#7538](https://github.com/betagouv/ma-cantine/issues/7538)) ([015eaf1](https://github.com/betagouv/ma-cantine/commit/015eaf1666884eca52e1ff1388c5c7ef7298d57e))
* **Télédéclaration:** Backend: utilise le fichier de configuration pour les champs de TD par année  ([#7499](https://github.com/betagouv/ma-cantine/issues/7499)) ([4720fb5](https://github.com/betagouv/ma-cantine/commit/4720fb5713badc1b1cc91f1ff16df7177adfc269))
* **Télédéclaration:** change la navigation pour les volets thématiques ([#7543](https://github.com/betagouv/ma-cantine/issues/7543)) ([cef7660](https://github.com/betagouv/ma-cantine/commit/cef76601513bfa51c0603f670e8d91fd5baa2850))
* **Télédéclaration:** Frontend: utilise le fichier de configuration commun ([#7508](https://github.com/betagouv/ma-cantine/issues/7508)) ([8dd178c](https://github.com/betagouv/ma-cantine/commit/8dd178c2643b2d31653ee0085bb65557f3bb1f5f))
* **Télédéclaration:** Imports: utilise le fichier de configuration télédéclaration pour générer les schémas ([#7497](https://github.com/betagouv/ma-cantine/issues/7497)) ([d75eaf2](https://github.com/betagouv/ma-cantine/commit/d75eaf2ea877b9cc8996812ec8279aff135f6460))
* **Télédéclaration:** Menu végétarien: enregistre la visite de la page dans le tunnel ([#7491](https://github.com/betagouv/ma-cantine/issues/7491)) ([bd65d24](https://github.com/betagouv/ma-cantine/commit/bd65d242e8d236390dc4675b340a076661646d70))
* **Télédéclaration:** Menu végétarien: enregistre les informations saisies ([#7474](https://github.com/betagouv/ma-cantine/issues/7474)) ([a038f93](https://github.com/betagouv/ma-cantine/commit/a038f93b746f8ff0981f3b16b3321c91a1ccabd1))
* **Télédéclaration:** nettoyage des noms de champs ([#7524](https://github.com/betagouv/ma-cantine/issues/7524)) ([461280d](https://github.com/betagouv/ma-cantine/commit/461280d28751b83b716ff6d919904e182cfa899b))
* **Télédéclarations:** améliorations diverses pour les volets thématiques ([#7528](https://github.com/betagouv/ma-cantine/issues/7528)) ([ced5136](https://github.com/betagouv/ma-cantine/commit/ced5136c4201a2a57f023b0df42c755c1f45c3ab))
* **Télédéclaration:** utilise l'api V2 pour récupérer les diagnostics ([#7515](https://github.com/betagouv/ma-cantine/issues/7515)) ([33289e6](https://github.com/betagouv/ma-cantine/commit/33289e65470504d1c9bc4ba1b56bf21d0e242b3c))


### Corrections (bugs, typos...)

* **dbt:** mart_api_bilans_crees compte aussi les bilans API sans logiciel connu ([#7441](https://github.com/betagouv/ma-cantine/issues/7441)) ([d0ca770](https://github.com/betagouv/ma-cantine/commit/d0ca770b1a81417cc688b0dfba345917be36ac32))


### Technique

* **deps:** met à jour authlib (1.9.5) & les dépendances transitives vulnérables (filelock, joserfc, jwcrypto, msgpack, oauthlib, pypdf) ([#7546](https://github.com/betagouv/ma-cantine/issues/7546)) ([c0c70fe](https://github.com/betagouv/ma-cantine/commit/c0c70fe81ab0beee2b60035c8f73607edbba0d49))
* **Diagnostics:** corrige les tests des libellés suite à l'ajout du libellé 2026 de plan_gaspillage_en_place ([#7547](https://github.com/betagouv/ma-cantine/issues/7547)) ([ff0c8cd](https://github.com/betagouv/ma-cantine/commit/ff0c8cda6f2f75d4d15b792aaed8c13a88adde1c))
* **Diagnostics:** validation de l'année: utilise l'année de la campagne en cours (TELEDECLARATION_YEAR_OVERRIDE) au lieu de la date du jour ([#7554](https://github.com/betagouv/ma-cantine/issues/7554)) ([ffdfab0](https://github.com/betagouv/ma-cantine/commit/ffdfab0134dbdcadd2d26a7814f86f0b12c83f00))
* **Diagnostics:** Volet diversification: noms de champs & valeurs de choix en français (v1 garde les noms & valeurs anglais pour le tunnel Vue 2) ([#7447](https://github.com/betagouv/ma-cantine/issues/7447)) ([0e159e1](https://github.com/betagouv/ma-cantine/commit/0e159e1aee1e09dbe6deb085d37a34a811860566))
* **Diagnostics:** Volet gaspillage: noms de champs & valeurs de choix en français, champs dechets_* limités à 2023 (v1 garde les noms & valeurs anglais pour le tunnel Vue 2) ([#7449](https://github.com/betagouv/ma-cantine/issues/7449)) ([82018d1](https://github.com/betagouv/ma-cantine/commit/82018d151da31218e2bed6b6afb95894ac62196b))
* **Diagnostics:** Volet information: noms de champs & valeurs de choix en français (v1 garde les noms & valeurs anglais pour le tunnel Vue 2) ([#7513](https://github.com/betagouv/ma-cantine/issues/7513)) ([690e561](https://github.com/betagouv/ma-cantine/commit/690e561f68f5deb0d4042715fd2e04f11c46cac0))
* **Diagnostics:** Volet plastique: noms de champs en français (v1 garde les noms anglais pour le tunnel Vue 2) ([#7514](https://github.com/betagouv/ma-cantine/issues/7514)) ([2983fd7](https://github.com/betagouv/ma-cantine/commit/2983fd74ab58f7cb14e38ad7ae3f757416a2de54))
* **Télédéclaration:** extrait get_current_campaign_year (année de la campagne en cours) ([#7555](https://github.com/betagouv/ma-cantine/issues/7555)) ([275ffdd](https://github.com/betagouv/ma-cantine/commit/275ffdd56c0bc0acbd7c33c466c76933507781e0))

## [2026.58.0](https://github.com/betagouv/ma-cantine/compare/v2026.57.1...v2026.58.0) (2026-11-04)


### Nouveautés

* **Import:** Bilans: ajoute les pages (cachées) des imports 2026 ([#7489](https://github.com/betagouv/ma-cantine/issues/7489)) ([d32ebf3](https://github.com/betagouv/ma-cantine/commit/d32ebf3d5db2901435411b214e59b8ed38cb2e49))
* **Imports:** Bilans détaillés: nouvel import par ID (format 2026 uniquement) ([#7493](https://github.com/betagouv/ma-cantine/issues/7493)) ([8d8a35b](https://github.com/betagouv/ma-cantine/commit/8d8a35ba1fcd7db46961bd9270db1d2267cd5c3b))
* **Imports:** Bilans détaillés: nouvelle page d'import par ID (format 2026) ([#7494](https://github.com/betagouv/ma-cantine/issues/7494)) ([ea9b174](https://github.com/betagouv/ma-cantine/commit/ea9b174cd12f55e5e236fec692ffa6fe40963935))
* **Imports:** Bilans: n'autoriser l'import que pendant la campagne de l'année du bilan (télédéclaration ou correction) ([#7472](https://github.com/betagouv/ma-cantine/issues/7472)) ([76cc306](https://github.com/betagouv/ma-cantine/commit/76cc306f3f490a076d2219e407832e0171900ed7))
* **Imports:** Bilans: nouveau paramètre schema_version (2025 par défaut, ou 2026) pour choisir le format du fichier ([#7471](https://github.com/betagouv/ma-cantine/issues/7471)) ([1fa6af8](https://github.com/betagouv/ma-cantine/commit/1fa6af849eb4b788b406a97f18ffae3737658540))
* **Imports:** Bilans: nouveau schéma détaillé 2026 ([#7469](https://github.com/betagouv/ma-cantine/issues/7469)) ([96f2b53](https://github.com/betagouv/ma-cantine/commit/96f2b535fc438169a6f5c4d2afefd66d8c4644cc))
* **Imports:** Bilans: nouveaux schémas simple 2026 (par SIRET & par ID) ([#7467](https://github.com/betagouv/ma-cantine/issues/7467)) ([52b2c7a](https://github.com/betagouv/ma-cantine/commit/52b2c7adc9f8c8895a7d0f3c8dc16d49f3403a00))


### Améliorations

* **Diagnostics:** ajoute DirtyFieldsMixin & la propriété is_already_teledeclared ([#7503](https://github.com/betagouv/ma-cantine/issues/7503)) ([d133b77](https://github.com/betagouv/ma-cantine/commit/d133b77e5aa292b1af74d8aa20f038aedc0d027e))
* **Diagnostics:** bilan télédéclaré: les volets additionnels deviennent modifiables même si les appro sont télédéclarés (uniquement pendant la campagne) ([#7506](https://github.com/betagouv/ma-cantine/issues/7506)) ([415eab9](https://github.com/betagouv/ma-cantine/commit/415eab923716f4b755d8dcb2a99db4cfc3352394))
* **Diagnostics:** ne plus recalculer les champs calculés d'un bilan déjà télédéclaré (figés à la télédéclaration) ([#7502](https://github.com/betagouv/ma-cantine/issues/7502)) ([4bfbea9](https://github.com/betagouv/ma-cantine/commit/4bfbea9c2eb8016bb620a682ce521726cf2741a4))
* **Imports:** Bilans: ignorer les erreurs de validation sur les champs absents du fichier (ex : nombre_repas_an pour les bilans 2026 au format 2025) ([#7466](https://github.com/betagouv/ma-cantine/issues/7466)) ([cb9e2e9](https://github.com/betagouv/ma-cantine/commit/cb9e2e9b264c7e686e42df42e852659330806274))
* **Imports:** Bilans: permet d'accéder aux pages d'imports bilans uniquement quand la campagne est ouverte ([#7490](https://github.com/betagouv/ma-cantine/issues/7490)) ([50de579](https://github.com/betagouv/ma-cantine/commit/50de57954843b89ec05d9ca8fdaca1de7790885f))
* **Page établissement:** améliore la visibilité du groupe rattaché et les informations modifiables ou non ([#7522](https://github.com/betagouv/ma-cantine/issues/7522)) ([f442aab](https://github.com/betagouv/ma-cantine/commit/f442aaba3cab9d3dcb66873e9e16109f892f3bd3))
* **Télédéclaration:** ré-organise le fichier de configuration frontend ([#7468](https://github.com/betagouv/ma-cantine/issues/7468)) ([69b5d89](https://github.com/betagouv/ma-cantine/commit/69b5d8986bc1eabc6abc792f4f6db6e76221aee3))


### Technique

* **deps:** bump @intlify/shared and vue-i18n in /2024-frontend ([#7516](https://github.com/betagouv/ma-cantine/issues/7516)) ([7efc120](https://github.com/betagouv/ma-cantine/commit/7efc12086cadb8ef9b3904e0f665588f7461d001))
* **Diagnostics:** ajoute le paramètre skip_validations à save() (utilisé dans les scripts sur les bilans télédéclarés) ([#7500](https://github.com/betagouv/ma-cantine/issues/7500)) ([f84fbbf](https://github.com/betagouv/ma-cantine/commit/f84fbbff1a65a656d6fd20adde16d908faf97f13))
* **Diagnostics:** champs tunnel_*: TUNNEL_PROGRESS_FIELD_BY_VOLET & get_tunnel_progress_field(volet) dans le registre des champs ([#7507](https://github.com/betagouv/ma-cantine/issues/7507)) ([e055e8a](https://github.com/betagouv/ma-cantine/commit/e055e8abb79ec9f938c4863992ab270061d01c2c))
* **Diagnostics:** extraire le calcul des champs calculés de save() dans populate_computed_fields() ([#7501](https://github.com/betagouv/ma-cantine/issues/7501)) ([5ffce19](https://github.com/betagouv/ma-cantine/commit/5ffce1958e933b7e9e1a1810054217905fdf97b6))
* **Diagnostics:** factories & commande diagnostic_fill_computed_fields: sauvegarder avec skip_validations=True ([#7505](https://github.com/betagouv/ma-cantine/issues/7505)) ([d4359ee](https://github.com/betagouv/ma-cantine/commit/d4359ee3d2e42dd2d09edf78eb2a4e1db3d781e6))
* **Imports:** Bilans détaillés: renomme les schémas existants (préparer l'arrivée de l'import par id) ([#7492](https://github.com/betagouv/ma-cantine/issues/7492)) ([433aff8](https://github.com/betagouv/ma-cantine/commit/433aff85eb4004cbf4bd2bf4d28479d6bce76bec))
* **Imports:** extraire la classe BaseDiagnosticsImportView dans imports/views/diagnostic_base.py (comme pour les achats) ([#7464](https://github.com/betagouv/ma-cantine/issues/7464)) ([6db73ce](https://github.com/betagouv/ma-cantine/commit/6db73ceb461740e2196adc21e8584e687bce5d7c))

## [2026.57.1](https://github.com/betagouv/ma-cantine/compare/v2026.57.0...v2026.57.1) (2026-10-29)


### Corrections (bugs, typos...)

* **CI:** ajout d'un timeout plus court (15 minutes) sur les jobs backend, frontend et dbt ([#7429](https://github.com/betagouv/ma-cantine/issues/7429)) ([2430cd1](https://github.com/betagouv/ma-cantine/commit/2430cd117d46f9af6a24110a2ca40fb86df680c7))
* **deps:** resynchroniser requirements.txt avec uv.lock (yarl 1.25.1 pour aiohttp 3.14.4) ([#7460](https://github.com/betagouv/ma-cantine/issues/7460)) ([7fbc760](https://github.com/betagouv/ma-cantine/commit/7fbc76095689a8b11d2ab585a319b823cf360e32))
* **Ressources:** Actions: empêcher la modification d'une action d'une autre cantine ([#7439](https://github.com/betagouv/ma-cantine/issues/7439)) ([68afb38](https://github.com/betagouv/ma-cantine/commit/68afb38ad1d3e5f8b7a05f5253f9a1a3de6745f5))


### Technique

* **Achats:** petit ménage dans les tests ([#6894](https://github.com/betagouv/ma-cantine/issues/6894)) ([f4e2151](https://github.com/betagouv/ma-cantine/commit/f4e215137230c162d86824b47a82082a0df916ab))
* **deps:** bump aiohttp from 3.14.3 to 3.14.4 ([#7376](https://github.com/betagouv/ma-cantine/issues/7376)) ([a9b6c6c](https://github.com/betagouv/ma-cantine/commit/a9b6c6c488df800a7af60d582efcf9fb2503bb33))
* **deps:** bump multidict from 6.7.1 to 6.9.1 ([#7308](https://github.com/betagouv/ma-cantine/issues/7308)) ([ffa6f34](https://github.com/betagouv/ma-cantine/commit/ffa6f3415ff2fc374aec7d4bdbccd380a110a619))
* **deps:** bump opentelemetry-api from 1.44.0 to 1.45.1 ([#7408](https://github.com/betagouv/ma-cantine/issues/7408)) ([47b4ed0](https://github.com/betagouv/ma-cantine/commit/47b4ed0f6de8bd4eb551ce5be21e8179c37a3b6a))
* **deps:** vérifier que requirements.txt et uv.lock sont synchronisés ([#7461](https://github.com/betagouv/ma-cantine/issues/7461)) ([f71c29e](https://github.com/betagouv/ma-cantine/commit/f71c29ed709b5d2b5fad718c5612a742a7626fed))
* **Diagnostics:** dériver les listes de champs des volets depuis TELEDECLARATION_FIELDS (helper get_teledeclaration_fields_all_years) ([#7434](https://github.com/betagouv/ma-cantine/issues/7434)) ([39020b8](https://github.com/betagouv/ma-cantine/commit/39020b85799d11831fe27016be24d84581ec8972))
* **Diagnostics:** Modèle: découper les champs par volet dans des mixins abstraits (fichiers diagnostic_volet_*) ([#7442](https://github.com/betagouv/ma-cantine/issues/7442)) ([d2e22c0](https://github.com/betagouv/ma-cantine/commit/d2e22c0378d72f22710a8964664c522ca5c247b3))
* **Diagnostics:** Modèle: déplacer les constantes des volets & les champs calculés appro (agg, pourcentage) dans les mixins ([#7443](https://github.com/betagouv/ma-cantine/issues/7443)) ([021dc81](https://github.com/betagouv/ma-cantine/commit/021dc81a8e7b1dbedc60aa7df423db51d911d0e5))
* **Diagnostics:** Modèle: déplacer les méthodes appro (populate_*, sommes, pourcentages) dans le mixin approvisionnement ([#7444](https://github.com/betagouv/ma-cantine/issues/7444)) ([3681839](https://github.com/betagouv/ma-cantine/commit/36818395550b22e77e5e61dc49840d81e4b801ab))
* **Imports:** déplacer ImportType dans imports/models/importtype.py ([#7459](https://github.com/betagouv/ma-cantine/issues/7459)) ([eac484f](https://github.com/betagouv/ma-cantine/commit/eac484f5a1028b6fb15b8da1959aa26c32d1edfe))
* **Imports:** déplacer le code des imports dans une app dédiée 'imports' ([#7450](https://github.com/betagouv/ma-cantine/issues/7450)) ([a4a418b](https://github.com/betagouv/ma-cantine/commit/a4a418b31fea3c4ba6149af1b4e1b08947ef3f3c))
* **Imports:** lire les valeurs des lignes par nom de colonne (et non plus par position) ([#7453](https://github.com/betagouv/ma-cantine/issues/7453)) ([1be3793](https://github.com/betagouv/ma-cantine/commit/1be37938f0a3ff7d2537d577b2966c004596a669))
* **Imports:** nouvelle classe ImportSchema pour décrire le schéma de chaque import (aucun changement de comportement) ([#7451](https://github.com/betagouv/ma-cantine/issues/7451)) ([c62098c](https://github.com/betagouv/ma-cantine/commit/c62098ced3a939b78d35159f0c68f56c80e11fcc))
* **Migrations:** régénérer les 2 squash en 'CreateModel' (965 → 41 opérations) ([#7431](https://github.com/betagouv/ma-cantine/issues/7431)) ([ef27e0b](https://github.com/betagouv/ma-cantine/commit/ef27e0b3361eb1d4ffe5cc09d5da2d67c2930504))
* **Télédéclaration:** Champs: ajout des volets gaspillage, diversification, plastique & information dans TELEDECLARATION_FIELDS ([#7433](https://github.com/betagouv/ma-cantine/issues/7433)) ([a299ce7](https://github.com/betagouv/ma-cantine/commit/a299ce75783422b760387729cb5fce0972721fe3))
* **Télédéclaration:** Champs: ajout du niveau 'APPROVISIONNEMENT' dans TELEDECLARATION_FIELDS ([#7432](https://github.com/betagouv/ma-cantine/issues/7432)) ([50a946e](https://github.com/betagouv/ma-cantine/commit/50a946eb94a53911545a89a47ee4109f742663e9))
* **Télédéclaration:** Champs: compléter fields_added & fields_removed (dont vegetarian_menu_type en 2024), regrouper les champs legacy & non applicables du modèle ([#7440](https://github.com/betagouv/ma-cantine/issues/7440)) ([da7ec1d](https://github.com/betagouv/ma-cantine/commit/da7ec1da3efd067c82e1cb18d660f41d626a4b57))
* **Télédéclaration:** Champs: nouveau helper get_teledeclaration_fields_all_volets (tous les champs d'une année) ([#7437](https://github.com/betagouv/ma-cantine/issues/7437)) ([6ddd94c](https://github.com/betagouv/ma-cantine/commit/6ddd94cd2524df0495ee2aa52d42b1e95c59bcf5))

## [2026.57.0](https://github.com/betagouv/ma-cantine/compare/v2026.56.1...v2026.57.0) (2026-10-26)


### Nouveautés

* **dbt:** marts API et imports à partir d'EventLog  ([#7383](https://github.com/betagouv/ma-cantine/issues/7383)) ([486efa8](https://github.com/betagouv/ma-cantine/commit/486efa844a46b0757cc5052c2de40d91eb74bb0c))
* **dbt:** stg_event_logs: catégorie COMMAND et colonne command_trigger ([#7425](https://github.com/betagouv/ma-cantine/issues/7425)) ([540fcf8](https://github.com/betagouv/ma-cantine/commit/540fcf8faf9aaa761bbccad6f0fc154ece25ce66))
* **EventLog:** MaCantineBaseCommand: créer un EventLog à chaque exécution ([#7422](https://github.com/betagouv/ma-cantine/issues/7422)) ([751a5b5](https://github.com/betagouv/ma-cantine/commit/751a5b591aec7a6cd8374b1aa238d9072d51c801))
* **EventLog:** MaCantineBaseCommand: option --trigger (cron ou manual) ([#7423](https://github.com/betagouv/ma-cantine/issues/7423)) ([bf0b237](https://github.com/betagouv/ma-cantine/commit/bf0b2379cb126aec47ca1847d0838ba3eba59877))
* **EventLog:** migration de données: copier les CommandLog existants dans EventLog ([#7424](https://github.com/betagouv/ma-cantine/issues/7424)) ([85f0e9c](https://github.com/betagouv/ma-cantine/commit/85f0e9c85fda7e253ff81dd4235aaab799bf48f6))
* **EventLog:** nouvelle catégorie COMMAND ([#7421](https://github.com/betagouv/ma-cantine/issues/7421)) ([baba121](https://github.com/betagouv/ma-cantine/commit/baba121445f052050760a702a30154349d51aa94))


### Corrections (bugs, typos...)

* **Cantines:** affichage des informations: ne plus interpréter les valeurs comme du HTML (éviter une attaque stored-XSS) ([#7398](https://github.com/betagouv/ma-cantine/issues/7398)) ([36b9132](https://github.com/betagouv/ma-cantine/commit/36b9132b36200a0524f873d60b2cd63427e32849))
* **Télédéclaration:** divers correctifs ([#7411](https://github.com/betagouv/ma-cantine/issues/7411)) ([3c69568](https://github.com/betagouv/ma-cantine/commit/3c6956828cbc58545ec0d8ad5220f42378c4b512))


### Technique

* ajout du SECURITY.md ([#7413](https://github.com/betagouv/ma-cantine/issues/7413)) ([a447762](https://github.com/betagouv/ma-cantine/commit/a447762bca2b0f37ad16d31356e83913725da105))
* **CI:** release-please: màj de la GitHub Action (v5) ([#7427](https://github.com/betagouv/ma-cantine/issues/7427)) ([3f63738](https://github.com/betagouv/ma-cantine/commit/3f63738807924aadca720a1561f5759e7cb57185))
* **deps-dev:** bump vite from 8.3.2 to 8.3.5 in /2024-frontend ([#7386](https://github.com/betagouv/ma-cantine/issues/7386)) ([f092d75](https://github.com/betagouv/ma-cantine/commit/f092d750f5f5ac5e8d5ee1203c3a93cd9221b1c7))
* **deps:** bump djangorestframework from 3.18.1 to 3.18.2 ([#7410](https://github.com/betagouv/ma-cantine/issues/7410)) ([7f12b38](https://github.com/betagouv/ma-cantine/commit/7f12b3819355bb3f9e707a12e7d39286405f9bca))
* **deps:** màj de sécurité de pillow (13.0.0), pillow-heif, pypdf et virtualenv ([#7428](https://github.com/betagouv/ma-cantine/issues/7428)) ([a41eea1](https://github.com/betagouv/ma-cantine/commit/a41eea131a77748f78507f2173325e12c7145545))
* **Tâches asynchrones:** commande export_dataset autonome ([#7419](https://github.com/betagouv/ma-cantine/issues/7419)) ([8bcc57c](https://github.com/betagouv/ma-cantine/commit/8bcc57c2b87d573b4e79d2667830e02b6dbe596d))
* **Tâches asynchrones:** nouvelle commande dbt_run ([#7417](https://github.com/betagouv/ma-cantine/issues/7417)) ([0534ce7](https://github.com/betagouv/ma-cantine/commit/0534ce74ffccc3b40779eed432470699f0161b5a))
* **Tâches asynchrones:** nouvelle commande history_delete_old_records ([#7418](https://github.com/betagouv/ma-cantine/issues/7418)) ([437c422](https://github.com/betagouv/ma-cantine/commit/437c42288ec7ee363419fab5d5ecb289d63b7fee))
* **Tâches asynchrones:** nouvelle commande user_update_brevo_contacts ([#7416](https://github.com/betagouv/ma-cantine/issues/7416)) ([3e4c583](https://github.com/betagouv/ma-cantine/commit/3e4c5839afe7283d2875aef8ea9b8296b1b97e29))
* **Tâches asynchrones:** nouvelle commande user_update_data ([#7415](https://github.com/betagouv/ma-cantine/issues/7415)) ([99e7485](https://github.com/betagouv/ma-cantine/commit/99e748535db20a1200cf0b537df98026a26227c4))

## [2026.56.1](https://github.com/betagouv/ma-cantine/compare/v2026.56.0...v2026.56.1) (2026-10-22)


### Corrections (bugs, typos...)

* **Admin:** Achats & Erreurs d'import: généraliser l'usage de format_html (éviter une attaque stored-XSS) ([#7396](https://github.com/betagouv/ma-cantine/issues/7396)) ([319fdb7](https://github.com/betagouv/ma-cantine/commit/319fdb7496dfdc8008028e7ce1e3b1ca3c266499))
* **CI:** dbt: fixer la version de Python à 3.11 (comme pour le backend) ([#7404](https://github.com/betagouv/ma-cantine/issues/7404)) ([6c7112e](https://github.com/betagouv/ma-cantine/commit/6c7112ef8f21042c2a398694df953efdd08b7388))
* **Diagnostics:** `definition_local_km` obligatoire si `definition_local` est 'KM' ([#7400](https://github.com/betagouv/ma-cantine/issues/7400)) ([e06a246](https://github.com/betagouv/ma-cantine/commit/e06a246e811cf64490e9162cc39f7b8b6304db07))
* **Diagnostics:** `nombre_repas_an` n'est plus signalé 2 fois comme obligatoire ([#7401](https://github.com/betagouv/ma-cantine/issues/7401)) ([8ebd65b](https://github.com/betagouv/ma-cantine/commit/8ebd65ba7ee25b8c024cf774554efecf2eb485bf))
* **EventLog:** migration des données: cantines et bilans: créations depuis l'historique (trace OAuth2), sans les bilans générés depuis un groupe ([#7388](https://github.com/betagouv/ma-cantine/issues/7388)) ([144a793](https://github.com/betagouv/ma-cantine/commit/144a793703ccc4dc1879aa02d4267865819c97d2))
* **EventLog:** migration des données: ne garder en API que les requêtes avec une trace OAuth2 (creation_source=API seul ne suffit pas) ([#7387](https://github.com/betagouv/ma-cantine/issues/7387)) ([8183adf](https://github.com/betagouv/ma-cantine/commit/8183adf25a6ae2f6b14520f1c35b0d966ce1433b))
* **Partenaires:** API: échapper la description longue envoyée par le formulaire public (éviter une attaque stored-XSS) ([#7397](https://github.com/betagouv/ma-cantine/issues/7397)) ([e147dd7](https://github.com/betagouv/ma-cantine/commit/e147dd7ffb06114d7e4b4cdc38d6283e98a9e766))
* **Sécurité:** corrige une faille de contournement d'authentification via le renvoi d'email de confirmation ([#7393](https://github.com/betagouv/ma-cantine/issues/7393)) ([14f15ef](https://github.com/betagouv/ma-cantine/commit/14f15ef91e5ec5bd3fb980bee634f2757bfc140f))
* **Sécurité:** le renvoi d'email de confirmation ne révèle plus si un email est inscrit ou déjà confirmé ([#7395](https://github.com/betagouv/ma-cantine/issues/7395)) ([41b154f](https://github.com/betagouv/ma-cantine/commit/41b154f9496f17bafb402e011e9bfeb89193f592))


### Technique

* **deps:** màj de certifi ([#7403](https://github.com/betagouv/ma-cantine/issues/7403)) ([0420ed1](https://github.com/betagouv/ma-cantine/commit/0420ed1c27fe4b2da53e29270bf4fe145598ad87))
* **deps:** màj de django (5.2.18) ([#7407](https://github.com/betagouv/ma-cantine/issues/7407)) ([6c068a4](https://github.com/betagouv/ma-cantine/commit/6c068a4704ebd6b06466ed1469c8f4b96afada17))
* **Migrations:** squash des migrations 0001→0250 et archivage des fichiers remplacés ([#7402](https://github.com/betagouv/ma-cantine/issues/7402)) ([6d0b42c](https://github.com/betagouv/ma-cantine/commit/6d0b42c8e567b1a895e320bd26bd35d542d4a112))
* **Utilisateurs:** couvre les cas d'erreur de connexion, inscription et activation de compte ([#7392](https://github.com/betagouv/ma-cantine/issues/7392)) ([ac908bf](https://github.com/betagouv/ma-cantine/commit/ac908bf053d5274eafd54eb02f2bdfda2bbe2cf3))

## [2026.56.0](https://github.com/betagouv/ma-cantine/compare/v2026.55.0...v2026.56.0) (2026-10-20)


### Nouveautés

* **Graphique:** nouveau graphique des approvisionnements EGalim ([#7361](https://github.com/betagouv/ma-cantine/issues/7361)) ([ee61753](https://github.com/betagouv/ma-cantine/commit/ee61753124ae3eefd8a1b24f87346486927e437c))
* **Télédéclaration:** ajoute le bouton de remplissage rapide de l'OSA sur le champs ([#7377](https://github.com/betagouv/ma-cantine/issues/7377)) ([75c1e3b](https://github.com/betagouv/ma-cantine/commit/75c1e3b79d5aef877774576b4074583e3f97c9e0))
* **Télédéclaration:** ajoute le remplissage automatique depuis le mode de saisie ([#7384](https://github.com/betagouv/ma-cantine/issues/7384)) ([b5f6794](https://github.com/betagouv/ma-cantine/commit/b5f6794174ab77af2f4c610d2d31e9127274bde0))
* **Utilisateurs:** supprimer le champ "compte élu" ([#7366](https://github.com/betagouv/ma-cantine/issues/7366)) ([4d180cc](https://github.com/betagouv/ma-cantine/commit/4d180cc4b75a6b5ec3019586be5b67ee91034127))
* **Utilisateurs:** supprimer le champ "username" ([#7228](https://github.com/betagouv/ma-cantine/issues/7228)) ([636848f](https://github.com/betagouv/ma-cantine/commit/636848f580600412fbf52482e40447fa18ad037d))


### Améliorations

* **Diagnostics:** champs calculés `pourcentage_` supplémentaires (par origine, circuit_court & local) (total et par famille) ([#7364](https://github.com/betagouv/ma-cantine/issues/7364)) ([fa02828](https://github.com/betagouv/ma-cantine/commit/fa028283fe1dd49c0202220158bab2e5e897c269))
* **Diagnostics:** compute_percentage: renvoyer 0 si le numérateur et le dénominateur sont à 0 ([#7373](https://github.com/betagouv/ma-cantine/issues/7373)) ([5085f12](https://github.com/betagouv/ma-cantine/commit/5085f121eb10302f53db6022c835c77b84dc5e4d))
* **Formulaire Connexion:** ajoute autocomplete='email' (pour aider au pré-remplissage des navigateurs) ([#7371](https://github.com/betagouv/ma-cantine/issues/7371)) ([abdb917](https://github.com/betagouv/ma-cantine/commit/abdb917dc178103111467445f240da769b4a388a))
* **Navigation:** réorganise le menu principal pour valoriser l'outil de suivi anti-gaspi ([#7367](https://github.com/betagouv/ma-cantine/issues/7367)) ([857d580](https://github.com/betagouv/ma-cantine/commit/857d580404f56cc5f9144b22ec6c0b2d2c42a1b1))
* **Télédéclaration:** ajoute les chiffres récapitulatif des volets non EGalim des approvisionnements ([#7369](https://github.com/betagouv/ma-cantine/issues/7369)) ([03f0348](https://github.com/betagouv/ma-cantine/commit/03f0348a3137e0c1c212b219fbb293339e9d7093))
* **Télédéclarations:** au moment de télédéclarer, vider les champs non concernés par le type de bilan choisi ([#7165](https://github.com/betagouv/ma-cantine/issues/7165)) ([291614b](https://github.com/betagouv/ma-cantine/commit/291614bcdb340501a56455c3eb4979eaafaf65f6))


### Corrections (bugs, typos...)

* **Diagnostics:** valeur_famille obligatoire si au moins un valeur_famille_label est rempli (TD 2026) (v2 : 0 compte comme rempli) ([#7374](https://github.com/betagouv/ma-cantine/issues/7374)) ([79d2d19](https://github.com/betagouv/ma-cantine/commit/79d2d19e04b878c9735201ddd6e812d8e58cd6b5))
* **Formulaire Contact:** réorganise un peu les champs suite à la suppression du champ "username" ([#7370](https://github.com/betagouv/ma-cantine/issues/7370)) ([eebccb7](https://github.com/betagouv/ma-cantine/commit/eebccb72a889f7e9c50cc00c5eb6cd0e72348090))
* **Formulaire Contact:** réorganise un peu les champs suite à la suppression du champ "username" (v2 : 1 champ par ligne) ([#7372](https://github.com/betagouv/ma-cantine/issues/7372)) ([c3e4f6f](https://github.com/betagouv/ma-cantine/commit/c3e4f6fc68bba57407e0a4e1ad6f573b84279455))
* **Gaspillage alimentaire:** précise le mode de création "APP" ([#7363](https://github.com/betagouv/ma-cantine/issues/7363)) ([010e381](https://github.com/betagouv/ma-cantine/commit/010e38105ba1336747ce1624ec38947b352fdcde))
* **Télédéclaration:** divers correctifs ([#7385](https://github.com/betagouv/ma-cantine/issues/7385)) ([b2ed7b8](https://github.com/betagouv/ma-cantine/commit/b2ed7b8e0f81702dd589981e6c096d4ee37926d0))


### Technique

* **Cantines:** Règles métiers: améliorer la validation du type de production ([#7382](https://github.com/betagouv/ma-cantine/issues/7382)) ([2689803](https://github.com/betagouv/ma-cantine/commit/268980322d730bd4fc9ccd8c65d503370a96e8e5))
* **Diagnostics:** extrait les validateurs de teledeclare/cancel dans un nouveau fichier dédié ([#7365](https://github.com/betagouv/ma-cantine/issues/7365)) ([d4d612f](https://github.com/betagouv/ma-cantine/commit/d4d612fac38c34f7cccb7532525bf1b9c267b245))
* **ETL:** ménage après la suppression des exports analysis (datacompy, sqlalchemy, code mort, README) ([#7360](https://github.com/betagouv/ma-cantine/issues/7360)) ([17ead24](https://github.com/betagouv/ma-cantine/commit/17ead24a343fb07134ee3e75f738eeaee07d9eab))
* **ETL:** supprime l'export export_dataset_canteen_analysis (remplacé par dbt) ([#7358](https://github.com/betagouv/ma-cantine/issues/7358)) ([441cb83](https://github.com/betagouv/ma-cantine/commit/441cb838d5c91a518a6e3a9120cfe8d9d94ecd5f))
* **ETL:** supprime l'export export_dataset_td_analysis (remplacé par dbt) ([#7357](https://github.com/betagouv/ma-cantine/issues/7357)) ([ace81e6](https://github.com/betagouv/ma-cantine/commit/ace81e67d579aa5475d91a2633a9e94949d93c90))
* **Tests:** CanteenFactory: nouveau paramètre skip_validations (et nettoyage des tests) ([#7378](https://github.com/betagouv/ma-cantine/issues/7378)) ([fc6f978](https://github.com/betagouv/ma-cantine/commit/fc6f97813bd355e5451122c0e67870f88c67dee3))
* **Tests:** PurchaseFactory: nouveau paramètre skip_validations ([#7379](https://github.com/betagouv/ma-cantine/issues/7379)) ([2036689](https://github.com/betagouv/ma-cantine/commit/2036689256be80d62f7ab3a81f8483f6ddd41a0b))
* **Tests:** UserFactory: nouveau paramètre skip_validations ([#7381](https://github.com/betagouv/ma-cantine/issues/7381)) ([3e19ac5](https://github.com/betagouv/ma-cantine/commit/3e19ac546da327771958868326f41f47d82e5956))

## [2026.55.0](https://github.com/betagouv/ma-cantine/compare/v2026.54.1...v2026.55.0) (2026-10-16)


### Nouveautés

* **EventLog:** Imports: garder une trâce des succès et échecs ([#7313](https://github.com/betagouv/ma-cantine/issues/7313)) ([dc9569f](https://github.com/betagouv/ma-cantine/commit/dc9569f56417fc70640d22071f20be269eff85d7))
* **EventLog:** nouveau modèle pour garder une trâce des imports, appels API et tâches ([#7311](https://github.com/betagouv/ma-cantine/issues/7311)) ([5f33cc3](https://github.com/betagouv/ma-cantine/commit/5f33cc37fd99de6161125694d936fe02d927833c))


### Améliorations

* **Applications Oauth2:** commandes fill: pouvoir aussi remplir le champ `history_source` ([#7336](https://github.com/betagouv/ma-cantine/issues/7336)) ([7509d6d](https://github.com/betagouv/ma-cantine/commit/7509d6d0142405c26c468080dd4518f663862c2a))
* **EventLog:** ajouter un champ `canteen` pour lier les événements à la cantine concernée ([#7322](https://github.com/betagouv/ma-cantine/issues/7322)) ([0077c2b](https://github.com/betagouv/ma-cantine/commit/0077c2b591d261c7d867444b2e9eac77c4213092))
* **EventLog:** exporter la table vers le data warehouse (event_logs_raw, source dbt) ([#7354](https://github.com/betagouv/ma-cantine/issues/7354)) ([6e0e1d1](https://github.com/betagouv/ma-cantine/commit/6e0e1d1ec0be4000a19a49d1ada1b95408251e56))
* **EventLog:** journaliser les requêtes API en écriture faites avec un token OAuth2 ([#7321](https://github.com/betagouv/ma-cantine/issues/7321)) ([8bc48fe](https://github.com/betagouv/ma-cantine/commit/8bc48fec1731f7748dd7b11819ea8ff839490fe1))
* **EventLog:** migration des données: commande pour créer les EventLog des anciennes requêtes API (créations et modifications) ([#7334](https://github.com/betagouv/ma-cantine/issues/7334)) ([ef4fa56](https://github.com/betagouv/ma-cantine/commit/ef4fa56ec68f6282791dba6e708cbf9377429e1e))
* **EventLog:** migration des données: commande pour créer les EventLog des anciens imports des achats ([#7317](https://github.com/betagouv/ma-cantine/issues/7317)) ([4002637](https://github.com/betagouv/ma-cantine/commit/4002637ad8bd96324a76cec9a9f36146d0ca40c0))
* **EventLog:** migration des données: commande pour créer les EventLog des anciens imports des cantines et des bilans (depuis l'historique) ([#7333](https://github.com/betagouv/ma-cantine/issues/7333)) ([b9c1114](https://github.com/betagouv/ma-cantine/commit/b9c1114ca6ace8c4deacf166593af90d354ac21b))
* **EventLog:** migration des données: copier les ImportFailure existants dans EventLog ([#7316](https://github.com/betagouv/ma-cantine/issues/7316)) ([a1f1f1d](https://github.com/betagouv/ma-cantine/commit/a1f1f1d91f539dea688f11ca271f223ac62a2558))
* **Télédéclaration:** intègre les objectifs et résultats EGalim dans la synthèse avec l'API recap ([#7355](https://github.com/betagouv/ma-cantine/issues/7355)) ([1c91f5f](https://github.com/betagouv/ma-cantine/commit/1c91f5fb903a6a2c6dccbcbf336ac95dde5077d8))


### Corrections (bugs, typos...)

* **Télédéclaration:** corrige le non rafraichissement des informations de la TD stockées en front ([#7356](https://github.com/betagouv/ma-cantine/issues/7356)) ([57a8d41](https://github.com/betagouv/ma-cantine/commit/57a8d41672befd24fc4b5e770156e9089a2216c4))

## [2026.54.1](https://github.com/betagouv/ma-cantine/compare/v2026.54.0...v2026.54.1) (2026-10-16)


### Améliorations

* **Cantines:** annotate_with_action_for_year: quelques optimisations (utiliser le champ 'is_filled' du bilan) ([#7351](https://github.com/betagouv/ma-cantine/issues/7351)) ([f15a56a](https://github.com/betagouv/ma-cantine/commit/f15a56ab87774356add647bcfaa200a27deb2055))
* **Diagnostics:** commande `diagnostic_fill_computed_fields`: gérer le nouveau champ booléen `is_filled` ([#7349](https://github.com/betagouv/ma-cantine/issues/7349)) ([44c1b05](https://github.com/betagouv/ma-cantine/commit/44c1b0505652eba150b1ed770d6ca4ad9a138a0d))
* **Diagnostics:** commande `diagnostic_fill_computed_fields`: pouvoir lancer sur un seul champ donné. inclure les bilans 1td1site. éviter l'entrée d'historique ([#7347](https://github.com/betagouv/ma-cantine/issues/7347)) ([58b187a](https://github.com/betagouv/ma-cantine/commit/58b187a1e96cd6d97fea9438d599d96e22454321))
* **Diagnostics:** nouveau champ calculé `is_filled` ([#7348](https://github.com/betagouv/ma-cantine/issues/7348)) ([ec83890](https://github.com/betagouv/ma-cantine/commit/ec838902ecc393ce5fe19679cf5ecbbf9249394d))
* **Diagnostics:** nouveau champ calculé `pourcentage_viandes_volailles_produits_de_la_mer_egalim` ([#7345](https://github.com/betagouv/ma-cantine/issues/7345)) ([b3aefa7](https://github.com/betagouv/ma-cantine/commit/b3aefa7473e4bfa017a634cd99db9a84e19b708c))
* **Diagnostics:** nouvel endpoint `/recap` pour un bilan donné ([#7344](https://github.com/betagouv/ma-cantine/issues/7344)) ([e718d7e](https://github.com/betagouv/ma-cantine/commit/e718d7ec6915c921d4d1b428ceffdaaa8ae29c0d))
* **Télédéclaration:** change l'affichage des macarons pour la TD commencée, commencée sans erreur, et télédéclarée sans atteindre les objectifs ([#7343](https://github.com/betagouv/ma-cantine/issues/7343)) ([c143789](https://github.com/betagouv/ma-cantine/commit/c1437892fe521c5670bcdd6e6ab06793d9d3e586))
* **Télédéclaration:** enregistre les étapes du tunnel approvisionnement visitées pour afficher les erreurs et les icônes en fonction de la progression réelle de l'utilisateur ([#7323](https://github.com/betagouv/ma-cantine/issues/7323)) ([12f7dc6](https://github.com/betagouv/ma-cantine/commit/12f7dc6a03135ea35fc0803dd3b3e37644995fa4))
* **Télédéclaration:** remplace le logo de la saisie automatique ([#7342](https://github.com/betagouv/ma-cantine/issues/7342)) ([427dec7](https://github.com/betagouv/ma-cantine/commit/427dec74e7297f77de1a836f9a05d93e6248da7d))
* **Télédéclaration:** valeur_europe/france/circuit_court/local obligatoire si au moins un valeur_famille_label est rempli (TD 2026) ([#7326](https://github.com/betagouv/ma-cantine/issues/7326)) ([8ccd8ac](https://github.com/betagouv/ma-cantine/commit/8ccd8ac3abbe3361aad69204a5db643523f67131))
* **Télédéclaration:** valeur_famille obligatoire si au moins un valeur_famille_label est rempli (TD 2026) ([#7328](https://github.com/betagouv/ma-cantine/issues/7328)) ([f1a5824](https://github.com/betagouv/ma-cantine/commit/f1a5824c6bdc104d1146588e8353c41344d78986))


### Corrections (bugs, typos...)

* **Achats:** ajoute valeur_famille_aopaoc/igp/stg manquant dans PurchaseSummarySerializer (TD 2026) + corrige le graphique de suivi des achats (catégories AOC/AOP, IGP, STG) ([#7324](https://github.com/betagouv/ma-cantine/issues/7324)) ([4f16845](https://github.com/betagouv/ma-cantine/commit/4f168457eb22f0917345cc6b2962a63961fe45f0))
* **Achats:** ajoute valeur_famille_europe manquant dans PurchaseSummarySerializer (TD 2026) ([#7330](https://github.com/betagouv/ma-cantine/issues/7330)) ([825027d](https://github.com/betagouv/ma-cantine/commit/825027de3527e5fa869957605348f6cc80e729ed))
* **Télédéclaration:** ajoute valeur_europe/france/circuit_court/local à la TD détaillée 2026 ([#7325](https://github.com/betagouv/ma-cantine/issues/7325)) ([afb294f](https://github.com/betagouv/ma-cantine/commit/afb294f18800412de62d840fe46cec38680ccd3a))
* **Télédéclaration:** expose definition_local/definition_local_km dans les serializers (TD 2026) ([#7337](https://github.com/betagouv/ma-cantine/issues/7337)) ([478df9c](https://github.com/betagouv/ma-cantine/commit/478df9c2fc01db006c676fb1916c2eab64d618a2))


### Technique

* **Achats:** supprime DiagnosticsFromPurchasesView et son appel frontend, non utilisés ([#7332](https://github.com/betagouv/ma-cantine/issues/7332)) ([0c68c2e](https://github.com/betagouv/ma-cantine/commit/0c68c2e948e4b3735ca031e93f0a4ebd84b5e7a6))
* **Diagnostics:** 2 nouvelles méthodes `family_has_any_label_filled` & `label_has_any_family_filled` ([#7340](https://github.com/betagouv/ma-cantine/issues/7340)) ([2523260](https://github.com/betagouv/ma-cantine/commit/252326037b54db52a21e2e7ac63ef7387711e5f1))
* **Télédéclaration:** vérifie que tous les champs de la TD sont exposés par ManagerDiagnosticSerializer ([#7339](https://github.com/betagouv/ma-cantine/issues/7339)) ([108bd54](https://github.com/betagouv/ma-cantine/commit/108bd5470911c1c97de1c626fe9dbf637d2b328e))

## [2026.54.0](https://github.com/betagouv/ma-cantine/compare/v2026.53.0...v2026.54.0) (2026-10-13)


### Nouveautés

* **Diagnostics:** nouveau champ `generated_from_purchases` pour différencier les bilans créés depuis les achats ([#7301](https://github.com/betagouv/ma-cantine/issues/7301)) ([ae2f4c1](https://github.com/betagouv/ma-cantine/commit/ae2f4c1295c590e7fd1c362534ceaf1d45378ddc))


### Améliorations

* **Achats:** calcule le total de toutes les familles (pas seulement viandes/poisson) dans canteen_summary_for_year (TD 2026) ([#7296](https://github.com/betagouv/ma-cantine/issues/7296)) ([e1ae63a](https://github.com/betagouv/ma-cantine/commit/e1ae63a26bd249df1987962eaeb28f228cfb8679))
* **Achats:** calcule le total des labels manquants (europe, france, circuit_court, local) dans canteen_summary_for_year (TD 2026) ([#7298](https://github.com/betagouv/ma-cantine/issues/7298)) ([0c07ecf](https://github.com/betagouv/ma-cantine/commit/0c07ecfaad97cbe05da0082361c281b3c44c8096))
* **Diagnostics:** ajouter les 'notes' à l'endpoint /recap ([#7291](https://github.com/betagouv/ma-cantine/issues/7291)) ([5f7747f](https://github.com/betagouv/ma-cantine/commit/5f7747ffabd71f0cd187904281567c8f9d69f952))
* **Télédéclaration:** dynamise le macaron "appro" en fonction de la TD ([#7320](https://github.com/betagouv/ma-cantine/issues/7320)) ([f2dfc41](https://github.com/betagouv/ma-cantine/commit/f2dfc4121b5bc23605562c1668cb5549f1b49841))
* **Télédéclaration:** met à jour le formulaire de l'étape Local et circuit court ([#7310](https://github.com/betagouv/ma-cantine/issues/7310)) ([5d265c2](https://github.com/betagouv/ma-cantine/commit/5d265c28f58b22d5ba802ae5dfa676194f4a4e45))
* **Télédéclaration:** met à jour le formulaire de l'étape Origine ([#7304](https://github.com/betagouv/ma-cantine/issues/7304)) ([f3e9521](https://github.com/betagouv/ma-cantine/commit/f3e9521bfdc8d6f727fa93c0fd522884b5765ed9))
* **Télédéclaration:** met à jour le formulaire de la TD simplifié ([#7288](https://github.com/betagouv/ma-cantine/issues/7288)) ([ed262d5](https://github.com/betagouv/ma-cantine/commit/ed262d59dc5f6153e2966e51e75773c2fe9996f7))
* **Télédéclaration:** met à jour le formulaire TD détaillée ([#7294](https://github.com/betagouv/ma-cantine/issues/7294)) ([bfea357](https://github.com/betagouv/ma-cantine/commit/bfea357db94a4592948d5bc67df54ff876d3c58c))


### Corrections (bugs, typos...)

* **Achats:** API: répare un cas où un PATCH partiel pouvait écraser des caracteristiques ([#7287](https://github.com/betagouv/ma-cantine/issues/7287)) ([a3d1deb](https://github.com/betagouv/ma-cantine/commit/a3d1debe4e7aedc32c4a38017d9c73abadb142b5))
* **Email:** affiche l'adresse email en frontend avec une variable d'environnement ([#7262](https://github.com/betagouv/ma-cantine/issues/7262)) ([3f22460](https://github.com/betagouv/ma-cantine/commit/3f224602cfa821b49122cd8e8521685631952c9e))
* **Imports:** utilise la nouvelle URL de l'API Validata (api.validata.fr) ([#7309](https://github.com/betagouv/ma-cantine/issues/7309)) ([804d7a7](https://github.com/betagouv/ma-cantine/commit/804d7a755537828d5f189581c30465627bd0e26b))
* **Infobulles:** homogénéise le fonctionnement des infobulles au hover ([#7319](https://github.com/betagouv/ma-cantine/issues/7319)) ([f780fef](https://github.com/betagouv/ma-cantine/commit/f780fefa9cbce35fd03b51df904823af9f5cd870))
* **Sentry:** before_send: répare certaines erreurs non loggées.. ([#7286](https://github.com/betagouv/ma-cantine/issues/7286)) ([1a6e6b4](https://github.com/betagouv/ma-cantine/commit/1a6e6b4a43559ea04f47c2c7aede54a76bc4fbf4))
* **Télédéclaration:** divers correctifs de wordings ([#7318](https://github.com/betagouv/ma-cantine/issues/7318)) ([73793b8](https://github.com/betagouv/ma-cantine/commit/73793b853b776c915d25a91e16803eec4ad6cbcc))


### Technique

* **Achats:** API: ajout d'un serializer manquant pour CanteenPurchasesSummaryView ([#7295](https://github.com/betagouv/ma-cantine/issues/7295)) ([97781cc](https://github.com/betagouv/ma-cantine/commit/97781cce3f94feaae91ad5c75b93127fcec33349))
* **Achats:** regroupe les calculs de totaux appro (origine, bio_dont_commerce_equitable, non_egalim) en une seule requête ([#7299](https://github.com/betagouv/ma-cantine/issues/7299)) ([61bdc68](https://github.com/betagouv/ma-cantine/commit/61bdc68fdfc1aa080353b3c4502d81776eb0200c))
* **Admin:** méthode dédiée `json_pretty` pour l'affichage des JSON en lecture seule ([#7312](https://github.com/betagouv/ma-cantine/issues/7312)) ([b8f6455](https://github.com/betagouv/ma-cantine/commit/b8f6455ef7eec9b51d772b4166355318ff98dfc8))
* **API:** ajouter un mixin 'ReadOnlySerializerMixin' et l'utiliser pour tous les serializers en lecture seule ([#7293](https://github.com/betagouv/ma-cantine/issues/7293)) ([cce96dc](https://github.com/betagouv/ma-cantine/commit/cce96dc261151b87e6f27f9223c8107497d29e2a))
* **deps-dev:** bump postcss-selector-parser from 7.1.5 to 7.1.6 in /2024-frontend ([#7307](https://github.com/betagouv/ma-cantine/issues/7307)) ([bcb7640](https://github.com/betagouv/ma-cantine/commit/bcb7640be70908334834485782267a1d51b650e9))
* **deps:** bump dompurify from 3.4.14 to 3.4.17 in /frontend ([#7306](https://github.com/betagouv/ma-cantine/issues/7306)) ([652e74a](https://github.com/betagouv/ma-cantine/commit/652e74ad8e2214e8605646bde43262e11eb281c8))
* **deps:** bump source-map-js from 1.2.1 to 1.2.2 in /frontend ([#7305](https://github.com/betagouv/ma-cantine/issues/7305)) ([d4a2c83](https://github.com/betagouv/ma-cantine/commit/d4a2c83d87fcae6ec6c9a00db43c8ba7bd2e0102))
* **Observatoire:** déplacer la construction des notes 'objectifs EGalim' dans le fichier dédié créé récemment ([#7290](https://github.com/betagouv/ma-cantine/issues/7290)) ([7745fd6](https://github.com/betagouv/ma-cantine/commit/7745fd604fb35655f8ec8942e9d81bfd42023c96))
* **PR:** désactive l'ajout automatique des reviewers ([#7300](https://github.com/betagouv/ma-cantine/issues/7300)) ([25df7f5](https://github.com/betagouv/ma-cantine/commit/25df7f56eaea23ff05d59529c54aff3912abd3b4))


### Documentation

* **API:** Diagnostics: cache generated_from_purchases & TUNNEL_PROGRESS_FIELDS de la doc ([#7302](https://github.com/betagouv/ma-cantine/issues/7302)) ([034d969](https://github.com/betagouv/ma-cantine/commit/034d9691c3f8c39870105576beaa1adfd1c66ec8))

## [2026.53.0](https://github.com/betagouv/ma-cantine/compare/v2026.52.0...v2026.53.0) (2026-10-08)


### Nouveautés

* **Télédéclaration:** permet de modifier sa télédéclaration ([#7275](https://github.com/betagouv/ma-cantine/issues/7275)) ([beb3030](https://github.com/betagouv/ma-cantine/commit/beb303033bc3e58e4e104ce269e60bbf61b320e7))


### Améliorations

* **Applications Oauth2:** Achats: Remplir au mieux l'historique de `creation_source_api_oauth2_application` ([#7272](https://github.com/betagouv/ma-cantine/issues/7272)) ([55efd09](https://github.com/betagouv/ma-cantine/commit/55efd09ca8a34634fbf8a108548ea1875f8ecd04))
* **Applications Oauth2:** Admin: afficher le nombre de cantine, bilan, achat et évaluation gaspillage crées ([#7274](https://github.com/betagouv/ma-cantine/issues/7274)) ([fe03554](https://github.com/betagouv/ma-cantine/commit/fe0355412364c24bb32c7b856f885c25e3f488bf))
* **Applications Oauth2:** Admin: ajouter un filtre par company_name. Clarifier les champs du search ([#7277](https://github.com/betagouv/ma-cantine/issues/7277)) ([1e7a47a](https://github.com/betagouv/ma-cantine/commit/1e7a47a240d04cae947712eade22de5a527cf7b1))
* **Applications Oauth2:** Cantines: Remplir au mieux l'historique de `creation_source_api_oauth2_application` ([#7267](https://github.com/betagouv/ma-cantine/issues/7267)) ([2c9faac](https://github.com/betagouv/ma-cantine/commit/2c9faacb0688ae1bee4e3f8df8a5d23d7a7ab02d))
* **Applications Oauth2:** Diagnostics: Remplir au mieux l'historique de `creation_source_api_oauth2_application` ([#7270](https://github.com/betagouv/ma-cantine/issues/7270)) ([eff0949](https://github.com/betagouv/ma-cantine/commit/eff0949f4c9b14b5bc05cf06774d9bcabd9df938))
* **Applications Oauth2:** Evaluation Gaspillage: Remplir au mieux l'historique de `creation_source_api_oauth2_application` ([#7271](https://github.com/betagouv/ma-cantine/issues/7271)) ([f2d79d6](https://github.com/betagouv/ma-cantine/commit/f2d79d65c66d68d2161e71a4122a513432dc4563))
* **Diagnostics:** ajoute un validateur supplémentaire sur le champ definition_local (devient obligatoire si un champ valeur _local est rempli) (TD 2026) ([#7280](https://github.com/betagouv/ma-cantine/issues/7280)) ([7331ed8](https://github.com/betagouv/ma-cantine/commit/7331ed8a337029a184bf908b8707def84392a07b))


### Corrections (bugs, typos...)

* **Télédéclaration:** homogénéise le nom des volets ([#7276](https://github.com/betagouv/ma-cantine/issues/7276)) ([f63c77a](https://github.com/betagouv/ma-cantine/commit/f63c77a956d3f30f2198da3cb93c03f9c5bb1a9f))


### Technique

* **Admin:** en local, ne pas demander le 2FA aux superuser ([#7278](https://github.com/betagouv/ma-cantine/issues/7278)) ([1bc91dd](https://github.com/betagouv/ma-cantine/commit/1bc91ddbeaaa8a5ef52e130c7c182c1e8cc80f95))
* **Applications Oauth2:** Tests: factories dédiées (Application, AccessToken, RefreshToken) ([#7266](https://github.com/betagouv/ma-cantine/issues/7266)) ([48226cd](https://github.com/betagouv/ma-cantine/commit/48226cd2fec430bfb80f05d49aedaf85d0aba4ca))
* Bouger la logique commune de fill_ dans un utils dédié ([#7269](https://github.com/betagouv/ma-cantine/issues/7269)) ([c8a7ba9](https://github.com/betagouv/ma-cantine/commit/c8a7ba9450256829d05d7bab1fcf0a3bf01d7524))
* **Télédéclaration:** Objectifs EGalim: bouger la logique dans un nouveau fichier dédié ([#7281](https://github.com/betagouv/ma-cantine/issues/7281)) ([46bd402](https://github.com/betagouv/ma-cantine/commit/46bd402b840e286790dfd86295b32c66d2ae860f))
* **Télédéclaration:** Objectifs EGalim: séparer la logique par année + simplifier appro_badges + mieux gérer None ([#7282](https://github.com/betagouv/ma-cantine/issues/7282)) ([b3ba448](https://github.com/betagouv/ma-cantine/commit/b3ba4487bfdb10161055a564ae297be89fd57d3c))

## [2026.52.0](https://github.com/betagouv/ma-cantine/compare/v2026.51.0...v2026.52.0) (2026-10-06)


### Nouveautés

* **Applications Oauth2:** nouvelle table pour stocker des champs supplémentaires (company_name) ([#7248](https://github.com/betagouv/ma-cantine/issues/7248)) ([11f1e28](https://github.com/betagouv/ma-cantine/commit/11f1e28d8a1723b5983f2dbbec8a8fe939975b0a))


### Améliorations

* **Achats:** renommer Local en DefinitionLocal. Le bouger dans un fichier dédié. l'afficher dans l'admin ([#7229](https://github.com/betagouv/ma-cantine/issues/7229)) ([b1094ae](https://github.com/betagouv/ma-cantine/commit/b1094ae50d6349bef64258a8d6f9e5da13bb0183))
* **Applications Oauth2:** Admin: intégrer le nouveau champ company_name en inline ([#7251](https://github.com/betagouv/ma-cantine/issues/7251)) ([532e43a](https://github.com/betagouv/ma-cantine/commit/532e43a5bf1a03f10d4cd84943f884ad4f0357d6))
* **Applications Oauth2:** Admin: mettre en lecture seule. Afficher les dates de création et modification ([#7249](https://github.com/betagouv/ma-cantine/issues/7249)) ([78e1cb8](https://github.com/betagouv/ma-cantine/commit/78e1cb884b9b9290ff869a6aa7d87e1d41ae72cc))
* **dbt:** remplace mart_canteens par mart_cantines. Autres améliorations. ([#7257](https://github.com/betagouv/ma-cantine/issues/7257)) ([58caa46](https://github.com/betagouv/ma-cantine/commit/58caa4632e8b9b565fc829ed10595500f78eca98))
* **Diagnostics:** ajouter les champs APPRO_STATS_FIELDS à l'endpoint /recap ([#7205](https://github.com/betagouv/ma-cantine/issues/7205)) ([ec4ea45](https://github.com/betagouv/ma-cantine/commit/ec4ea45d865b5fb19e36b5eab86ed6caae397169))
* **Diagnostics:** ajouter les nouveaux champs definition_local & definition_local_km (TD 2026) ([#7230](https://github.com/betagouv/ma-cantine/issues/7230)) ([659482a](https://github.com/betagouv/ma-cantine/commit/659482a12dedc438e834b13489610cc2931eeb40))
* **Diagnostics:** champs supplémentaires pourcentage_ (et continuer à les calculer au save) ([#7198](https://github.com/betagouv/ma-cantine/issues/7198)) ([79dfcc3](https://github.com/betagouv/ma-cantine/commit/79dfcc3597d08902859d959948b0e904067ec65c))
* **Télédéclaration:** Met à jour la page une fois la télédéclaration validée ([#7258](https://github.com/betagouv/ma-cantine/issues/7258)) ([1093c20](https://github.com/betagouv/ma-cantine/commit/1093c2000c2c2caf4b589691f24fe2bbc4d5f6fb))
* **Télédéclaration:** nouvelle page pour le tunnel des appros une fois télédéclaré ([#7241](https://github.com/betagouv/ma-cantine/issues/7241)) ([3fdbe4f](https://github.com/betagouv/ma-cantine/commit/3fdbe4f963f696d105835b32246d46da5036f628))


### Corrections (bugs, typos...)

* **dbt:** fiabiliser les dénominateurs SPE et le gaspillage de la Vue 2 ([#7232](https://github.com/betagouv/ma-cantine/issues/7232)) ([ce31325](https://github.com/betagouv/ma-cantine/commit/ce3132594ae82d2f1ff141a5af30937764dea453))
* **Tâches asynchrones:** certaines tâches ne doivent tourner qu'en prod (exports DW & dbt) ([#7254](https://github.com/betagouv/ma-cantine/issues/7254)) ([40e28f1](https://github.com/betagouv/ma-cantine/commit/40e28f106dc81ae2b088bcc9e2686cad7f222f64))
* **Télédéclaration:** mise à jour des macarons et de la barre latérale ([#7265](https://github.com/betagouv/ma-cantine/issues/7265)) ([76769df](https://github.com/betagouv/ma-cantine/commit/76769df3f35ada5c153eae12bcb450e74859ad1f))
* **Télédéclarations:** diverses corrections et améliorations ([#7264](https://github.com/betagouv/ma-cantine/issues/7264)) ([a173dbe](https://github.com/betagouv/ma-cantine/commit/a173dbecabe9fcb6fd09832d58c7ebaf741bab87))


### Technique

* **API:** ménage dans les required_scopes. Ajout de tests ([#7263](https://github.com/betagouv/ma-cantine/issues/7263)) ([0779a9f](https://github.com/betagouv/ma-cantine/commit/0779a9fefe3652c641450c87d7ff3b746b987713))
* **CI:** augmenter le nombre de vCPU parallèle à 4 (au lieu de 2) ([#7240](https://github.com/betagouv/ma-cantine/issues/7240)) ([b2e1a2a](https://github.com/betagouv/ma-cantine/commit/b2e1a2af95691f75c62bcc38fabbef4b5df8fd49))
* **dbt:** exporter la nouvelle table oauth2_provider_application_extra ([#7252](https://github.com/betagouv/ma-cantine/issues/7252)) ([16cd670](https://github.com/betagouv/ma-cantine/commit/16cd6701ba4fa141ae149a88e19c4ea1bbe9ba9c))
* **deps-dev:** bump prettier from 3.9.6 to 3.9.9 in /2024-frontend ([#7216](https://github.com/betagouv/ma-cantine/issues/7216)) ([aef4e87](https://github.com/betagouv/ma-cantine/commit/aef4e871be2364272da8ef3a87cecd22b0bcadcf))
* **deps-dev:** bump sass-embedded from 1.103.1 to 1.105.0 in /2024-frontend ([#7215](https://github.com/betagouv/ma-cantine/issues/7215)) ([9c22dff](https://github.com/betagouv/ma-cantine/commit/9c22dff0e52dc350024db8659c65c7b1e5fc804e))
* **deps:** Backend: mise à jour de datacompy, numpy & pandas ([#7244](https://github.com/betagouv/ma-cantine/issues/7244)) ([a3d220d](https://github.com/betagouv/ma-cantine/commit/a3d220d5da5ec8959e456e6b5c9edfa0a4c5abbe))
* **deps:** Backend: mise à jour de django-oauth-toolkit ([#7246](https://github.com/betagouv/ma-cantine/issues/7246)) ([93ba310](https://github.com/betagouv/ma-cantine/commit/93ba3108024dd2710182dbbf2b27d7626d0ea77c))
* **deps:** Backend: mise à jour des dépendances ([#7242](https://github.com/betagouv/ma-cantine/issues/7242)) ([19940c1](https://github.com/betagouv/ma-cantine/commit/19940c1ecebe1a2c6e3c78bff9081614e47800f5))
* **deps:** enlève `pytest` (on ne s'en sert pas) + màj de la doc ([#7239](https://github.com/betagouv/ma-cantine/issues/7239)) ([a851012](https://github.com/betagouv/ma-cantine/commit/a851012948c1b18420a7e9de435635f255e4bae2))
* **deps:** mise à jour des dépendances vue3 ([#7243](https://github.com/betagouv/ma-cantine/issues/7243)) ([3522ce7](https://github.com/betagouv/ma-cantine/commit/3522ce7c7f62b1d4e12c913656baa5c205ebc729))
* **Diagnostic:** nouvelle methode compute_percentage pour calculer les champs pourcentage_ ([#7199](https://github.com/betagouv/ma-cantine/issues/7199)) ([b7318e7](https://github.com/betagouv/ma-cantine/commit/b7318e7263eec02b648480b218dca74f9cf0dc9b))
* **Diagnostics:** ajouter les validations sur les nouveaux champs definition_local ([#7234](https://github.com/betagouv/ma-cantine/issues/7234)) ([a049ef9](https://github.com/betagouv/ma-cantine/commit/a049ef98577bd048c7593dd5689ea2262c497a3f))
* **Diagnostics:** renommer egalim_stats en appro_stats. ménage ([#7204](https://github.com/betagouv/ma-cantine/issues/7204)) ([8a8ec78](https://github.com/betagouv/ma-cantine/commit/8a8ec78531c76c303277a74a8d6fb0561fe44077))
* ignore un dossier de configuration d'env dev ([#7236](https://github.com/betagouv/ma-cantine/issues/7236)) ([8ddc647](https://github.com/betagouv/ma-cantine/commit/8ddc6474f456b08cbbc448ebf7823335e2769f46))
* **Redis:** enlève du code obsolète (import, REDIS_PREPEND_KEY) ([#7256](https://github.com/betagouv/ma-cantine/issues/7256)) ([ef9e758](https://github.com/betagouv/ma-cantine/commit/ef9e758354f5f527c3da57a20fa2cbab0e59f170))
* **Tâches asynchrones:** paramétrer Celery pour garder un historique de 30 jours (au lieu d'1 jour) ([#7233](https://github.com/betagouv/ma-cantine/issues/7233)) ([1163850](https://github.com/betagouv/ma-cantine/commit/116385048c10ddaf71bc1cd9c0894131ccbbb3d4))
* **Tâches asynchrones:** réorganiser le fichier celery.py ([#7253](https://github.com/betagouv/ma-cantine/issues/7253)) ([131fa9d](https://github.com/betagouv/ma-cantine/commit/131fa9d15ca826cf33e7c391974b915c99409a27))


### Documentation

* ajouter dans ONBOARDING.md les commandes pour màj les dépendances backend ([#7247](https://github.com/betagouv/ma-cantine/issues/7247)) ([092a7d4](https://github.com/betagouv/ma-cantine/commit/092a7d4e04f2d4a6df79f377f4db2cb911e555f0))
* **API:** corriger les typos dans la doc du swagger ([#7259](https://github.com/betagouv/ma-cantine/issues/7259)) ([4ddc051](https://github.com/betagouv/ma-cantine/commit/4ddc0513148417e5034dd0c2f052f73a515572f7))
* **API:** ne plus afficher de cadenas à coté des endpoints publics ([#7261](https://github.com/betagouv/ma-cantine/issues/7261)) ([22b0912](https://github.com/betagouv/ma-cantine/commit/22b09125291bbfb371309e230f726fd99c5d37bc))

## [2026.51.0](https://github.com/betagouv/ma-cantine/compare/v2026.50.3...v2026.51.0) (2026-10-01)


### Nouveautés

* **Accueil:** ajoute un lien vers le sondage ([#7191](https://github.com/betagouv/ma-cantine/issues/7191)) ([5f0bf46](https://github.com/betagouv/ma-cantine/commit/5f0bf464aac4cc7e347f5358d3cb3f399d4fbb13))


### Améliorations

* **Cantines:** Nouvelle méthode is_clean. S'en servir dans check ([#7185](https://github.com/betagouv/ma-cantine/issues/7185)) ([c92825b](https://github.com/betagouv/ma-cantine/commit/c92825b6c655439c38cd08af6cb5f60ce887124c))
* **dbt:** pouvoir exclure des colonnes de l'export (e.g. password hashes) ([#7223](https://github.com/betagouv/ma-cantine/issues/7223)) ([29fc645](https://github.com/betagouv/ma-cantine/commit/29fc6453a2942574b8d92c4b21840f2e07772885))
* **dbt:** utiliser COPY au lieu de pandas pour copier les tables (et accélère le script !) ([#7207](https://github.com/betagouv/ma-cantine/issues/7207)) ([4861086](https://github.com/betagouv/ma-cantine/commit/486108645b8a240ad866afbe1d08897d97ee47cc))
* **Diagnostics:** Check: ajouter l'info is_teledeclared ([#7190](https://github.com/betagouv/ma-cantine/issues/7190)) ([68e9f07](https://github.com/betagouv/ma-cantine/commit/68e9f079342d6b0763313cd87220341bb1eae997))
* **Diagnostics:** Nouvelle méthode is_clean. S'en servir dans check & teledeclare ([#7183](https://github.com/betagouv/ma-cantine/issues/7183)) ([4ceab0e](https://github.com/betagouv/ma-cantine/commit/4ceab0efb3a6328457784500969b8cac31c9cd4b))
* **Diagnostics:** nouvelle property is_empty. s'en servir dans check ([#7192](https://github.com/betagouv/ma-cantine/issues/7192)) ([ba2809a](https://github.com/betagouv/ma-cantine/commit/ba2809a441dfef2415dae34b05c618dc6042f82e))
* **Page établissement:** met à jour l'affichage de la page "Télédéclaration" quand elle est commencée mais non télédéclarée ([#7184](https://github.com/betagouv/ma-cantine/issues/7184)) ([6a485bb](https://github.com/betagouv/ma-cantine/commit/6a485bbff55b9c0e5389918e21258e31d9b21300))
* **Télédéclaration:** ajoute le bloc de synthèse des volets de la TD ([#7196](https://github.com/betagouv/ma-cantine/issues/7196)) ([82ffe44](https://github.com/betagouv/ma-cantine/commit/82ffe44b97aa6159fd796de785fe7333ea4fd45d))
* **Télédéclaration:** Cantines: ajouter le champ declaration_donnees_2026 pour la TD 2026 ([#7189](https://github.com/betagouv/ma-cantine/issues/7189)) ([367e89c](https://github.com/betagouv/ma-cantine/commit/367e89cd3b00568de034b57cff42e0a10fe401ab))


### Corrections (bugs, typos...)

* **Trouver une cantine:** supprime le formulaire pour une cantine non-trouvée ([#7194](https://github.com/betagouv/ma-cantine/issues/7194)) ([410a706](https://github.com/betagouv/ma-cantine/commit/410a70675d4a0bb81df43afe7a9f12e5ce7bb12b))
* **Utilisateurs:** répare la création du username à partir de MonComptePro (et évite les erreurs 500 lors du password reset flow) ([#7227](https://github.com/betagouv/ma-cantine/issues/7227)) ([aab6c62](https://github.com/betagouv/ma-cantine/commit/aab6c620122f9c2d6e5ffba074bdc1a2084e7ca1))


### Technique

* **dbt:** exporter aussi les achats ([#7206](https://github.com/betagouv/ma-cantine/issues/7206)) ([c5355f5](https://github.com/betagouv/ma-cantine/commit/c5355f509d8a31c69284f960b4a34dd10642dea8))
* **dbt:** exporter aussi les tables oauth2 ([#7225](https://github.com/betagouv/ma-cantine/issues/7225)) ([16c6b3c](https://github.com/betagouv/ma-cantine/commit/16c6b3c68d2c7140e20fef4fd99b39ee85c77e15))
* **deps:** bump djangorestframework from 3.17.2 to 3.18.1 ([#7220](https://github.com/betagouv/ma-cantine/issues/7220)) ([ee0d23a](https://github.com/betagouv/ma-cantine/commit/ee0d23a8ea63fe205bf527f92e7a4b66190ee36a))
* **Télédéclarations:** ajouter nombre_repas_an à la config de la TD 2026 (et donc dans le calcul de is_filled) ([#7197](https://github.com/betagouv/ma-cantine/issues/7197)) ([af1404b](https://github.com/betagouv/ma-cantine/commit/af1404b1a08eb8a896fed561e0dfabdb4a9c0b0d))


### Documentation

* **Télédéclaration:** documenter les changements à effectuer pour setup une nouvelle campagne ([#7188](https://github.com/betagouv/ma-cantine/issues/7188)) ([738f511](https://github.com/betagouv/ma-cantine/commit/738f511ef735338c24da2542787be849f9d83653))

## [2026.50.3](https://github.com/betagouv/ma-cantine/compare/v2026.50.2...v2026.50.3) (2026-09-28)


### Améliorations

* **Diagnostics:** détaillée: ajouter les champs peche_durable & fermier à la TD 2026 ([#7180](https://github.com/betagouv/ma-cantine/issues/7180)) ([67058f0](https://github.com/betagouv/ma-cantine/commit/67058f0336811c317b88a2eab8b5f4269bdf1b89))
* **Diagnostics:** simplifiée: ajouter les champs appro circuit-court & local à la TD 2026 ([#7148](https://github.com/betagouv/ma-cantine/issues/7148)) ([4270ddc](https://github.com/betagouv/ma-cantine/commit/4270ddc26d4f26637be95bee42d935a6023f5d99))
* **Page établissement:** nouvelle disposition quand la TD n'est pas commencée ([#7179](https://github.com/betagouv/ma-cantine/issues/7179)) ([88904f8](https://github.com/betagouv/ma-cantine/commit/88904f8fe431cca5ccd76c1dbf3198be69438705))
* **Télédéclaration:** afficher le cout repas dans l'étape "EGalim" ([#7176](https://github.com/betagouv/ma-cantine/issues/7176)) ([e0549cd](https://github.com/betagouv/ma-cantine/commit/e0549cdc53886194248271d0a63b9c14ae279e70))
* **Télédéclaration:** ajoute une popup d'avertissement avant de quitter le tunnel ([#7174](https://github.com/betagouv/ma-cantine/issues/7174)) ([f6565e5](https://github.com/betagouv/ma-cantine/commit/f6565e564211e52c33f3d9565fce560263016800))
* **Télédéclaration:** améliore le lien d'accès à la TD depuis la page établissement ([#7178](https://github.com/betagouv/ma-cantine/issues/7178)) ([a852a48](https://github.com/betagouv/ma-cantine/commit/a852a48622ae0dcea90730b5386b20930471ee11))
* **Télédéclaration:** au changement de page via la barre latérale on affiche également les erreurs de saisies ([#7172](https://github.com/betagouv/ma-cantine/issues/7172)) ([a8d1c9a](https://github.com/betagouv/ma-cantine/commit/a8d1c9a606531c0fc58e5a0e3d0a02f575b4a5da))
* **Télédéclarations:** bouge la logique populate_simplified_diagnostic_values dans save (au lieu de clean) + ajouter des tests ([#7177](https://github.com/betagouv/ma-cantine/issues/7177)) ([643134d](https://github.com/betagouv/ma-cantine/commit/643134db3a982404fe573175ad780fdc37ebf70b))
* **Télédéclarations:** pré-remplir les champs obligatoires à 0 (pour les bilans simple & détaillés à partir de 2026) ([#7163](https://github.com/betagouv/ma-cantine/issues/7163)) ([04cd581](https://github.com/betagouv/ma-cantine/commit/04cd581727a36b4b9110fb1abc8a6b0e8e4835ed))


### Corrections (bugs, typos...)

* **Télédéclarations:** plusieurs correctifs  ([#7181](https://github.com/betagouv/ma-cantine/issues/7181)) ([30b95d1](https://github.com/betagouv/ma-cantine/commit/30b95d1c3855b048e194129dc1c9ff1e65f86de0))
* **Télédéclaration:** vérifie les erreurs en plus du check ([#7175](https://github.com/betagouv/ma-cantine/issues/7175)) ([5c45996](https://github.com/betagouv/ma-cantine/commit/5c459966fe296f425c27c027933fa8a998b676b8))


### Technique

* **deps:** bump django-magicauth à la v0.8 (et évite de puller à chaque fois depuis Github) ([#7182](https://github.com/betagouv/ma-cantine/issues/7182)) ([0b68edb](https://github.com/betagouv/ma-cantine/commit/0b68edbae180a3b5e6d55069fb3e0993da6c0ac8))

## [2026.50.2](https://github.com/betagouv/ma-cantine/compare/v2026.50.1...v2026.50.2) (2026-09-23)


### Améliorations

* **CI:** Backend: la faire tourner seulement si il y a eu des changements dans certains dossiers ([#7169](https://github.com/betagouv/ma-cantine/issues/7169)) ([fabbb23](https://github.com/betagouv/ma-cantine/commit/fabbb234ec3c1e2fcccf9da4095d7d4283044b2b))
* **CI:** Frontend: la faire tourner seulement si il y a eu des changements dans les dossiers frontend ([#7168](https://github.com/betagouv/ma-cantine/issues/7168)) ([d3952ec](https://github.com/betagouv/ma-cantine/commit/d3952ec78dfa148100ec0009c3497fe6b17984d3))
* **CI:** nouvelle CI dédiée à dbt ([#7162](https://github.com/betagouv/ma-cantine/issues/7162)) ([b5ca809](https://github.com/betagouv/ma-cantine/commit/b5ca809f2d7aea2937d19dc5fbfdc3cb263e1d08))
* **CI:** séparer les tests backend et frontend (parallel) ([#7160](https://github.com/betagouv/ma-cantine/issues/7160)) ([567cc15](https://github.com/betagouv/ma-cantine/commit/567cc153b939acd33c6f747b673bf404e750576f))
* **Télédéclaration:** redirige vers la page des justificatifs une fois la télédéclaration terminée ([#7164](https://github.com/betagouv/ma-cantine/issues/7164)) ([d38d593](https://github.com/betagouv/ma-cantine/commit/d38d593c1bf57245ff72c8632570121aae8ca900))
* **Télédéclarations:** au moment de télédéclarer, lancer `full_clean` (toutes nos validations) ([#7136](https://github.com/betagouv/ma-cantine/issues/7136)) ([b7cf127](https://github.com/betagouv/ma-cantine/commit/b7cf12731db5147cb924008bff40168a47fd807f))


### Corrections (bugs, typos...)

* **Achats:** API: augmente la taille de fichiers autorisés pour l'envoi d'une facture ([#7159](https://github.com/betagouv/ma-cantine/issues/7159)) ([1414cc5](https://github.com/betagouv/ma-cantine/commit/1414cc535bcddc0c9fa304e031e8f89c83426d57))


### Technique

* **Diagnostics:** réinitialiser à None si le calcul du pourcentage n'est pas possible ([#7167](https://github.com/betagouv/ma-cantine/issues/7167)) ([430113d](https://github.com/betagouv/ma-cantine/commit/430113d91a9db65513019c6fc71c81fc9b07611e))
* **Télédéclarations:** ajouter des tests sur label_group_sum & label_group_group_sum ([#7157](https://github.com/betagouv/ma-cantine/issues/7157)) ([9b031da](https://github.com/betagouv/ma-cantine/commit/9b031da6e803a0904769ede704dea77e7efaf5af))

## [2026.50.1](https://github.com/betagouv/ma-cantine/compare/v2026.50.0...v2026.50.1) (2026-09-22)


### Améliorations

* **Bandeaux:** ajoute le bandeau pour la loi UPSA ([#7155](https://github.com/betagouv/ma-cantine/issues/7155)) ([3ad0a9d](https://github.com/betagouv/ma-cantine/commit/3ad0a9d8e676d85835698dff7148762ff63dd924))
* **Email:** garde une adresse email unique contact@egalim.beta.gouv.fr ([#7154](https://github.com/betagouv/ma-cantine/issues/7154)) ([ddefd3a](https://github.com/betagouv/ma-cantine/commit/ddefd3aa409fa3386b6237c8394d6d1df07d2db3))

## [2026.50.0](https://github.com/betagouv/ma-cantine/compare/v2026.49.1...v2026.50.0) (2026-09-21)


### Nouveautés

* **Télédéclaration:** ajout du formulaire de la saisie détaillée ([#7098](https://github.com/betagouv/ma-cantine/issues/7098)) ([bdcfde9](https://github.com/betagouv/ma-cantine/commit/bdcfde93dbdee5f1ae2559ec4ecd7a02017de355))


### Améliorations

* **dbt:** mise à jour des cibles SPE (Économie 166, SPM 8, Justice PJ 94) ([#7143](https://github.com/betagouv/ma-cantine/issues/7143)) ([3b53f5a](https://github.com/betagouv/ma-cantine/commit/3b53f5a4c0573c538faf4977ad5ee5fc92e92ff2))
* **Diagnostics:** à partir de 2026, le cout_repas est calculé à partir du nouveau champ nombre_repas_an ([#7150](https://github.com/betagouv/ma-cantine/issues/7150)) ([1a50c80](https://github.com/betagouv/ma-cantine/commit/1a50c8012463ba59aaf645422246c5e8500de285))
* **Diagnostics:** API: renvoyer le champ cout_repas ([#7146](https://github.com/betagouv/ma-cantine/issues/7146)) ([08523cc](https://github.com/betagouv/ma-cantine/commit/08523cc37beaee456b5c7a0004ea190188bd2c59))
* **Télédéclaration:** mise à jour des pictos ([#7140](https://github.com/betagouv/ma-cantine/issues/7140)) ([36253e0](https://github.com/betagouv/ma-cantine/commit/36253e098a923beb318a7c813545918aa700fd1c))
* **Télédéclaration:** Volet approvisionnement: affiche les erreurs et les indicateurs de remplissage d'étape ([#7139](https://github.com/betagouv/ma-cantine/issues/7139)) ([ce8774a](https://github.com/betagouv/ma-cantine/commit/ce8774aa2bdf0be0fe13c4a5581eb2970e366877))


### Corrections (bugs, typos...)

* **Crisp:** remplace l'ancien domaine crisp par celui en .gouv ([#7142](https://github.com/betagouv/ma-cantine/issues/7142)) ([0dae655](https://github.com/betagouv/ma-cantine/commit/0dae6556c9916ff59b900d5b6ba5447cf20f0af8))
* **Date de campagne:** enregistre les informations dans un store dédié ([#7144](https://github.com/betagouv/ma-cantine/issues/7144)) ([6cc0e85](https://github.com/betagouv/ma-cantine/commit/6cc0e852144746d419e6b9a9c385ab68677475c7))
* **dbt:** lazy load dbtRunner pour éviter certaines erreurs dans nos tests ([#7145](https://github.com/betagouv/ma-cantine/issues/7145)) ([183613e](https://github.com/betagouv/ma-cantine/commit/183613e8dc8579f1b8574c58f6c30dab1c047fd2))
* **dbt:** rajouter un import dans les tests pour éviter des conflits avec freeze_time ([#7151](https://github.com/betagouv/ma-cantine/issues/7151)) ([e9eea55](https://github.com/betagouv/ma-cantine/commit/e9eea55992a3bb8c3844d18ea67f84626cd5124e))
* remplace "durable et de qualité" par EGalim ([#7141](https://github.com/betagouv/ma-cantine/issues/7141)) ([3a7e94e](https://github.com/betagouv/ma-cantine/commit/3a7e94eed88aae09af457414ce1862c5f4511275))
* **Tableau de bord:** corrige l'erreur de l'initialisation du store pour une page sans canteenId ([#7153](https://github.com/betagouv/ma-cantine/issues/7153)) ([f4aab3b](https://github.com/betagouv/ma-cantine/commit/f4aab3bfa1bbbc2fb4dcf93c1c9638831fa4da51))


### Technique

* **Télédéclarations:** enlever les qq règles de validations qui restaient encore dans le serializer ([#7135](https://github.com/betagouv/ma-cantine/issues/7135)) ([434d451](https://github.com/betagouv/ma-cantine/commit/434d45125162f5f0ea14f10c0255aea0f76e4b17))
* **Télédéclarations:** simplifier un peu la logique de saisie automatique (provenant des achats) (grâce au nouveau fichier de config) ([#7131](https://github.com/betagouv/ma-cantine/issues/7131)) ([95ab5f5](https://github.com/betagouv/ma-cantine/commit/95ab5f51399319570a00c8dbb8c344012b1cab68))
* **Utils:** ajouter une méthode `to_decimal` pour mieux gérer les calculs de pourcentages ([#7152](https://github.com/betagouv/ma-cantine/issues/7152)) ([8632406](https://github.com/betagouv/ma-cantine/commit/8632406ddaccebcf2bdaf863c5679fb05e4dfc6e))

## [2026.49.1](https://github.com/betagouv/ma-cantine/compare/v2026.49.0...v2026.49.1) (2026-09-16)


### Améliorations

* **Télédéclarations:** afficher dans l'admin seulement les champs correspondant à l'année et au type de TD ([#7128](https://github.com/betagouv/ma-cantine/issues/7128)) ([320e741](https://github.com/betagouv/ma-cantine/commit/320e741ef98ee863f184c86562f87b0286aa79cc))


### Corrections (bugs, typos...)

* **Accueil:** supprime la page accueil gestionnaire et ajoute des redirections ([#7122](https://github.com/betagouv/ma-cantine/issues/7122)) ([6adbfe2](https://github.com/betagouv/ma-cantine/commit/6adbfe2bd614c15cfffc9116a687c0c94623f44f))
* **Settings:** fix une typo dans nos CSP ([#7124](https://github.com/betagouv/ma-cantine/issues/7124)) ([8fa0f0e](https://github.com/betagouv/ma-cantine/commit/8fa0f0e9b66c0ce3d932c98ead91f29021d0ef7c))
* **Télédéclaration:** corrige le renvoit de None au lieu de l'année précédente pour la variable d'environnement ([#7125](https://github.com/betagouv/ma-cantine/issues/7125)) ([f0323e7](https://github.com/betagouv/ma-cantine/commit/f0323e79533cefc6c5c50394995260a6c1a69c4c))


### Technique

* **Cantines:** réduire la taille maximale de certains champs (name, siret, city, departement, region...) ([#7133](https://github.com/betagouv/ma-cantine/issues/7133)) ([1ac9061](https://github.com/betagouv/ma-cantine/commit/1ac9061b8099cdecd4117e2ce1a572163078283b))
* **gitignore:** exclure les fichiers .lock (xlsx ouvert avec LibreOffice) ([#7130](https://github.com/betagouv/ma-cantine/issues/7130)) ([3a5b39c](https://github.com/betagouv/ma-cantine/commit/3a5b39c6d8e44fb30376861d952b38bff5267502))
* **Télédéclarations:** stocker la logique des champs simplifié/détaillé/obligatoires par année dans un fichier dédié ([#7108](https://github.com/betagouv/ma-cantine/issues/7108)) ([47177a4](https://github.com/betagouv/ma-cantine/commit/47177a4861d918bbde842b2b35796de1b3d01cca))
* **Télédéclarations:** stocker la logique des labels/familles/groupes par année dans un fichier dédié ([#7129](https://github.com/betagouv/ma-cantine/issues/7129)) ([b180c7e](https://github.com/betagouv/ma-cantine/commit/b180c7e3a4a15dd746ea16de4d349b829efb3dac))
* **Tests:** Achats: FRANCE & EUROPE ne peuvent pas cohabiter, répare une erreur potentielle dans la génération de nos tests ([#7132](https://github.com/betagouv/ma-cantine/issues/7132)) ([38822d6](https://github.com/betagouv/ma-cantine/commit/38822d62acf9618fe6086651da9db88bd0e30417))
* **Vue3:** simplification de la gestion des liens de documentation ([#7126](https://github.com/betagouv/ma-cantine/issues/7126)) ([567f5dd](https://github.com/betagouv/ma-cantine/commit/567f5dda39f1ab2529380a7ea2ec55bc78f0e619))

## [2026.49.0](https://github.com/betagouv/ma-cantine/compare/v2026.48.0...v2026.49.0) (2026-09-11)


### Nouveautés

* **Établissement:** ajout de la page "Télédéclaration de l'année" ([#7020](https://github.com/betagouv/ma-cantine/issues/7020)) ([c99fc34](https://github.com/betagouv/ma-cantine/commit/c99fc34c7463fc161d41ee43aedc0568a4e0a3dc))
* **Télédéclaration:** affiche les erreurs du bilan ([#7096](https://github.com/betagouv/ma-cantine/issues/7096)) ([6c96b3e](https://github.com/betagouv/ma-cantine/commit/6c96b3e296a89a6e86e21cc085fb8b6ce4899d15))
* **Télédéclaration:** affiche les informations de la cantine ([#7038](https://github.com/betagouv/ma-cantine/issues/7038)) ([756958f](https://github.com/betagouv/ma-cantine/commit/756958f1d9fa73daabef40a530e636a7e021c84d))
* **Télédéclaration:** ajout de l'étape couverts annuels pour les cantines ([#7050](https://github.com/betagouv/ma-cantine/issues/7050)) ([985ca40](https://github.com/betagouv/ma-cantine/commit/985ca40fe1577a476c862b81445035bb822ec089))
* **Télédéclaration:** ajoute l'étape du récapitulatif avant de TD ([#7102](https://github.com/betagouv/ma-cantine/issues/7102)) ([4f07676](https://github.com/betagouv/ma-cantine/commit/4f0767673265747a4074f566175e655986d798d1))
* **Télédéclaration:** ajoute l'étape EGalim TD simplifiée ([#7053](https://github.com/betagouv/ma-cantine/issues/7053)) ([74ef06c](https://github.com/betagouv/ma-cantine/commit/74ef06ccf348677f6ce81de5d086cd9531b7db66))
* **Télédéclaration:** ajoute l'étape local et circuit court ([#7056](https://github.com/betagouv/ma-cantine/issues/7056)) ([13008fd](https://github.com/betagouv/ma-cantine/commit/13008fd5c5fff21a4720861c3bd682874bb885a0))
* **Télédéclaration:** ajoute l'étape origine ([#7055](https://github.com/betagouv/ma-cantine/issues/7055)) ([9ff7ab7](https://github.com/betagouv/ma-cantine/commit/9ff7ab7eb78db35a326291790a371232e29f2419))
* **Télédéclaration:** ajoute la sélection du mode de saisie ([#7051](https://github.com/betagouv/ma-cantine/issues/7051)) ([99b020a](https://github.com/betagouv/ma-cantine/commit/99b020a92bca715e62601ec855acb0a9afd28153))
* **Télédéclaration:** ajoute le récapitulatif des approvisionnements ([#7073](https://github.com/betagouv/ma-cantine/issues/7073)) ([c514cba](https://github.com/betagouv/ma-cantine/commit/c514cba471f14c881d7550b17b8dc5fb7924d671))
* **Télédéclaration:** écran récapitulatif des appros avec une télédéclaration enregistrée ([#7106](https://github.com/betagouv/ma-cantine/issues/7106)) ([e51e6b1](https://github.com/betagouv/ma-cantine/commit/e51e6b16f167e798a4b069e0a0a127aa3a9c7aa7))
* **Télédéclaration:** met en place la création, modification et l'enregistrement du bilan ([#7043](https://github.com/betagouv/ma-cantine/issues/7043)) ([2a8d67f](https://github.com/betagouv/ma-cantine/commit/2a8d67f5a058159f90247206218d0c6bc1d98de0))
* **Télédéclaration:** met en place la structure du tunnel ([#7034](https://github.com/betagouv/ma-cantine/issues/7034)) ([3f47d24](https://github.com/betagouv/ma-cantine/commit/3f47d240f6b258944a5ddb481ae537ce81acd57e))


### Améliorations

* **Télédéclaration:** affiche la page uniquement en période de TD ([#7120](https://github.com/betagouv/ma-cantine/issues/7120)) ([31fa5fe](https://github.com/betagouv/ma-cantine/commit/31fa5fecaf5baa01f3c8ba698f13d75c02203e30))
* **Télédéclaration:** diverses améliroations d'UX ou de code ([#7115](https://github.com/betagouv/ma-cantine/issues/7115)) ([81d049b](https://github.com/betagouv/ma-cantine/commit/81d049bb0cc62baf9c2c264b7676749f31df651d))
* **Télédéclaration:** récupère et affiche les informations d'achats de la cantine pour l'année de la TD ([#7037](https://github.com/betagouv/ma-cantine/issues/7037)) ([649298b](https://github.com/betagouv/ma-cantine/commit/649298bfd0485378e02c06b4167d0340ba304a97))
* **Télédéclaration:** refactoring de la gestion des stores nécessaires pour la td ([#7059](https://github.com/betagouv/ma-cantine/issues/7059)) ([af2e0e8](https://github.com/betagouv/ma-cantine/commit/af2e0e827d05c67f47be1d90101232a7c0b9807e))
* **Télédéclaration:** réorganise les pages et les étapes du tunnel pour le volet approvisionnement ([#7057](https://github.com/betagouv/ma-cantine/issues/7057)) ([523995e](https://github.com/betagouv/ma-cantine/commit/523995e94123ce2846a81ff167d87cb6f0ad1a3c))


### Corrections (bugs, typos...)

* **Télédéclaration:** met à jour l'endpoint pour récupérer les montants d'achats par année ([#7054](https://github.com/betagouv/ma-cantine/issues/7054)) ([7af0c87](https://github.com/betagouv/ma-cantine/commit/7af0c8793a2b9f8c09567b718f09d5bea51fb463))


### Technique

* **Télédéclaration:** supprime la variable d'env frontend ENABLE_TELEDECLARATION ([#6989](https://github.com/betagouv/ma-cantine/issues/6989)) ([dbef342](https://github.com/betagouv/ma-cantine/commit/dbef3423361f42cc41509b3fb5d7139558585595))

## [2026.48.0](https://github.com/betagouv/ma-cantine/compare/v2026.47.1...v2026.48.0) (2026-09-11)


### Nouveautés

* **dbt:** création du projet dbt et de modèles pour metabase ([#6421](https://github.com/betagouv/ma-cantine/issues/6421)) ([64c10d0](https://github.com/betagouv/ma-cantine/commit/64c10d0842b863629a9bb18f2d01399924ebc3a5))
* **dbt:** tâche asynchrone pour lancer toutes les nuits ([#7118](https://github.com/betagouv/ma-cantine/issues/7118)) ([5964ad0](https://github.com/betagouv/ma-cantine/commit/5964ad090b8aba73eca168bf6aad7cc146398fc2))


### Améliorations

* **Diagnostics:** Admin: empecher la création ([#7109](https://github.com/betagouv/ma-cantine/issues/7109)) ([b06ecd7](https://github.com/betagouv/ma-cantine/commit/b06ecd72f0bed92f123fa816fdcfc5607f72637e))
* **SEO:** ajouter un `robots.txt` pour s'assurer que les moteurs de recherche n'indexent pas staging & demo ([#7099](https://github.com/betagouv/ma-cantine/issues/7099)) ([fde1f81](https://github.com/betagouv/ma-cantine/commit/fde1f8163d726670845c41622a845c6b3d42436e))
* **SEO:** mettre en cache le `sitemap.xml` 1 jour (au lieu de 1 heure) ([#7111](https://github.com/betagouv/ma-cantine/issues/7111)) ([b3cdeca](https://github.com/betagouv/ma-cantine/commit/b3cdeca863ee1674766cd34324d077593c87efca))
* **SEO:** quelques ajustements sur notre sitemap (moins de cantines, fréquence 'weekly' au lieu de 'monthly') ([#7100](https://github.com/betagouv/ma-cantine/issues/7100)) ([5588849](https://github.com/betagouv/ma-cantine/commit/5588849bf65101bcc8daaad3a2daacbdb56a8cf6))
* **Télédéclaration:** variable d'environment pour permettre d'override l'année (pour nos tests) ([#7119](https://github.com/betagouv/ma-cantine/issues/7119)) ([0b239c4](https://github.com/betagouv/ma-cantine/commit/0b239c4ac67c9f17c931df9f403a3f3583b8741f))
* **Utilisateurs:** Inscription: ne pas autoriser les adresses emails 'jetables' (e.g. yopmail) ([#7060](https://github.com/betagouv/ma-cantine/issues/7060)) ([c2709d4](https://github.com/betagouv/ma-cantine/commit/c2709d4b9c78061d97113b6858f2aad270ebd002))


### Technique

* **Cache:** créer une fonction `get_or_set_cache` pour simplifier le code ([#7116](https://github.com/betagouv/ma-cantine/issues/7116)) ([79b6af1](https://github.com/betagouv/ma-cantine/commit/79b6af18559f4f05d03bc94dbb11f249490bcc5b))
* **dbt:** ajouter sqlfluff (linting) et le lancer à chaque commit ([#7117](https://github.com/betagouv/ma-cantine/issues/7117)) ([6d7d4d7](https://github.com/betagouv/ma-cantine/commit/6d7d4d73d91a89c8537e92b78fb1fb6f1d30f6f4))
* **IA:** remplacer Github Copilot instructions par AGENTS.md (et simlink CLAUDE.md) ([#7112](https://github.com/betagouv/ma-cantine/issues/7112)) ([7508546](https://github.com/betagouv/ma-cantine/commit/75085461567aca6129d4d236f9738597d9a34afc))
* **SEO:** bouger la view robots dans une class dédiée ([#7114](https://github.com/betagouv/ma-cantine/issues/7114)) ([6b4ac21](https://github.com/betagouv/ma-cantine/commit/6b4ac214eac360943b6839e81793a17195cf81d3))
* **SEO:** bouger la view sitemap dans une class dédiée ([#7113](https://github.com/betagouv/ma-cantine/issues/7113)) ([3ce40ce](https://github.com/betagouv/ma-cantine/commit/3ce40ce23cbf492c8eaa735f9016054898ea9679))
* **Télédéclaration:** bouger CAMPAIGN_DATES dans un nouveau fichier dédié ([#7103](https://github.com/betagouv/ma-cantine/issues/7103)) ([c387375](https://github.com/betagouv/ma-cantine/commit/c387375d08dc6e87e2fa7c6f14cebabf444bb530))
* **Télédéclaration:** faire la validation du champ year sur CAMPAIGN_DATES ([#7104](https://github.com/betagouv/ma-cantine/issues/7104)) ([b3f5925](https://github.com/betagouv/ma-cantine/commit/b3f5925df7986bcd4d22099ec1e00cb9df8d9f24))

## [2026.47.1](https://github.com/betagouv/ma-cantine/compare/v2026.47.0...v2026.47.1) (2026-09-07)


### Améliorations

* **Accueil:** supprime les redirections automatiques ([#7087](https://github.com/betagouv/ma-cantine/issues/7087)) ([6808d1c](https://github.com/betagouv/ma-cantine/commit/6808d1c4d8a7d55c7d98f277d3cbb200823ec440))
* **Diagnostics:** Règles métiers: s'assurer que les nouveaux valeur_label sont toujours supérieur à chaque valeur_famille_label & à la somme des valeur_famille_label ([#7030](https://github.com/betagouv/ma-cantine/issues/7030)) ([7d3e9c6](https://github.com/betagouv/ma-cantine/commit/7d3e9c6d0eb6c2f49d4fc2bbbc406a58507e3af0))
* **Télédéclaration:** CAMPAIGN_DATES: rajouter les dates APPROXIMATIVES de 2026 (on en a besoin pour nos tests) ([#7011](https://github.com/betagouv/ma-cantine/issues/7011)) ([ee3c79a](https://github.com/betagouv/ma-cantine/commit/ee3c79a823dcd12d378564c25b60e801e0c614d7))


### Corrections (bugs, typos...)

* **Gaspillage Alimentaire:** corrige la redirection ([#7086](https://github.com/betagouv/ma-cantine/issues/7086)) ([5435325](https://github.com/betagouv/ma-cantine/commit/5435325b36033f1c3b875a822e46c17f56c5c19d))
* **Utilisateurs:** Admin: corrige l'erreur 500 (suite à [#7058](https://github.com/betagouv/ma-cantine/issues/7058)) ([#7091](https://github.com/betagouv/ma-cantine/issues/7091)) ([74c246f](https://github.com/betagouv/ma-cantine/commit/74c246fca05c67f20c683ec69ea8dbbcf35f1c05))


### Technique

* **Backend:** bouger la logique camelize dans un fichier dédié (et gérer des strings) (et ajouter des tests) ([#7097](https://github.com/betagouv/ma-cantine/issues/7097)) ([30070c7](https://github.com/betagouv/ma-cantine/commit/30070c7ea723539c1cb454502e496f361e6b1b38))
* **Backend:** bouger la logique pillow/images dans un fichier dédié (et ajouter des tests) ([#7095](https://github.com/betagouv/ma-cantine/issues/7095)) ([1356f5d](https://github.com/betagouv/ma-cantine/commit/1356f5d80af6bad04c0fa088b3f6d2f83443abba))
* **deps:** Backend: ajouter pip-audit pour voir les packets à mettre à jour en priorité ([#7092](https://github.com/betagouv/ma-cantine/issues/7092)) ([d1b9312](https://github.com/betagouv/ma-cantine/commit/d1b931220a05e5fffe42cfc7e7fb33e62a2a88de))
* **deps:** Backend: mise à jour des dépendances ([#7093](https://github.com/betagouv/ma-cantine/issues/7093)) ([7a40088](https://github.com/betagouv/ma-cantine/commit/7a40088190a11523a9c67f87267323638ecf2f39))
* **deps:** migre les frontend sur django-vite (enlève django-vite-plugin & webpack) ([#7084](https://github.com/betagouv/ma-cantine/issues/7084)) ([aa2cb7a](https://github.com/betagouv/ma-cantine/commit/aa2cb7aaf7c663b2fb43bd79ddeba1c5171d0537))

## [2026.47.0](https://github.com/betagouv/ma-cantine/compare/v2026.46.0...v2026.47.0) (2026-09-04)


### Nouveautés

* **Admin:** mettre en place du 2FA (connexion seulement possible grâce à un TOTP) 🔒 ([#7040](https://github.com/betagouv/ma-cantine/issues/7040)) ([1253be3](https://github.com/betagouv/ma-cantine/commit/1253be30efee9866d710ce8fa66b1b64d3c7a4b5))


### Améliorations

* **Établissement:** ajoute un bandeau d'information sur la nouvelle page ([#7048](https://github.com/betagouv/ma-cantine/issues/7048)) ([d087d9d](https://github.com/betagouv/ma-cantine/commit/d087d9de5a74d1e07d2099efc3257690c5ac8791))
* **Utilisateurs:** Admin: indiquer si l'utilisateur a un "TOTP Device" ([#7058](https://github.com/betagouv/ma-cantine/issues/7058)) ([d96c839](https://github.com/betagouv/ma-cantine/commit/d96c839d2c857782267e3fe2552c93c30131f810))
* **Utilisateurs:** Admin: pouvoir filtrer par 'email confirmé', 'super-utilisateur' et 'groups' ([#7080](https://github.com/betagouv/ma-cantine/issues/7080)) ([9a59b81](https://github.com/betagouv/ma-cantine/commit/9a59b8185a3677048c3640ceaedbbe2e49a4ea28))
* **Utilisateurs:** seul les utilisateurs staff peuvent avoir un 2FA. Les utilisateurs superuser doivent être staff ([#7046](https://github.com/betagouv/ma-cantine/issues/7046)) ([456dcb8](https://github.com/betagouv/ma-cantine/commit/456dcb8b6d3b237b062cb35581646207cc399926))


### Corrections (bugs, typos...)

* **Utilisateurs:** Inscription: répare la façon d'empecher qu'un email soit utilisé comme username (security alert) ([#7081](https://github.com/betagouv/ma-cantine/issues/7081)) ([f689470](https://github.com/betagouv/ma-cantine/commit/f689470b1c7ef6af5d6d633e4c51ccedf4426b45))


### Technique

* **Admin:** restreindre le 2FA aux seuls superuser (v1) ([#7044](https://github.com/betagouv/ma-cantine/issues/7044)) ([b4f6f95](https://github.com/betagouv/ma-cantine/commit/b4f6f95c755a57c5ea1352af46ff6f8ba5e54db2))
* **deps:** bump djangorestframework from 3.16.1 to 3.17.2 ([#7076](https://github.com/betagouv/ma-cantine/issues/7076)) ([8b6cc19](https://github.com/betagouv/ma-cantine/commit/8b6cc1953434f0ddc1f90e33291839a56c5be1a7))
* **deps:** mets à jour des dépendances du frontend vue2 ([#7083](https://github.com/betagouv/ma-cantine/issues/7083)) ([9ab722b](https://github.com/betagouv/ma-cantine/commit/9ab722b87fcab6ad80c21215b25e109a3bcc4a9c))
* **deps:** mise à jour des packages frontend vue3 ([#7074](https://github.com/betagouv/ma-cantine/issues/7074)) ([7f694f8](https://github.com/betagouv/ma-cantine/commit/7f694f8fcbdd1b6d2f4861d297703ae189b35269))

## [2026.46.0](https://github.com/betagouv/ma-cantine/compare/v2026.45.0...v2026.46.0) (2026-08-19)


### Nouveautés

* **Diagnostics:** nouveaux champs valeur_*famille*_aocaop, valeur_*famille*_igp & valeur_*famille*_stg ([#7021](https://github.com/betagouv/ma-cantine/issues/7021)) ([39738e7](https://github.com/betagouv/ma-cantine/commit/39738e7d5eea63e2918ea175496c71afff929cfb))
* **Diagnostics:** nouveaux champs valeur_france, valeur_europe, valeur_circuit_court & valeur_local ([#7019](https://github.com/betagouv/ma-cantine/issues/7019)) ([31c5616](https://github.com/betagouv/ma-cantine/commit/31c561636454978db1f2264e53d0cefd70090320))


### Corrections (bugs, typos...)

* **Stockage:** répare la config S3 suite à la mise à jour de boto3 ([#7028](https://github.com/betagouv/ma-cantine/issues/7028)) ([f7a09d8](https://github.com/betagouv/ma-cantine/commit/f7a09d80a6535c173f0cba720f10ec70f9ce24ed))
* **Stockage:** répare la config S3 suite à la mise à jour de boto3 (v2) ([#7039](https://github.com/betagouv/ma-cantine/issues/7039)) ([0a56f39](https://github.com/betagouv/ma-cantine/commit/0a56f3912643e31eb389c85a0fd6d13498444c52))


### Technique

* **Achats:** API: petit ménage sur l'endpoint `/summary` ([#7024](https://github.com/betagouv/ma-cantine/issues/7024)) ([835d2b7](https://github.com/betagouv/ma-cantine/commit/835d2b77aa620072428a17348f88264402ec8166))
* **Achats:** API: spliter l'endpoint `/summary` en 2 (avec et sans year) ([#7042](https://github.com/betagouv/ma-cantine/issues/7042)) ([2997988](https://github.com/betagouv/ma-cantine/commit/2997988bbc6cb00531c0bc6b6f6c1d637c932afa))
* **Diagnostics:** API: ajouter un serializer à l'endpoint `/recap` (et mieux documenter) ([#7023](https://github.com/betagouv/ma-cantine/issues/7023)) ([04aa3d9](https://github.com/betagouv/ma-cantine/commit/04aa3d9692665cabdbbe5730dc4aeee0a6219965))
* **Settings:** séparer les INSTALLED_APPS en 3 : django, third party & local ([#7033](https://github.com/betagouv/ma-cantine/issues/7033)) ([2f4012d](https://github.com/betagouv/ma-cantine/commit/2f4012d2715520b1304cac20a2b736a84bd2cbd2))
* **Télédéclaration:** CAMPAIGN_DATES: pour chaque année, ajouter un `legifrance_url` (lien vers l'arrêté correspondant) ([#7014](https://github.com/betagouv/ma-cantine/issues/7014)) ([dc5c07d](https://github.com/betagouv/ma-cantine/commit/dc5c07d5703b4634256a583bf2aa2caf653aa7b0))

## [2026.45.0](https://github.com/betagouv/ma-cantine/compare/v2026.44.0...v2026.45.0) (2026-08-14)


### Nouveautés

* **Établissement:** ajoute de la page "Toutes mes télédéclarations" ([#6907](https://github.com/betagouv/ma-cantine/issues/6907)) ([8f69034](https://github.com/betagouv/ma-cantine/commit/8f6903404b311a27eec00a4efac568ba385222f8))
* **Établissement:** ajoute la page "Cantine du groupe" ([#6906](https://github.com/betagouv/ma-cantine/issues/6906)) ([3542588](https://github.com/betagouv/ma-cantine/commit/35425889a3e7a1cae5658db5db820e96db7da234))
* **Établissement:** ajoute la page "Ma page publique" ([#6921](https://github.com/betagouv/ma-cantine/issues/6921)) ([d621334](https://github.com/betagouv/ma-cantine/commit/d6213348df473e904215580ebe8d932f65c3b450))
* **Établissement:** ajoute la page "Mes informations" ([#6902](https://github.com/betagouv/ma-cantine/issues/6902)) ([3594afe](https://github.com/betagouv/ma-cantine/commit/3594afe36fbe544be5b202a9d5688247ba87a577))
* **Établissement:** utilise le nouvel endpoint api pour récupérer les justificatifs de TD ([#6983](https://github.com/betagouv/ma-cantine/issues/6983)) ([14df6ba](https://github.com/betagouv/ma-cantine/commit/14df6baf338818f96c17ccfaf98a3dc8ef0c75f9))
* **Gestionnaires:** ajoute la page "Mes gestionnaires" ([#6909](https://github.com/betagouv/ma-cantine/issues/6909)) ([f8b929c](https://github.com/betagouv/ma-cantine/commit/f8b929ca4e65e49ffbbd9da3815499473dcee35e))
* **Mes bilans:** création de la structure de page ([#6900](https://github.com/betagouv/ma-cantine/issues/6900)) ([5a0146d](https://github.com/betagouv/ma-cantine/commit/5a0146d360aac8107a6b9283c6992ab3e11d486a))


### Améliorations

* **Établissement:** accessibilité ([#6948](https://github.com/betagouv/ma-cantine/issues/6948)) ([ea7a405](https://github.com/betagouv/ma-cantine/commit/ea7a405f546bfed6812e3f65d96a2f1f7a0703f1))
* **Établissement:** affiche les champs en erreur ([#6934](https://github.com/betagouv/ma-cantine/issues/6934)) ([c7d0aa3](https://github.com/betagouv/ma-cantine/commit/c7d0aa3b0beed36be7919db94b5f8b65ffe25bf2))
* **Établissement:** création d'un store et du router pour gérer le layout ([#6959](https://github.com/betagouv/ma-cantine/issues/6959)) ([836d937](https://github.com/betagouv/ma-cantine/commit/836d9373f4be2615485da1f1a52640eee44a3bb3))
* **Établissement:** déplace le champ "publicationComment" de "Ma page publique" à "Mes informations" ([#6987](https://github.com/betagouv/ma-cantine/issues/6987)) ([890c336](https://github.com/betagouv/ma-cantine/commit/890c336ab50c4c3c120098c56fc5c92ebb8be9f5))
* **Établissement:** remplace la page "Gérer mon établissement" pour la nouvelle page "Informations" ([#6905](https://github.com/betagouv/ma-cantine/issues/6905)) ([dd51426](https://github.com/betagouv/ma-cantine/commit/dd51426d1586f93b06a685267d17ecaf2ba3f004))
* **Etablissement:** renomme les composants et personnalise la sidebar pour suivre les maquettes ([#6903](https://github.com/betagouv/ma-cantine/issues/6903)) ([c347ecc](https://github.com/betagouv/ma-cantine/commit/c347ecc671f1a44f02acb9bf19b107bdbd7fc64d))
* **Établissement:** responsive ([#6947](https://github.com/betagouv/ma-cantine/issues/6947)) ([8f5cb57](https://github.com/betagouv/ma-cantine/commit/8f5cb570c4983b0fb583aa28921ddf709818da94))
* **Établissement:** supprime l'ancienne page et tout le code lié ([#6946](https://github.com/betagouv/ma-cantine/issues/6946)) ([68b3093](https://github.com/betagouv/ma-cantine/commit/68b3093fe6f1b4f75162b71b9027896261fad1ce))
* **Établissement:** utilise le nouvel endpoint pour récupérer les gestionnaires et les invitations de la cantine ([#6951](https://github.com/betagouv/ma-cantine/issues/6951)) ([21ffb4e](https://github.com/betagouv/ma-cantine/commit/21ffb4e84040a2ee64743ae80edc2ce4309e90f2))
* **Établissement:** utilise les endpoints API dédiés pour mettre à jour le logo ([#6953](https://github.com/betagouv/ma-cantine/issues/6953)) ([96d5a47](https://github.com/betagouv/ma-cantine/commit/96d5a47ab7d0e7983cf3be7def16cfb8a2d6f778))
* **Établissement:** utilise les enpoints dédiés pour mettre à jour les images de la cantine ([#6954](https://github.com/betagouv/ma-cantine/issues/6954)) ([4d354f2](https://github.com/betagouv/ma-cantine/commit/4d354f22b48b26c629f83e54cffc55d9884fba6e))
* **Tableau:** rend l'affichage de la pagination dynamique ([#6950](https://github.com/betagouv/ma-cantine/issues/6950)) ([cb8c15e](https://github.com/betagouv/ma-cantine/commit/cb8c15ef443cb1d72432ee4c07c63df51b283d48))


### Corrections (bugs, typos...)

* **Établissement:** corrige le nom du composant pour respecter la case ([#6984](https://github.com/betagouv/ma-cantine/issues/6984)) ([73bc1c0](https://github.com/betagouv/ma-cantine/commit/73bc1c070734c9957fa2f96a1f72a54178870e0e))
* **Établissement:** corrige le tag "groupe" ([#6988](https://github.com/betagouv/ma-cantine/issues/6988)) ([f673f25](https://github.com/betagouv/ma-cantine/commit/f673f25127951ec03dfdb7ebbc6f35273a8ff58d))
* **Établissement:** différents correctifs et améliorations ([#6955](https://github.com/betagouv/ma-cantine/issues/6955)) ([1fae136](https://github.com/betagouv/ma-cantine/commit/1fae136f8669e92b885c36398db42caa117ec5f0))
* **Établissements:** petite correction de typo et style ([#7016](https://github.com/betagouv/ma-cantine/issues/7016)) ([a18f084](https://github.com/betagouv/ma-cantine/commit/a18f0849747ba2c13f7a33b54cf71286ce2b8f1c))
* **Pages Établissements:** diverses corrections et améliorations suite au recettage de l'équipe déploiement ([#7013](https://github.com/betagouv/ma-cantine/issues/7013)) ([5e9304f](https://github.com/betagouv/ma-cantine/commit/5e9304fee6dc4ba1c0aa32ecdef025e021d34faf))
* **Toutes les télédéclarations:** corrige décalage alignement ([#7017](https://github.com/betagouv/ma-cantine/issues/7017)) ([0ae0f3b](https://github.com/betagouv/ma-cantine/commit/0ae0f3b25fa00fa768c8eb69ed8cabd877cfb05b))

## [2026.44.0](https://github.com/betagouv/ma-cantine/compare/v2026.43.0...v2026.44.0) (2026-08-14)


### Nouveautés

* **Diagnostic:** nouveaux champs valeur_*famille* ([#7005](https://github.com/betagouv/ma-cantine/issues/7005)) ([b317916](https://github.com/betagouv/ma-cantine/commit/b31791670cb6d20544f9a8407abf443408c94346))
* **Diagnostics:** API: nouvel endpoint /check qui renvoi des infos (is_filled, errors) ([#6991](https://github.com/betagouv/ma-cantine/issues/6991)) ([64a8b31](https://github.com/betagouv/ma-cantine/commit/64a8b3138ffd6db791578c83598ae2627e9fa0ef))
* **Diagnostics:** nouveau champ `nombre_repas_an` (obligatoire à partir de 2026) ([#7010](https://github.com/betagouv/ma-cantine/issues/7010)) ([22dccdb](https://github.com/betagouv/ma-cantine/commit/22dccdb6a730fc023551f5b3b87ca8c1a9238c73))
* **Diagnostics:** nouveaux champs valeur_*famille*_europe ([#7006](https://github.com/betagouv/ma-cantine/issues/7006)) ([3a5bc64](https://github.com/betagouv/ma-cantine/commit/3a5bc6487e5202f143213957c6cc71173d4b7988))


### Améliorations

* **Diagnostics:** Règle métier: s'assurer que le télédéclarant fait partie des gestionnaires ([#7004](https://github.com/betagouv/ma-cantine/issues/7004)) ([0df1585](https://github.com/betagouv/ma-cantine/commit/0df158516a94c3633acacb8667ac6690c661855e))
* **Diagnostics:** Règles métiers: s'assurer que valeur_famille est toujours supérieur à chaque valeur_famille_label & à la somme des valeur_famille_label ([#7007](https://github.com/betagouv/ma-cantine/issues/7007)) ([3ea6261](https://github.com/betagouv/ma-cantine/commit/3ea62619f9e920f3bb342489da0cd347caa4e164))
* **Diagnostics:** Règles métiers: s'assurer que valeur_famille_bio est toujours supérieur ou égale à valeur_famille_bio_dont_commerce_equitable ([#7012](https://github.com/betagouv/ma-cantine/issues/7012)) ([bd98cfa](https://github.com/betagouv/ma-cantine/commit/bd98cfab2ee5a1f9c2848e233a358e76e658b70a))


### Technique

* **Achats:** EUROPE: renomme le label à 'Origine UE (hors France)' ([#7009](https://github.com/betagouv/ma-cantine/issues/7009)) ([d890662](https://github.com/betagouv/ma-cantine/commit/d890662c7eac4ff07f1729bbb117395de0b32d81))
* **Tests:** API: homogénéiser les tests suite à beaucoup de changements ([#6944](https://github.com/betagouv/ma-cantine/issues/6944)) ([014349c](https://github.com/betagouv/ma-cantine/commit/014349c6c7024225647ba1382d127534dc205b6d))

## [2026.43.0](https://github.com/betagouv/ma-cantine/compare/v2026.42.0...v2026.43.0) (2026-08-10)


### Nouveautés

* **Diagnostics:** API: nouvel endpoint pour récupérer 1 de ses bilans ([#6990](https://github.com/betagouv/ma-cantine/issues/6990)) ([1dc85eb](https://github.com/betagouv/ma-cantine/commit/1dc85eb776d487c8efc2214064346b02f026d7e4))


### Technique

* **deps:** bump django from 5.2.14 to 5.2.16 ([#6997](https://github.com/betagouv/ma-cantine/issues/6997)) ([ae560f6](https://github.com/betagouv/ma-cantine/commit/ae560f65b21f98bf9de36109036ff9c2539cfc1b))
* **deps:** bump xhtml2pdf from 0.2.16 to 0.2.17 ([#6996](https://github.com/betagouv/ma-cantine/issues/6996)) ([6c99757](https://github.com/betagouv/ma-cantine/commit/6c99757fc31e9bf523de76a2217bbfae7838b3e1))
* **deps:** faire le ménage dans notre pyproject : enlever les dépendances transitives ([#6791](https://github.com/betagouv/ma-cantine/issues/6791)) ([6773383](https://github.com/betagouv/ma-cantine/commit/67733831580959386e819601ea65ef43c82c3759))
* **deps:** faire le ménage dans notre pyproject : mettre les dev dependencies dans un groupe séparé ([#6985](https://github.com/betagouv/ma-cantine/issues/6985)) ([fd757a2](https://github.com/betagouv/ma-cantine/commit/fd757a2b7c042e3d1f5d64f5cf4657d6bc2de8aa))

## [2026.42.0](https://github.com/betagouv/ma-cantine/compare/v2026.41.0...v2026.42.0) (2026-08-03)


### Nouveautés

* **Bilans:** API: nouvel endpoint pour récupérer la liste 'recap' des bilans ([#6975](https://github.com/betagouv/ma-cantine/issues/6975)) ([2002b76](https://github.com/betagouv/ma-cantine/commit/2002b764999410c49bf66012f15d72a5ce6b568a))


### Améliorations

* **Achats:** Admin: fieldset & nouveau bouton "Restaurer" (si l'achat est archivé) ([#6979](https://github.com/betagouv/ma-cantine/issues/6979)) ([91d19e6](https://github.com/betagouv/ma-cantine/commit/91d19e69e2c30e953cf01effa24db15d4e5c237a))
* **Badges:** remplace par les nouveaux coloris ([#6982](https://github.com/betagouv/ma-cantine/issues/6982)) ([942b031](https://github.com/betagouv/ma-cantine/commit/942b0318e9430da38054e2a1e9d28f6f1da5bf33))
* **Bilans:** API: nouvel endpoint pour récupérer la liste de ses bilans ([#6974](https://github.com/betagouv/ma-cantine/issues/6974)) ([5c8bf8a](https://github.com/betagouv/ma-cantine/commit/5c8bf8adac2e1d268f78590486be2b97f2e4274b))
* **Cantines:** Admin: remettre le bouton 'Supprimer' (cela va l'archiver) + nouveau bouton "Restaurer" (si la cantine est archivée) ([#6952](https://github.com/betagouv/ma-cantine/issues/6952)) ([d3daefd](https://github.com/betagouv/ma-cantine/commit/d3daefd1b0cc475ccf6a49f08e6a0f93ff9595e0))
* **TD:** PDF: ouvrir les justificatifs aux TD générées à partir de celle du groupe [1TD1Site] ([#6958](https://github.com/betagouv/ma-cantine/issues/6958)) ([e9c1d2d](https://github.com/betagouv/ma-cantine/commit/e9c1d2dc0eb9cdbcfbb6a977fac3221d7227d57d))


### Corrections (bugs, typos...)

* **Trouver une cantine:** corrige la recherche par commune et siren ([#6976](https://github.com/betagouv/ma-cantine/issues/6976)) ([879a5b7](https://github.com/betagouv/ma-cantine/commit/879a5b72f0cc3c057752c1b830af43d317d3e07d))


### Technique

* **Bilans:** API: renvoyer des champs supplémentaire + ajouter de la pagination sur le nouvel endpoint 'liste' ([#6981](https://github.com/betagouv/ma-cantine/issues/6981)) ([242110f](https://github.com/betagouv/ma-cantine/commit/242110f30885391ed964bb6322a24df3fb2f6ec5))

## [2026.41.0](https://github.com/betagouv/ma-cantine/compare/v2026.40.2...v2026.41.0) (2026-07-29)


### Nouveautés

* **Cantines:** API: endpoint dédié à la récupération, l'upload et la suppression de logo ([#6933](https://github.com/betagouv/ma-cantine/issues/6933)) ([283c05e](https://github.com/betagouv/ma-cantine/commit/283c05ecf0b10bbfa6e85c2e8183497bfc4567ba))
* **Cantines:** API: nouvel endpoint /check qui renvoi des infos (is_filled, errors) ([#6914](https://github.com/betagouv/ma-cantine/issues/6914)) ([7bf5256](https://github.com/betagouv/ma-cantine/commit/7bf525692285d0f748f71fd49dd18addab23143a))
* **Cantines:** API: nouvel endpoint pour ajouter 1 image ([#6929](https://github.com/betagouv/ma-cantine/issues/6929)) ([e6910e3](https://github.com/betagouv/ma-cantine/commit/e6910e334abac79552a36379fe929172c609f820))
* **Cantines:** API: nouvel endpoint pour récupérer (seulement) la liste des demandes d'ajouts de gestionnaires ([#6919](https://github.com/betagouv/ma-cantine/issues/6919)) ([4f33fa3](https://github.com/betagouv/ma-cantine/commit/4f33fa39ea5f7e8b0fd732aa3adffa8903f2e272))
* **Cantines:** API: nouvel endpoint pour récupérer (seulement) la liste des gestionnaires ([#6918](https://github.com/betagouv/ma-cantine/issues/6918)) ([e06b1e8](https://github.com/betagouv/ma-cantine/commit/e06b1e8101678ee30456429b36503a4bb10bce49))
* **Cantines:** API: nouvel endpoint pour récupérer (seulement) la liste des images ([#6920](https://github.com/betagouv/ma-cantine/issues/6920)) ([df6ce9a](https://github.com/betagouv/ma-cantine/commit/df6ce9ab213f0aed7b8ca0a6c3542b67da665303))
* **Cantines:** API: nouvel endpoint pour récupérer & modifier 1 image ([#6935](https://github.com/betagouv/ma-cantine/issues/6935)) ([34be285](https://github.com/betagouv/ma-cantine/commit/34be28580f90b9185534e942dec5289d8ddb2bd7))
* **Cantines:** API: nouvel endpoint pour supprimer 1 image ([#6930](https://github.com/betagouv/ma-cantine/issues/6930)) ([d6e2040](https://github.com/betagouv/ma-cantine/commit/d6e20406a9a3b6f249c9b2abd0fb5857c76ecd64))


### Améliorations

* **Cantines:** Images: ajout d'un champ pour tracker les dates de création & modification ([#6931](https://github.com/betagouv/ma-cantine/issues/6931)) ([62c4a96](https://github.com/betagouv/ma-cantine/commit/62c4a9601a06ade3ea2043e8848139233ac1a81c))


### Technique

* **Achats:** API: permettre de sauvegarder ou supprimer une facture sur un achat 'non valide' ([#6945](https://github.com/betagouv/ma-cantine/issues/6945)) ([11bdb09](https://github.com/betagouv/ma-cantine/commit/11bdb09f8880608379ca3debc60100bff1233948))
* **Achats:** Facture: simplifier les serializer ([#6949](https://github.com/betagouv/ma-cantine/issues/6949)) ([e9a9606](https://github.com/betagouv/ma-cantine/commit/e9a9606958a5535fe076152535b6faa35d624807))
* **Achats:** permettre d'ignorer les validations on delete grâce à skip_validations ([#6937](https://github.com/betagouv/ma-cantine/issues/6937)) ([06ab83a](https://github.com/betagouv/ma-cantine/commit/06ab83af0e452a7b4e6278b9f67291e9471cd004))
* **Achats:** permettre d'ignorer les validations on save grâce à skip_validations ([#6936](https://github.com/betagouv/ma-cantine/issues/6936)) ([6dab803](https://github.com/betagouv/ma-cantine/commit/6dab803ff80dc49ca3312caeb6da2f55eccb595e))
* **API:** pointer vers l'app OAuth2 définie dans les settings ([#6928](https://github.com/betagouv/ma-cantine/issues/6928)) ([4b5103d](https://github.com/betagouv/ma-cantine/commit/4b5103d7b9f696f43e7c5273b2992d5a86db789b))
* **Cantines:** Logo: nouvelle property + affichage dans l'admin ([#6932](https://github.com/betagouv/ma-cantine/issues/6932)) ([74b8b24](https://github.com/betagouv/ma-cantine/commit/74b8b242680d08fdd7dcec1717261e4b73983173))
* **TD:** nouveau queryset 'has_invalid_reason' pour facilement exclure les TD non valides [1TD1Site] ([#6957](https://github.com/betagouv/ma-cantine/issues/6957)) ([4bcc172](https://github.com/betagouv/ma-cantine/commit/4bcc17202ffc0200f145e28af75e7bf88b97a5f8))

## [2026.40.2](https://github.com/betagouv/ma-cantine/compare/v2026.40.1...v2026.40.2) (2026-07-21)


### Améliorations

* **Imports:** Achats: permettre de passer un prix_ht avec séparateur virgule ([#6892](https://github.com/betagouv/ma-cantine/issues/6892)) ([2c112a4](https://github.com/betagouv/ma-cantine/commit/2c112a420eff48a7f56aba312310b97cc1bd37a8))


### Technique

* **Achats:** API: améliorer les urls pour les endpoint 'summary' & 'purchaseSummary' ([#6912](https://github.com/betagouv/ma-cantine/issues/6912)) ([6ba71d5](https://github.com/betagouv/ma-cantine/commit/6ba71d5a5b76932282cb2ee4aa4b2384d33c79d0))
* **Cantines:** API: améliorer l'url pour l'endpoint teamJoin ([#6913](https://github.com/betagouv/ma-cantine/issues/6913)) ([bbc668c](https://github.com/betagouv/ma-cantine/commit/bbc668c8aea8ffb5dd912696bc2d238304cab9ed))
* **Cantines:** API: bouger la logique dédiée aux gestionnaires dans un nouveau fichier `canteen_managers.py` ([#6915](https://github.com/betagouv/ma-cantine/issues/6915)) ([02d29cc](https://github.com/betagouv/ma-cantine/commit/02d29ccae513e05bf6fa5171bac8d58f1508b67c))

## [2026.40.1](https://github.com/betagouv/ma-cantine/compare/v2026.40.0...v2026.40.1) (2026-07-13)


### Corrections (bugs, typos...)

* **Achats:** corrige la duplication avec le nouveau format attendu ([#6893](https://github.com/betagouv/ma-cantine/issues/6893)) ([535634c](https://github.com/betagouv/ma-cantine/commit/535634c0a856289c99c5971af1da571596083688))
* **Acteurs de l'écosystème:** corrige le bug d'envoi du formulaire ([#6895](https://github.com/betagouv/ma-cantine/issues/6895)) ([a4b423c](https://github.com/betagouv/ma-cantine/commit/a4b423c4c7fc178203b0e41391bb0e9e85d5b513))
* **Imports:** Achats: corrige la colonne "definition_local_km" dans les nouveaux imports ([#6896](https://github.com/betagouv/ma-cantine/issues/6896)) ([7568092](https://github.com/betagouv/ma-cantine/commit/7568092c2708f4a885ba511dce624b9c09e05097))

## [2026.40.0](https://github.com/betagouv/ma-cantine/compare/v2026.39.1...v2026.40.0) (2026-07-06)


### Nouveautés

* **Contact:** ajoute le bandeau de service réduit ([#6889](https://github.com/betagouv/ma-cantine/issues/6889)) ([15a6289](https://github.com/betagouv/ma-cantine/commit/15a6289ab1a8503a5ad15ff08ae23c20dcde0557))


### Améliorations

* **Achats:** mieux distinguer visuellement les libellés des champs des valeurs ([#6885](https://github.com/betagouv/ma-cantine/issues/6885)) ([e658928](https://github.com/betagouv/ma-cantine/commit/e658928bf86dfe7b2016f6ba72c0ee73d05a3c5b))
* **Achats:** remonte le bloc de facture ([#6888](https://github.com/betagouv/ma-cantine/issues/6888)) ([5cbe759](https://github.com/betagouv/ma-cantine/commit/5cbe75920f159d5f2bab3f715fa6ea47baba8b72))
* **API:** grouper les endpoints par lot fonctionnels ([#6886](https://github.com/betagouv/ma-cantine/issues/6886)) ([0a0c491](https://github.com/betagouv/ma-cantine/commit/0a0c491ca818dfbc0e31f31b718cf91b7fa2db24))


### Corrections (bugs, typos...)

* **API:** Swagger: réparer les warnings qui s'affichent dans la console ([#6891](https://github.com/betagouv/ma-cantine/issues/6891)) ([9895ceb](https://github.com/betagouv/ma-cantine/commit/9895ceb27eec51c8b6cdc4bdee201ed465ba8e2e))
* **Famille de produit:** renomme la catégorie 'Boulangerie / Pâtisserie fraîches' (enlève 'et surgelées') ([#6890](https://github.com/betagouv/ma-cantine/issues/6890)) ([2207920](https://github.com/betagouv/ma-cantine/commit/2207920ac5db043e90816253759ce97d58490f22))
* **Imports:** corrige le lien de l'ancienne page imports achats SIRET ([#6884](https://github.com/betagouv/ma-cantine/issues/6884)) ([0d76069](https://github.com/betagouv/ma-cantine/commit/0d760697f87bc7dc5e25f7cca3f84b3ed3c5e194))

## [2026.39.1](https://github.com/betagouv/ma-cantine/compare/v2026.39.0...v2026.39.1) (2026-06-30)


### Corrections (bugs, typos...)

* **Achats:** API: indiquer que le champ categories_egalim est optionnel ([#6859](https://github.com/betagouv/ma-cantine/issues/6859)) ([cb0b950](https://github.com/betagouv/ma-cantine/commit/cb0b950c31639e7812f5a11c96b97ffdfe34ac8a))
* **Historisation:** enlève groupe_snapshot de l'historisation des Diagnostic ([#6870](https://github.com/betagouv/ma-cantine/issues/6870)) ([a712432](https://github.com/betagouv/ma-cantine/commit/a712432a088a21eab718dda827768fcb008980f2))


### Technique

* **Achats:** mettre est_circuit_court au dessus de est_local (dans le code) ([#6861](https://github.com/betagouv/ma-cantine/issues/6861)) ([0ffadcd](https://github.com/betagouv/ma-cantine/commit/0ffadcd3526875f8c8ccdc1cbe97179853007435))
* **Historisation:** ajoute un nouveau champ history_source_api_oauth2_application pour tracker l'app qui a modifié l'objet ([#6869](https://github.com/betagouv/ma-cantine/issues/6869)) ([8675653](https://github.com/betagouv/ma-cantine/commit/8675653304256db84526c8552c12ed202efe3e48))
* **Historisation:** ajouter history_source à d'autres modèles (Canteen, Diagnostic, WasteMeasurement, ResourceAction) ([#6868](https://github.com/betagouv/ma-cantine/issues/6868)) ([644ba62](https://github.com/betagouv/ma-cantine/commit/644ba62144f9d076dd7a6af48ab86735a873a0b3))
* **Historisation:** bouger les signals dans le model ([#6865](https://github.com/betagouv/ma-cantine/issues/6865)) ([5ddd431](https://github.com/betagouv/ma-cantine/commit/5ddd4310565131185108bf17702054cf7353c04d))
* **Historisation:** remplacer authentication_method par history_source ([#6866](https://github.com/betagouv/ma-cantine/issues/6866)) ([867fa95](https://github.com/betagouv/ma-cantine/commit/867fa950ca8fc5e21895161845283b09facc4158))


### Documentation

* **API:** cacher le champ creation_source (ne pas l'afficher dans le swagger) ([#6863](https://github.com/betagouv/ma-cantine/issues/6863)) ([1d1ab53](https://github.com/betagouv/ma-cantine/commit/1d1ab53737ca5d246b4f7bcd88032473b122abd3))
* **API:** cacher le champ creation_source (ne pas l'afficher dans le swagger) (v2) ([#6864](https://github.com/betagouv/ma-cantine/issues/6864)) ([d68cc7e](https://github.com/betagouv/ma-cantine/commit/d68cc7e175cf52aa099a45a50439f477946a677b))
* **API:** remplir le help_text des champs avec leur verbose_name ([#6862](https://github.com/betagouv/ma-cantine/issues/6862)) ([0de7861](https://github.com/betagouv/ma-cantine/commit/0de786167720b093fdac5ee6dc71dbfd1848eed1))

## [2026.39.0](https://github.com/betagouv/ma-cantine/compare/v2026.38.1...v2026.39.0) (2026-06-30)


### Nouveautés

* **Achat:** ajoute la définition de local avec les KM ([#6854](https://github.com/betagouv/ma-cantine/issues/6854)) ([e4eec10](https://github.com/betagouv/ma-cantine/commit/e4eec101717b47609d3fffdd8847eb67924f5e67))
* **Achats:** API: nouvel endpoint pour créer des achats (caractéristiques divisées en 4) ([#6755](https://github.com/betagouv/ma-cantine/issues/6755)) ([b5f2703](https://github.com/betagouv/ma-cantine/commit/b5f270361f97f997dffbc2e5c12d77b7c8387508))
* **Achats:** API: ouvrir l'accès aux éditeurs (oauth2) ([#6857](https://github.com/betagouv/ma-cantine/issues/6857)) ([deee10f](https://github.com/betagouv/ma-cantine/commit/deee10f2b96d9b7dcc5e13844587c9439fb53402))
* **Achats:** endpoint dédié à l'upload et suppression de facture ([#6840](https://github.com/betagouv/ma-cantine/issues/6840)) ([6cb576c](https://github.com/betagouv/ma-cantine/commit/6cb576c9dd4c42ff9530fb74ee1e41e12f1bf5de))
* **Achats:** nouvel endpoint pour pouvoir retrieve, modifier et supprimer des achats (caractéristiques divisées en 4) ([#6810](https://github.com/betagouv/ma-cantine/issues/6810)) ([7f41d46](https://github.com/betagouv/ma-cantine/commit/7f41d464867520068f95acd5c75c65ebe471c139))
* **API:** stocker l'info de quelle app OAuth2 a créé quel cantine, bilan, achat ou évaluation gaspillage ([#6843](https://github.com/betagouv/ma-cantine/issues/6843)) ([f7c8378](https://github.com/betagouv/ma-cantine/commit/f7c83783222e3b17b60886f46bae59aa90c8053c))
* **Imports:** Achats: ajoute les nouveaux formats d'imports ([#6841](https://github.com/betagouv/ma-cantine/issues/6841)) ([c4ea509](https://github.com/betagouv/ma-cantine/commit/c4ea509c51495453e671673626578939c47c39a8))


### Améliorations

* **Achats:** affiche les erreurs renvoyées par le backend ([#6855](https://github.com/betagouv/ma-cantine/issues/6855)) ([a7eff25](https://github.com/betagouv/ma-cantine/commit/a7eff253d02aafb92e8c9f2a00bdc81e3db569cb))
* **Achats:** API: restreindre l'accès des éditeurs à seulement leurs achats ([#6858](https://github.com/betagouv/ma-cantine/issues/6858)) ([48d39ec](https://github.com/betagouv/ma-cantine/commit/48d39ec32bbcf8c3701533fca7f8e9464247d7f1))
* **Achats:** détache la facture de la création et modification des achats ([#6852](https://github.com/betagouv/ma-cantine/issues/6852)) ([8625f88](https://github.com/betagouv/ma-cantine/commit/8625f88e0c5cc3f8a97ad3e77bb8ddb6610a2e7f))
* **Achats:** nouvelles properties categories_egalim, origine, est_local & est_circuit_court ([#6807](https://github.com/betagouv/ma-cantine/issues/6807)) ([fec42dc](https://github.com/betagouv/ma-cantine/commit/fec42dcf61d405cf6457a5676d2185be9a5f9193))
* **Achats:** refonte de definition_local (ajout d'un nouveau champ definition_local_km, modifications des choix, optionnels) ([#6845](https://github.com/betagouv/ma-cantine/issues/6845)) ([e8ff5d9](https://github.com/betagouv/ma-cantine/commit/e8ff5d9ba39d974c04b0a8482fd56ab842c7b657))
* **Achats:** utilise la nouvelle API pour le formulaire ([#6853](https://github.com/betagouv/ma-cantine/issues/6853)) ([d5ada22](https://github.com/betagouv/ma-cantine/commit/d5ada222b9afeaa2db98d9206ce9c8658637ef97))
* **Imports:** ré-organisation de la page ([#6846](https://github.com/betagouv/ma-cantine/issues/6846)) ([7b6f22d](https://github.com/betagouv/ma-cantine/commit/7b6f22dac5b1af204b16abc154324fb305f31b19))


### Corrections (bugs, typos...)

* **Achats:** Frontend: revert des changements sur le fichier achats.json (fix du pre-commit) ([#6848](https://github.com/betagouv/ma-cantine/issues/6848)) ([9a85180](https://github.com/betagouv/ma-cantine/commit/9a8518076b3817cb0e22f5b86745e734b6448e58))
* **Achats:** passe le formulaire sur 3 colonnes et enlève le fond bleu ([#6847](https://github.com/betagouv/ma-cantine/issues/6847)) ([08b6f0f](https://github.com/betagouv/ma-cantine/commit/08b6f0fca7bc926c1f404c1a94e329081193ba97))


### Technique

* **Achats:** derniers ajustements sur le formulaire ([#6856](https://github.com/betagouv/ma-cantine/issues/6856)) ([10a7c0a](https://github.com/betagouv/ma-cantine/commit/10a7c0a1e615edc5023f700bdb11cb3d3498c4d7))
* **Achats:** rebase suite aux merge d'autres PR en parallèle ([cfbaa1b](https://github.com/betagouv/ma-cantine/commit/cfbaa1be4819fa58ca241fa741829a3787155c6d))
* **Achats:** renommer l'ancien serializer à PurchaseOldSerializer ([#6809](https://github.com/betagouv/ma-cantine/issues/6809)) ([3924163](https://github.com/betagouv/ma-cantine/commit/39241634b65143645062999347e0c7bf74e52aeb))
* **Imports:** Achats: màj suite à la modification des valeurs dans definition_local & l'ajout de definition_local_km ([#6849](https://github.com/betagouv/ma-cantine/issues/6849)) ([a05d4cf](https://github.com/betagouv/ma-cantine/commit/a05d4cf6a15617a95055213ed962c4bc6bca1661))

## [2026.38.1](https://github.com/betagouv/ma-cantine/compare/v2026.38.0...v2026.38.1) (2026-06-22)


### Améliorations

* **Evaluation Gaspillage:** nouveaux champs `creation_user` & `creation_source` ([#6831](https://github.com/betagouv/ma-cantine/issues/6831)) ([d45c53a](https://github.com/betagouv/ma-cantine/commit/d45c53a6ad4cbedaae1bbad93dfc7dcd5f42dfe0))
* **Management Commands:** logger les résultats de commande dans une table dédiée `CommandLog` ([#6837](https://github.com/betagouv/ma-cantine/issues/6837)) ([35ac7cd](https://github.com/betagouv/ma-cantine/commit/35ac7cd28fba2f633716970a8fd7e5ceee0417f3))
* **Management Commands:** nouvelle class `MaCantineBaseCommand` pour gérer le loggage des résultats de nos commandes ([#6838](https://github.com/betagouv/ma-cantine/issues/6838)) ([e888e79](https://github.com/betagouv/ma-cantine/commit/e888e79d74bf588c46c29e9fcb94a5c1243f4e34))


### Technique

* **Evaluation Gaspillage:** regrouper les validateurs dans un fichier dédié. cleanup des tests ([#6827](https://github.com/betagouv/ma-cantine/issues/6827)) ([40e2714](https://github.com/betagouv/ma-cantine/commit/40e27140bb244d47b05ddf8d100ea5abb945298a))
* **Evaluation Gaspillage:** script pour remplir creation_user & creation_source (grâce à l'historisation) ([#6836](https://github.com/betagouv/ma-cantine/issues/6836)) ([811a87c](https://github.com/betagouv/ma-cantine/commit/811a87c9c25d782e8e9b1a288e5209a66de05d7c))

## [2026.38.0](https://github.com/betagouv/ma-cantine/compare/v2026.37.2...v2026.38.0) (2026-06-19)


### Nouveautés

* **Ressources:** ajout des nouveaux guides du CNRC ([#6835](https://github.com/betagouv/ma-cantine/issues/6835)) ([ddc38f6](https://github.com/betagouv/ma-cantine/commit/ddc38f6ced74d1c41394837e12d33e3b3ce03ca1))


### Technique

* **API:** meilleur facon de créer les champs metadata (et ne pas les renvoyer ensuite) ([#6829](https://github.com/betagouv/ma-cantine/issues/6829)) ([929b471](https://github.com/betagouv/ma-cantine/commit/929b471c939fb1e37d7f86ad65d82e1731fa2367))

## [2026.37.2](https://github.com/betagouv/ma-cantine/compare/v2026.37.1...v2026.37.2) (2026-06-17)


### Améliorations

* **1TD1Site:** nouveau champ `Diagnostic.groupe_snapshot` et l'afficher dans l'admin (1/2) ([#6799](https://github.com/betagouv/ma-cantine/issues/6799)) ([c2b77f1](https://github.com/betagouv/ma-cantine/commit/c2b77f123a1f269f8e0f1ceb71c4145b4b10682b))
* **1TD1Site:** remplir le champ groupe_snapshot pour les TD générées (2/2) ([#6818](https://github.com/betagouv/ma-cantine/issues/6818)) ([12f079e](https://github.com/betagouv/ma-cantine/commit/12f079eb9edcaf3d0aff95b0ca354b5e4d126025))
* **Achats:** ajoute un sélecteur de cantine à la duplication d'un achat ([#6823](https://github.com/betagouv/ma-cantine/issues/6823)) ([9ee4862](https://github.com/betagouv/ma-cantine/commit/9ee486248721c81ac641b73dc4bc7f7d3159b125))
* **Achats:** change l'affichage pour les champs "EGalim" et "Origine" ([#6826](https://github.com/betagouv/ma-cantine/issues/6826)) ([bee09dd](https://github.com/betagouv/ma-cantine/commit/bee09ddd308fae3943efecf9ed3133a10c7f745e))
* **Diagnostics:** Marquer comme aberrant les TD avec un cout_repas &lt; 0.1 ([#6795](https://github.com/betagouv/ma-cantine/issues/6795)) ([d45dfe9](https://github.com/betagouv/ma-cantine/commit/d45dfe960507c08cb080acbef7da49c11e6783b1))


### Corrections (bugs, typos...)

* **Diagnostics:** améliore le script pour remplir les champs `invalid_reason_list` & `warning_reason_list` [1TD1Site] ([#6820](https://github.com/betagouv/ma-cantine/issues/6820)) ([dc21c53](https://github.com/betagouv/ma-cantine/commit/dc21c5326d250238f13d1b5bbc0d326a8779818c))

## [2026.37.1](https://github.com/betagouv/ma-cantine/compare/v2026.37.0...v2026.37.1) (2026-06-10)


### Améliorations

* **Achats:** gérer EUROPE dans les calculs d'aggrégation ([#6788](https://github.com/betagouv/ma-cantine/issues/6788)) ([5b9f917](https://github.com/betagouv/ma-cantine/commit/5b9f917d644de397542b3aa5226fa70f9ae3910a))
* **Achats:** mise à jour des valeurs "Origines" autorisées et ordonnancement des valeurs "Définition de locale" ([#6803](https://github.com/betagouv/ma-cantine/issues/6803)) ([b963fed](https://github.com/betagouv/ma-cantine/commit/b963fed4cf2191e13e7cda4a10c4f6cddd75fa8f))


### Technique

* **1TD1Site:** rajouter un test sur le calcul du cout_repas pour les satellites ([#6796](https://github.com/betagouv/ma-cantine/issues/6796)) ([feeb50c](https://github.com/betagouv/ma-cantine/commit/feeb50c894a2589962a9cd3ea51b369940653d80))
* **Achats:** Règles métiers: s'assurer qu'EUROPE & FRANCE ne peuvent pas cohabiter sur un même achat ([#6804](https://github.com/betagouv/ma-cantine/issues/6804)) ([a3f240a](https://github.com/betagouv/ma-cantine/commit/a3f240a741a1c4ecda9d32ca85630bd816797244))
* **Achats:** Règles métiers: s'assurer que la date n'est pas dans le futur ([#6805](https://github.com/betagouv/ma-cantine/issues/6805)) ([4b13b03](https://github.com/betagouv/ma-cantine/commit/4b13b03f9f08cc9e650c252e9b02aa1d43d1e7da))
* **API:** diagnostic_teledeclaration: utiliser IsCanteenManagerUrlParam au lieu de IsLinkedCanteenManager ([#6812](https://github.com/betagouv/ma-cantine/issues/6812)) ([95089ff](https://github.com/betagouv/ma-cantine/commit/95089ffa9f1bdaa41264ed0b19135f2f73975f83))
* **API:** diagnostics: utiliser IsCanteenManagerUrlParam au lieu de IsLinkedCanteenManager ([#6815](https://github.com/betagouv/ma-cantine/issues/6815)) ([41325f6](https://github.com/betagouv/ma-cantine/commit/41325f68bd489b478b2506f3e06b49e9d3b68709))
* **API:** renvoyer proprement un 404 quand la cantine est inconnue ([#6811](https://github.com/betagouv/ma-cantine/issues/6811)) ([b1c188d](https://github.com/betagouv/ma-cantine/commit/b1c188dae08187ded01e17b503d706bcaae4f3e9))
* **API:** renvoyer un 404 si l'objet n'appartient pas à la cantine (diagnostic & wastemeasurement) ([#6816](https://github.com/betagouv/ma-cantine/issues/6816)) ([6aae555](https://github.com/betagouv/ma-cantine/commit/6aae555b6576c7df01c8b7f6f23e61f8fd9649fa))
* **API:** waste_measurements: utiliser IsCanteenManagerUrlParam au lieu de IsLinkedCanteenManager ([#6814](https://github.com/betagouv/ma-cantine/issues/6814)) ([27c6f56](https://github.com/betagouv/ma-cantine/commit/27c6f56a4152830957f374d77a278af136db193d))

## [2026.37.0](https://github.com/betagouv/ma-cantine/compare/v2026.36.1...v2026.37.0) (2026-06-08)


### Nouveautés

* **Achats:** ajoute la modification d'un achat à partir du nouveau formulaire ([#6783](https://github.com/betagouv/ma-cantine/issues/6783)) ([9c605f8](https://github.com/betagouv/ma-cantine/commit/9c605f8b7f3fe4f9fe942f69fb60a886906e941f))
* **Achats:** début migration de la page de création en vue3 ([#6759](https://github.com/betagouv/ma-cantine/issues/6759)) ([49aad6a](https://github.com/betagouv/ma-cantine/commit/49aad6af5665384337b5aba0d01e7df15b7043d3))
* **Achats:** remplace l'ancienne url par la nouvelle officiellement ([#6789](https://github.com/betagouv/ma-cantine/issues/6789)) ([be821f8](https://github.com/betagouv/ma-cantine/commit/be821f872bff08ffecad4b38eb9be7132ed8c983))


### Améliorations

* **Achats:** ajoute l'autocomplétion aux champs "Description" et "Fournisseurs" ([#6797](https://github.com/betagouv/ma-cantine/issues/6797)) ([6e8a1ed](https://github.com/betagouv/ma-cantine/commit/6e8a1ed9caddb2ab90e57ed565c586d629974630))
* **Achats:** ajoute les champs caractéristiques et famille de produit ([#6782](https://github.com/betagouv/ma-cantine/issues/6782)) ([b52d445](https://github.com/betagouv/ma-cantine/commit/b52d44522c6c4bab7c9d69e8e95fc6af7e00dd76))
* **Achats:** renommer les champs du modèle en français ([#6765](https://github.com/betagouv/ma-cantine/issues/6765)) ([d05f6d2](https://github.com/betagouv/ma-cantine/commit/d05f6d21d9dedaa82c7c4be9713ec7638253c803))
* **Achats:** séparer FRANCE de CIRCUIT_COURT & LOCAL dans les calculs d'aggrégation ([#6731](https://github.com/betagouv/ma-cantine/issues/6731)) ([f052aff](https://github.com/betagouv/ma-cantine/commit/f052aff85d3f61ab9a6e7a4005a8a8f574aa9e57))
* **Achats:** stylisation du formulaire ([#6760](https://github.com/betagouv/ma-cantine/issues/6760)) ([3b77bff](https://github.com/betagouv/ma-cantine/commit/3b77bff0f4939edced13dfa5c6c81aec66aefaa9))


### Corrections (bugs, typos...)

* **Achats:** divers correctifs suite au recettage avant mise en ligne ([#6800](https://github.com/betagouv/ma-cantine/issues/6800)) ([55e7227](https://github.com/betagouv/ma-cantine/commit/55e7227d866679ff472442630cde8decde72d4a1))
* **Achats:** répare qq tests (oublis) suite au renommage dans [#6765](https://github.com/betagouv/ma-cantine/issues/6765) ([8c10724](https://github.com/betagouv/ma-cantine/commit/8c10724dbfb284c867eed5ac0fd35012327b1f34))
* **ci:** corrige tests ([#6801](https://github.com/betagouv/ma-cantine/issues/6801)) ([44438ec](https://github.com/betagouv/ma-cantine/commit/44438ece2e4ec7799208ce7b10508fc51b2d92e3))


### Technique

* **Achats:** séparer canteen_summary_for_year complete_diag en 4 morceaux pour faciliter la lecture/modification/tests ([#6784](https://github.com/betagouv/ma-cantine/issues/6784)) ([daf61ef](https://github.com/betagouv/ma-cantine/commit/daf61ef600fe98c3569928db1faa850fe5679edd))
* **Diagnostic:** plus besoin de meal_price_annotated, ménage ([#6794](https://github.com/betagouv/ma-cantine/issues/6794)) ([8c53608](https://github.com/betagouv/ma-cantine/commit/8c536084cca59459273f6c1ad4293db86dbe7965))
* **Données Géo:** on ne se sert plus de l'API Adresse, enlever le code inutile ([#6787](https://github.com/betagouv/ma-cantine/issues/6787)) ([eef441b](https://github.com/betagouv/ma-cantine/commit/eef441b83b29545408a144494a469aee6f36af17))

## [2026.36.1](https://github.com/betagouv/ma-cantine/compare/v2026.36.0...v2026.36.1) (2026-06-02)


### Améliorations

* **Cantines:** script pour remplir le nouveau champ creation_user ([#6761](https://github.com/betagouv/ma-cantine/issues/6761)) ([bdd7ed4](https://github.com/betagouv/ma-cantine/commit/bdd7ed494622a77f9e506d28280a4b458f3a7522))
* **Diagnostics:** script pour remplir le nouveau champ creation_user ([#6763](https://github.com/betagouv/ma-cantine/issues/6763)) ([21f50b1](https://github.com/betagouv/ma-cantine/commit/21f50b146e1262ed66a9630b5516c9849cbb7a56))


### Corrections (bugs, typos...)

* **Cantines:** dans l'API canteenStatus, ne plus appeler l'API Adresse (répare le formulaire de création de cantines) ([#6766](https://github.com/betagouv/ma-cantine/issues/6766)) ([4e4877b](https://github.com/betagouv/ma-cantine/commit/4e4877bc0c01b6bf0e33a1bdeb112734ee6f5743))
* **Tests:** répare 2 tests cassés ([#6781](https://github.com/betagouv/ma-cantine/issues/6781)) ([5e554ad](https://github.com/betagouv/ma-cantine/commit/5e554adf232e6ac16d9127161f66921a79a7c4b4))


### Technique

* **Tests:** API: homogénéisation suite aux changements récents ([#6757](https://github.com/betagouv/ma-cantine/issues/6757)) ([7728fe4](https://github.com/betagouv/ma-cantine/commit/7728fe426c208a055b55c49895843818b8a91bd8))

## [2026.36.0](https://github.com/betagouv/ma-cantine/compare/v2026.35.0...v2026.36.0) (2026-05-28)


### Nouveautés

* **Cantines:** nouveau champ `creation_user` pour tracker qui a créé la cantine ([#6750](https://github.com/betagouv/ma-cantine/issues/6750)) ([70d43ff](https://github.com/betagouv/ma-cantine/commit/70d43ff97d867135b1b4adb559bd207f9e179c19))
* **Diagnostics:** nouveau champ `cout_repas` pour stocker l'info au lieu de la recalculer ([#6753](https://github.com/betagouv/ma-cantine/issues/6753)) ([4854835](https://github.com/betagouv/ma-cantine/commit/4854835b7ae4c549a334a12cd1ae41b128d3f416))


### Améliorations

* **Diagnostics:** améliore la commande pour remplir les champs "calculés" (dont le nouveau `cout_repas`) ([#6754](https://github.com/betagouv/ma-cantine/issues/6754)) ([24a0e0d](https://github.com/betagouv/ma-cantine/commit/24a0e0d89a852cf175e62fe42f3fa129c749dc51))
* **Diagnostics:** calculer les champs agg & pourcentage & objectifs_egalim_atteints à chaque save (au lieu de TD) ([#6752](https://github.com/betagouv/ma-cantine/issues/6752)) ([e646568](https://github.com/betagouv/ma-cantine/commit/e646568be6dc742a239f47ebf002c4cf8e063f92))


### Technique

* **Cantines:** API: ajout d'un test sur la création avec oauth2 ([#6751](https://github.com/betagouv/ma-cantine/issues/6751)) ([c3fc501](https://github.com/betagouv/ma-cantine/commit/c3fc5014af6e1d9628df679aec4ab733285d3f7d))
* **Diagnostics:** améliorer le script pour remplir le nouveau champ warning_reason_list (seulement les bilans détaillés pour circuit court & local) ([#6748](https://github.com/betagouv/ma-cantine/issues/6748)) ([5d2635c](https://github.com/betagouv/ma-cantine/commit/5d2635c7e345d2cb48c2c5e3e0c3a0390dcbfc36))
* **Diagnostics:** nouveau queryset `not_teledeclared` ([#6758](https://github.com/betagouv/ma-cantine/issues/6758)) ([ee507af](https://github.com/betagouv/ma-cantine/commit/ee507af506044f93ff26c8678e8aa29b2217021d))
* quelques améliorations suite à l'ajout du champ `creation_source` ([#6756](https://github.com/betagouv/ma-cantine/issues/6756)) ([96653a5](https://github.com/betagouv/ma-cantine/commit/96653a5ccd1f3b0909dc5741db6be36bbb5c0494))

## [2026.35.0](https://github.com/betagouv/ma-cantine/compare/v2026.34.0...v2026.35.0) (2026-05-26)


### Nouveautés

* **Achats:** nouveau champ `creation_user` pour tracker qui a créé l'achat ([#6745](https://github.com/betagouv/ma-cantine/issues/6745)) ([aa5df19](https://github.com/betagouv/ma-cantine/commit/aa5df190513b094e0194f0638ea335a18b98cd69))
* **Diagnostics:** nouveau champ `creation_user` pour tracker qui a créé le bilan ([#6746](https://github.com/betagouv/ma-cantine/issues/6746)) ([da95fac](https://github.com/betagouv/ma-cantine/commit/da95fac09c58260f7e671c13a63b3bc66fcf711f))
* **Diagnostics:** nouveau champ `warning_reason_list` pour stocker des infos non-blocantes ([#6732](https://github.com/betagouv/ma-cantine/issues/6732)) ([d14bc36](https://github.com/betagouv/ma-cantine/commit/d14bc36c49de4503084177a3964bfac4f4a91f91))
* **Diagnostics:** script pour remplir le nouveau champ `warning_reason_list` ([#6737](https://github.com/betagouv/ma-cantine/issues/6737)) ([9915b4d](https://github.com/betagouv/ma-cantine/commit/9915b4d0f6d67d160317f3f2b3cd7d8df6b3049e))


### Améliorations

* **Achats:** ajout de "PAT" comme définition de produit local ([#6741](https://github.com/betagouv/ma-cantine/issues/6741)) ([8e410c7](https://github.com/betagouv/ma-cantine/commit/8e410c761be88b0dc6f94a2737f634ca4c2fa402))
* **Achats:** diverses corrections suite à un recettage interne ([#6740](https://github.com/betagouv/ma-cantine/issues/6740)) ([4b820e8](https://github.com/betagouv/ma-cantine/commit/4b820e8af73e29a7117477f45adca4f6c057c5d2))


### Corrections (bugs, typos...)

* **Achats:** remplace la vidéo explicative par un lien vers notre documentation ([#6742](https://github.com/betagouv/ma-cantine/issues/6742)) ([a710b82](https://github.com/betagouv/ma-cantine/commit/a710b820be3552758cb57612ff6aee4ba8904ea1))
* renomme la dernière migration pour éviter un conflit. Suite à [#6741](https://github.com/betagouv/ma-cantine/issues/6741) & [#6732](https://github.com/betagouv/ma-cantine/issues/6732) ([5447391](https://github.com/betagouv/ma-cantine/commit/544739101717606994fff08d26f7a4ea43a7e1cc))


### Technique

* **Diagnostics:** améliorer le script pour remplir le nouveau champ `warning_reason_list` (renommer gt en sup, ajout annotate) ([#6747](https://github.com/betagouv/ma-cantine/issues/6747)) ([fc37f04](https://github.com/betagouv/ma-cantine/commit/fc37f04da1d0c26d0413c8e2b01de3e71aa28603))
* **Diagnostics:** nouveaux querysets pour aider à filter les warning_reason_list ([#6736](https://github.com/betagouv/ma-cantine/issues/6736)) ([06385ff](https://github.com/betagouv/ma-cantine/commit/06385ffac9fd7db96add44c9f86f3c56c66dbd42))
* **Diagnostics:** nouveaux querysets with_label_sum & with_family_sum (on va en avoir besoin pour warning_reason_list) ([#6735](https://github.com/betagouv/ma-cantine/issues/6735)) ([582fb24](https://github.com/betagouv/ma-cantine/commit/582fb2422ad0a9e9e2605ad4cfb76015ab2d9da9))


### Documentation

* ajouter une page pour expliquer les commandes en lien avec une campagne de télédéclaration ([#6738](https://github.com/betagouv/ma-cantine/issues/6738)) ([5c78858](https://github.com/betagouv/ma-cantine/commit/5c7885836c1e4205fdd4123a4020afb43da05c55))

## [2026.34.0](https://github.com/betagouv/ma-cantine/compare/v2026.33.4...v2026.34.0) (2026-05-20)


### Nouveautés

* **Ressources:** ajout des livrables GT sanitaire et médico-social ([#6733](https://github.com/betagouv/ma-cantine/issues/6733)) ([9f79e7a](https://github.com/betagouv/ma-cantine/commit/9f79e7ac8b82b5cfd8b916de17b998ea6b9b9d6d))


### Améliorations

* **Achats:** diverses améliorations sur le formulaire (wording, champs obligatoires, explications) ([#6734](https://github.com/betagouv/ma-cantine/issues/6734)) ([dce728a](https://github.com/betagouv/ma-cantine/commit/dce728a3a0f374637e99ee72dfa7f1611fd4e9d7))
* **Cantines:** Données Géo: script dédié à la màj des données PAT ([#6725](https://github.com/betagouv/ma-cantine/issues/6725)) ([7cccd81](https://github.com/betagouv/ma-cantine/commit/7cccd814d735bb210f6305b87a16d0af684366fd))


### Corrections (bugs, typos...)

* **Achats:** API: ménage dans les champs renvoyés par l'endpoint canteenPurchasesPercentageSummary ([#6730](https://github.com/betagouv/ma-cantine/issues/6730)) ([87d4427](https://github.com/betagouv/ma-cantine/commit/87d4427c0fad79f8facbda6d5c200a9404ed764d))


### Technique

* **Achats:** Admin: petit ménage de printemps (lecture seule) ([#6727](https://github.com/betagouv/ma-cantine/issues/6727)) ([6ac0311](https://github.com/betagouv/ma-cantine/commit/6ac0311d7e2da9f8e39703d21357273377135823))
* **Achats:** API: ménage dans les tests de l'endpoint createDiagnosticsFromPurchases ([#6728](https://github.com/betagouv/ma-cantine/issues/6728)) ([594f59f](https://github.com/betagouv/ma-cantine/commit/594f59fbc4a9dfcf3ea34009ff5f1fdf3faaf46f))
* supprimer le script field_gen.py (pas utilisé) ([#6726](https://github.com/betagouv/ma-cantine/issues/6726)) ([5457dec](https://github.com/betagouv/ma-cantine/commit/5457decb36a7bb04d532c7c7a730bfd1d20dab6c))

## [2026.33.4](https://github.com/betagouv/ma-cantine/compare/v2026.33.3...v2026.33.4) (2026-05-19)


### Améliorations

* **ETL:** désactiver les exports TD vers Metabase ([#6723](https://github.com/betagouv/ma-cantine/issues/6723)) ([f28a2ae](https://github.com/betagouv/ma-cantine/commit/f28a2ae57b5a4249030a1a5c7fde1629a9c68f48))
* **ETL:** remettre les exports cantines (Open Data & Metabase) à une fréquence journalière ([#6724](https://github.com/betagouv/ma-cantine/issues/6724)) ([c7293ff](https://github.com/betagouv/ma-cantine/commit/c7293ff356a67cadf4a22dd9e0a8d12f487f41f1))


### Corrections (bugs, typos...)

* **ETL:** répare l'export open data (fix sur le paramètre datagouv) ([#6722](https://github.com/betagouv/ma-cantine/issues/6722)) ([ea3c7ec](https://github.com/betagouv/ma-cantine/commit/ea3c7ecc386628ecd4e48779b4ac515d05d94324))

## [2026.33.3](https://github.com/betagouv/ma-cantine/compare/v2026.33.2...v2026.33.3) (2026-05-18)


### Améliorations

* **Achats:** mise à jour du formulaire de création et de modification d'achat en divisant les caractéristiques en 4 sections ([#6720](https://github.com/betagouv/ma-cantine/issues/6720)) ([4520cc0](https://github.com/betagouv/ma-cantine/commit/4520cc0d51bf27fc65f5bb8ee2109fdfbf757aa2))
* **Achats:** nouveau choix de caractéristique EUROPE ([#6708](https://github.com/betagouv/ma-cantine/issues/6708)) ([315023f](https://github.com/betagouv/ma-cantine/commit/315023f30849a181c85079ef0aa9e3201bc890f1))
* **Bandeau démo:** mise à jour du texte explicatif ([#6717](https://github.com/betagouv/ma-cantine/issues/6717)) ([3a9fed5](https://github.com/betagouv/ma-cantine/commit/3a9fed50a722ae6ed8cf1662a17226004d8de9c4))
* **Données Géo:** met à jour `pats.json` (Frontend) ([#6714](https://github.com/betagouv/ma-cantine/issues/6714)) ([63dc38f](https://github.com/betagouv/ma-cantine/commit/63dc38f102a2134e25f268f6e59ac3dde98e6c58))


### Corrections (bugs, typos...)

* **Données Géo:** PAT: enlever les caractères bizarres à la volée ([#6715](https://github.com/betagouv/ma-cantine/issues/6715)) ([2421628](https://github.com/betagouv/ma-cantine/commit/242162817e51313992b4f6a4e4375de457a6cd8f))
* **Securité:** sanitize le paramètre 'next' ([#6709](https://github.com/betagouv/ma-cantine/issues/6709)) ([5b16171](https://github.com/betagouv/ma-cantine/commit/5b16171a3273eedd30218c1b0d17707e21a5198d))


### Technique

* **Achats:** ajouter des tests sur all_objects & is_deleted ([#6718](https://github.com/betagouv/ma-cantine/issues/6718)) ([5d927a1](https://github.com/betagouv/ma-cantine/commit/5d927a1fbc8e93a62d08594770c8decb0adc405a))
* **API Adresse:** rendre l'appel à la fonction indépendant de l'objet 'response' ([#6712](https://github.com/betagouv/ma-cantine/issues/6712)) ([f59faa9](https://github.com/betagouv/ma-cantine/commit/f59faa931388fad99fb1639c78939519e8d810a5))
* **API Recherche Entreprises:** ne pas utiliser de camelCase dans la transformation des résultats (city_insee_code & postal_code) ([#6710](https://github.com/betagouv/ma-cantine/issues/6710)) ([e5d5bde](https://github.com/betagouv/ma-cantine/commit/e5d5bde600319cbe4fd24f00b3e1a1af0496be48))
* **API Validata:** Open Data: checker si les fichiers sont valides avant d'exporter ([#6713](https://github.com/betagouv/ma-cantine/issues/6713)) ([a52b813](https://github.com/betagouv/ma-cantine/commit/a52b81364ec7090e7d852b0009264ac369a7f72c))

## [2026.33.2](https://github.com/betagouv/ma-cantine/compare/v2026.33.1...v2026.33.2) (2026-05-12)


### Améliorations

* **ETL:** ajouter WasteMeasurements dans les exports brutes (dbt) ([#6705](https://github.com/betagouv/ma-cantine/issues/6705)) ([66d3923](https://github.com/betagouv/ma-cantine/commit/66d3923269d5cf5ad0c2c9d33eb11d55303cbb46))


### Corrections (bugs, typos...)

* **CGU:** corrige l'url vers celle du frontend ([#6701](https://github.com/betagouv/ma-cantine/issues/6701)) ([5498180](https://github.com/betagouv/ma-cantine/commit/5498180788e1f03997d5c92ec4fc4e4604d8172c))


### Technique

* **Achats:** lister les groupes de caractéristiques pour faciliter leur réutilisation ([#6702](https://github.com/betagouv/ma-cantine/issues/6702)) ([84e8630](https://github.com/betagouv/ma-cantine/commit/84e863034faec2e26d2726283c223198858d3013))
* **Achats:** regrouper les stats d'aggrégation dans une queryset dédiée ([#6706](https://github.com/betagouv/ma-cantine/issues/6706)) ([3b0d3c1](https://github.com/betagouv/ma-cantine/commit/3b0d3c14a3a65f71450fa417a27acef33dd1967b))
* **deps:** bump django from 5.2.13 to 5.2.14 ([#6697](https://github.com/betagouv/ma-cantine/issues/6697)) ([d6547b8](https://github.com/betagouv/ma-cantine/commit/d6547b83e372bbc550a30284e011dead1e3053e5))
* **deps:** bump wagtail from 7.0.5 to 7.0.7 ([#6696](https://github.com/betagouv/ma-cantine/issues/6696)) ([42b3509](https://github.com/betagouv/ma-cantine/commit/42b35098f1bbd4e40a59f7a9dd427da582bad32a))
* **Diagnostics:** améliorer la commande diagnostic_fill_invalid_warning_reason_list (apply, stats recap) ([#6700](https://github.com/betagouv/ma-cantine/issues/6700)) ([b8bdfa6](https://github.com/betagouv/ma-cantine/commit/b8bdfa66b2901df312086398cc6729533ff53634))
* réorganise les champs dans les modèles (Meta & timestamps en bas) ([#6703](https://github.com/betagouv/ma-cantine/issues/6703)) ([7a57abb](https://github.com/betagouv/ma-cantine/commit/7a57abb6f5854190297c1d786c54384c66cd59cb))

## [2026.33.1](https://github.com/betagouv/ma-cantine/compare/v2026.33.0...v2026.33.1) (2026-05-04)


### Améliorations

* **Données Géo:** mettre à jour le fichier de référence PAT (20250224 -&gt; 20250710) ([#6693](https://github.com/betagouv/ma-cantine/issues/6693)) ([be564b3](https://github.com/betagouv/ma-cantine/commit/be564b371fdba0df99dac7a45d0feb3716a81ba0))


### Corrections (bugs, typos...)

* **Campagne de correction:** répare le lien dans le bandeau d'information ([#6675](https://github.com/betagouv/ma-cantine/issues/6675)) ([f8df74f](https://github.com/betagouv/ma-cantine/commit/f8df74f2c920d158b0191f48a5ce4d3aa76f43d5))
* **Télédéclarations:** Répare les tests suite aux ajouts de règles métiers récents et de la fin officielle de la campagne ([#6692](https://github.com/betagouv/ma-cantine/issues/6692)) ([5e187e3](https://github.com/betagouv/ma-cantine/commit/5e187e32b74aaa67951e1280788117a1ab3d2dc4))
* **Utilisateurs:** exclure les cantines supprimées des calculs de stats ([#6677](https://github.com/betagouv/ma-cantine/issues/6677)) ([1d3a32d](https://github.com/betagouv/ma-cantine/commit/1d3a32d28e68895839e313b59a5ebb8ffe2b5cf1))


### Technique

* **Cantines:** enlever les tâches asynchrones allant chercher les données géo. Enlever le code associé ([#6691](https://github.com/betagouv/ma-cantine/issues/6691)) ([3db4a18](https://github.com/betagouv/ma-cantine/commit/3db4a18b4a52799c6ae7c8391ebd362d5a334a04))

## [2026.33.0](https://github.com/betagouv/ma-cantine/compare/v2026.32.0...v2026.33.0) (2026-04-28)


### Nouveautés

* **Télédéclarations:** script pour permettre de télédéclarer une liste de bilans hors campagne ([#6671](https://github.com/betagouv/ma-cantine/issues/6671)) ([cf4a693](https://github.com/betagouv/ma-cantine/commit/cf4a69313c0a3fd6e8c369517fcde5f4fa12ef9c))


### Technique

* **Scripts:** petit ménage de printemps ([#6672](https://github.com/betagouv/ma-cantine/issues/6672)) ([26bb819](https://github.com/betagouv/ma-cantine/commit/26bb819e31610094cea8c965d2a110dd5a287d85))
* **Télédéclarations:** clarifier les méthodes pour récupérer les dates de fin de campagne ([#6657](https://github.com/betagouv/ma-cantine/issues/6657)) ([43d3477](https://github.com/betagouv/ma-cantine/commit/43d3477d8a051919baef69adef09332315883db9))
* **Télédéclarations:** homogénéiser les tests des scripts créé récemment ([#6673](https://github.com/betagouv/ma-cantine/issues/6673)) ([e95f052](https://github.com/betagouv/ma-cantine/commit/e95f05244ced65d040b8394ba43adb8db40ebdc2))
* **Télédéclarations:** simplifier le code des règles métiers encadrant la TD ([#6656](https://github.com/betagouv/ma-cantine/issues/6656)) ([46a216e](https://github.com/betagouv/ma-cantine/commit/46a216e2e0d36b230b71b8d638ae8bacdd45d07c))

## [2026.32.0](https://github.com/betagouv/ma-cantine/compare/v2026.31.0...v2026.32.0) (2026-04-27)


### Nouveautés

* **Télédéclarations:** nouveau script pour télédéclarer tous les bilans en CORRECTION ([#6666](https://github.com/betagouv/ma-cantine/issues/6666)) ([d5944bc](https://github.com/betagouv/ma-cantine/commit/d5944bcb6f765d1fe38827c12ecc232a46121c83))


### Améliorations

* **Satellites:** clarifie les messages d'erreur pour modifier les RSAT du groupe avec une TD durant la campagne ([#6667](https://github.com/betagouv/ma-cantine/issues/6667)) ([58a96bd](https://github.com/betagouv/ma-cantine/commit/58a96bdd7a65f1ff74af415e13b1bf57e87e58a2))


### Corrections (bugs, typos...)

* **Police Marianne:** corrige le non affichage de la police ([#6669](https://github.com/betagouv/ma-cantine/issues/6669)) ([e16f07f](https://github.com/betagouv/ma-cantine/commit/e16f07f6a0bba41313695aa24aabbad5ff53d676))
* **Télédéclaration:** corrige l'affichage du pourcentage des valeurs durables et de qualité ([#6668](https://github.com/betagouv/ma-cantine/issues/6668)) ([9ff076b](https://github.com/betagouv/ma-cantine/commit/9ff076bd98c95df22aa4090726603e820ad09ba8))

## [2026.31.0](https://github.com/betagouv/ma-cantine/compare/v2026.30.1...v2026.31.0) (2026-04-23)


### Nouveautés

* **Tableau de bord:** ajoute le filtre bilan télédéclaré ([#6655](https://github.com/betagouv/ma-cantine/issues/6655)) ([128b3a1](https://github.com/betagouv/ma-cantine/commit/128b3a1536c1d676f48f1ee6a686b5763d782861))


### Améliorations

* **Admin:** Diagnostics: nouveau filtre à droite pour afficher les TD générées [1TD1Site] ([#6582](https://github.com/betagouv/ma-cantine/issues/6582)) ([6ed3c60](https://github.com/betagouv/ma-cantine/commit/6ed3c60a26fcf63026ad60801531a5338765d7d6))
* **Filtre:** ajoute la possibilité d'afficher un indicateur du nombre de filtre sélectionnés dans la liste déroulant ([#6654](https://github.com/betagouv/ma-cantine/issues/6654)) ([e7f2bc0](https://github.com/betagouv/ma-cantine/commit/e7f2bc034a57c3404c5c6cbe842acc2878ab3240))
* **Tableau de bord:** Colonne 'commune': cacher le message "Non renseignée" pour les groupes ([#6653](https://github.com/betagouv/ma-cantine/issues/6653)) ([80f1d14](https://github.com/betagouv/ma-cantine/commit/80f1d147be8a369721659aa914b732ce9d68f35e))


### Corrections (bugs, typos...)

* **Cantines publiques:** ne pas renvoyer les valeur brutes du bilan et se baser uniquement sur les pourcentages et badge ([#6663](https://github.com/betagouv/ma-cantine/issues/6663)) ([d054274](https://github.com/betagouv/ma-cantine/commit/d0542740edc280713769779b0f66a66af7d51d0c))
* **Diagnostics:** API: renvoyer que des pourcentage d'appro. les calculer dans le modèle au lieu d'un utils. ([#6664](https://github.com/betagouv/ma-cantine/issues/6664)) ([e1588d1](https://github.com/betagouv/ma-cantine/commit/e1588d11b3cd7b5840259a18ddebc8b6c2b0887b))


### Technique

* **Dette Technique:** enlever le code lié aux anciens imports bilans ([#6642](https://github.com/betagouv/ma-cantine/issues/6642)) ([89ebe55](https://github.com/betagouv/ma-cantine/commit/89ebe5585cbac264a5fcbdde534ed78cb62b7ebb))

## [2026.30.1](https://github.com/betagouv/ma-cantine/compare/v2026.30.0...v2026.30.1) (2026-04-20)


### Améliorations

* **Télédéclarations:** après la fin de la campagne de correction, il n'est plus possible de modifier un bilan en SUBMITTED ([#6641](https://github.com/betagouv/ma-cantine/issues/6641)) ([8ec02f2](https://github.com/betagouv/ma-cantine/commit/8ec02f25d0e30fc6e875cf9c1010518519d25887))
* **Télédéclarations:** Règles métiers: après la fin de la campagne de correction, il n'est plus possible de modifier un bilan en CORRECTION ([#6637](https://github.com/betagouv/ma-cantine/issues/6637)) ([991406a](https://github.com/betagouv/ma-cantine/commit/991406a625062f79a8bc6ed351fa34066bc179ab))


### Corrections (bugs, typos...)

* **Télédéclarations:** évite que le script de resubmit plante sur un cas particulier d'applicant id manquant ([#6650](https://github.com/betagouv/ma-cantine/issues/6650)) ([5d84cc8](https://github.com/betagouv/ma-cantine/commit/5d84cc83e33fa9e05d5ab3b8a00ba148083836c8))
* **Télédéclarations:** répare les tests suite aux ajouts récents de règles métiers encadrant la TD ([#6652](https://github.com/betagouv/ma-cantine/issues/6652)) ([1d7fe46](https://github.com/betagouv/ma-cantine/commit/1d7fe46faa52ad4e3b1f435cd09d50c106aff60b))

## [2026.30.0](https://github.com/betagouv/ma-cantine/compare/v2026.29.0...v2026.30.0) (2026-04-15)


### Nouveautés

* **Campagne de correction:** mise à jour du bandeau d'information ([#6628](https://github.com/betagouv/ma-cantine/issues/6628)) ([9cdc7f1](https://github.com/betagouv/ma-cantine/commit/9cdc7f13317e7461dcc4d04a984e9bf41a3ac37f))


### Améliorations

* **Télédéclarations:** améliorer la commande de resubmit pour prendre en entrée une liste de Diagnostic ID à re-télédéclarer ([#6644](https://github.com/betagouv/ma-cantine/issues/6644)) ([a0ae2c3](https://github.com/betagouv/ma-cantine/commit/a0ae2c3ad6fccecd17d6aed60ba2053b0d598a4d))


### Technique

* **ETL:** rajouter 1TD1Site dans les exports brutes ([#6632](https://github.com/betagouv/ma-cantine/issues/6632)) ([80d69aa](https://github.com/betagouv/ma-cantine/commit/80d69aa97f2fb179ea0cb6cd196946f2137baa66))

## [2026.29.0](https://github.com/betagouv/ma-cantine/compare/v2026.28.0...v2026.29.0) (2026-04-14)


### Nouveautés

* **Campagne de correction:** ajout du nouveau status "CORRECTION" ([#6616](https://github.com/betagouv/ma-cantine/issues/6616)) ([1c51df5](https://github.com/betagouv/ma-cantine/commit/1c51df5220f54b376e9325d5ff2c8344183e1411))
* **Gérer mes satellites:** remplace le nombre de couverts jours par le nombre de couverts annuels ([#6624](https://github.com/betagouv/ma-cantine/issues/6624)) ([bbf81c2](https://github.com/betagouv/ma-cantine/commit/bbf81c29bcdd20a1b50d1f63ad983a6332771033))
* **Télédéclaration:** déplace le bloc de correction ([#6626](https://github.com/betagouv/ma-cantine/issues/6626)) ([fffb995](https://github.com/betagouv/ma-cantine/commit/fffb995f522c7ab7271ae0a1162abef10dc4607f))


### Améliorations

* **Cantine:** ré-organise les actions ([#6613](https://github.com/betagouv/ma-cantine/issues/6613)) ([9e23c2e](https://github.com/betagouv/ma-cantine/commit/9e23c2e9590167faff44edb00b0cfa3f97432d19))
* **Télédéclarations:** après la fin de la campagne, il n'est plus possible de modifier un bilan en DRAFT ([#6636](https://github.com/betagouv/ma-cantine/issues/6636)) ([1c027f9](https://github.com/betagouv/ma-cantine/commit/1c027f92851e008d5f9a01cb97374512319de9e6))


### Corrections (bugs, typos...)

* **Campagne de correction:** ne pas afficher le bouton "Modifier mes données" si le bilan n'est pas télédéclaré  ([#6629](https://github.com/betagouv/ma-cantine/issues/6629)) ([138c4ca](https://github.com/betagouv/ma-cantine/commit/138c4ca6335cd09290c6f7e747a5ce08f47af13b))
* **Mentions Légales:** corrige la faute d'orthographe ([#6640](https://github.com/betagouv/ma-cantine/issues/6640)) ([2f5cad1](https://github.com/betagouv/ma-cantine/commit/2f5cad1ded7c7f647aee43c7a5ea6224b9efebc2))
* **UI:** supprime le tiret dans du texte avec "ma-cantine" ([#6633](https://github.com/betagouv/ma-cantine/issues/6633)) ([fe52b89](https://github.com/betagouv/ma-cantine/commit/fe52b899fa52c4bba8c4c941b1370f20c309762b))

## [2026.28.0](https://github.com/betagouv/ma-cantine/compare/v2026.27.0...v2026.28.0) (2026-04-10)


### Nouveautés

* **1TD1Site:** améliorer le script de génération pour gérer 2025 ([#6618](https://github.com/betagouv/ma-cantine/issues/6618)) ([7ee5167](https://github.com/betagouv/ma-cantine/commit/7ee51679676e7a5578de736e4ce4b229d50c5ad7))
* **Observatoire:** brancher 1TD1Site pour 2025 ([#6614](https://github.com/betagouv/ma-cantine/issues/6614)) ([4e56723](https://github.com/betagouv/ma-cantine/commit/4e5672372fd26fe2865cde7283eca30b6be51e48))


### Technique

* **1TD1Site:** nouveau queryset with_satellites_snapshot_stats pour pré-calculer certains champs dont on a besoin dans le script de génération ([#6627](https://github.com/betagouv/ma-cantine/issues/6627)) ([8831b54](https://github.com/betagouv/ma-cantine/commit/8831b54823261efebdcf9119248c6cd78408fdc9))

## [2026.27.0](https://github.com/betagouv/ma-cantine/compare/v2026.26.0...v2026.27.0) (2026-04-08)


### Nouveautés

* **Campagne de correction:** ajout des dates de campagne ([#6607](https://github.com/betagouv/ma-cantine/issues/6607)) ([eef3659](https://github.com/betagouv/ma-cantine/commit/eef36595c1cbc30b7e4345c5a727d3d10ac5b028))
* **Observatoire:** pour 2025 remplace "télédéclarations" par "sites télédéclarés" ([#6622](https://github.com/betagouv/ma-cantine/issues/6622)) ([71efe16](https://github.com/betagouv/ma-cantine/commit/71efe16168f1f4b525496670c2dd6a7b6d956d06))
* **Observatoire:** supprime le message d'alerte sur les données incorrectes pour l'année 2024 ([#6620](https://github.com/betagouv/ma-cantine/issues/6620)) ([2d082ae](https://github.com/betagouv/ma-cantine/commit/2d082ae09980d2a35a0df0a34c86b27b4304cf74))
* **Police Marianne:** création d'un fichier d'import dédié à la police et supprime l'import en double dans nos template ([#6621](https://github.com/betagouv/ma-cantine/issues/6621)) ([358d607](https://github.com/betagouv/ma-cantine/commit/358d6070069f51d6de3264902e6a4a1fd81be421))


### Corrections (bugs, typos...)

* **1TD1Site:** ajuste le creation_date (= teledeclaration_date du groupe) ([#6615](https://github.com/betagouv/ma-cantine/issues/6615)) ([64ed5c2](https://github.com/betagouv/ma-cantine/commit/64ed5c207f869659b16b289d153a33ef56a6c6ad))
* **Synthèse télédéclaration:** regroupe l'affichage de l'objectif viande et poisson ([#6619](https://github.com/betagouv/ma-cantine/issues/6619)) ([54a352e](https://github.com/betagouv/ma-cantine/commit/54a352ea1bac6d07e47ad30062b3e75482bfd853))


### Technique

* **deps:** bump django from 5.2.11 to 5.2.13 ([#6623](https://github.com/betagouv/ma-cantine/issues/6623)) ([217abd3](https://github.com/betagouv/ma-cantine/commit/217abd3bab5caa56c48d66ba0183f0e4938ed1b3))

## [2026.26.0](https://github.com/betagouv/ma-cantine/compare/v2026.25.0...v2026.26.0) (2026-04-02)


### Nouveautés

* **Archiver une cantine:** remplace "supprimer" par "archiver" ([#6604](https://github.com/betagouv/ma-cantine/issues/6604)) ([32ead30](https://github.com/betagouv/ma-cantine/commit/32ead309b054cfbacf2a26b98ce59882102d4f69))
* **Campagne de prolongation:** ajout du lien vers le communiqué de presse ([#6591](https://github.com/betagouv/ma-cantine/issues/6591)) ([eff7d8f](https://github.com/betagouv/ma-cantine/commit/eff7d8f39c82c9d1ca34f63ae893586456c03b56))
* **Statistiques:** création d'une page interne avec l'affichage du Metabase avec iframe ([#6590](https://github.com/betagouv/ma-cantine/issues/6590)) ([6784253](https://github.com/betagouv/ma-cantine/commit/678425372490baed63951e3de7cb88d426357f6d))


### Améliorations

* **Bandeau:** indiquer la nouvelle date de fin (prolongation jusqu'au 15 avril) ([#6588](https://github.com/betagouv/ma-cantine/issues/6588)) ([36c173b](https://github.com/betagouv/ma-cantine/commit/36c173b67e9d0b7f0180b4267b263e778f379de3))
* **ETL:** dbt: lancer DROP CASCADE si le schéma de la table exportée a changé ([#6587](https://github.com/betagouv/ma-cantine/issues/6587)) ([769c4d4](https://github.com/betagouv/ma-cantine/commit/769c4d41facf58fd9542d4a8d3b838dd560ff917))
* **ETL:** TD analysis: Utiliser les infos satellites pour lib_departement, lib_region & objectif_zone_geo ([#6585](https://github.com/betagouv/ma-cantine/issues/6585)) ([f73e1e6](https://github.com/betagouv/ma-cantine/commit/f73e1e60d345852a0b922b92d60a3826fdd53027))


### Corrections (bugs, typos...)

* **Archiver une cantine:** supprime l'icône du bouton ([#6606](https://github.com/betagouv/ma-cantine/issues/6606)) ([726cf96](https://github.com/betagouv/ma-cantine/commit/726cf96c6270570fd5b7d49dda2727947ee2e5b9))
* **Statistiques:** corrige l'affichage du nom ma-cantine ([#6608](https://github.com/betagouv/ma-cantine/issues/6608)) ([a9df9ef](https://github.com/betagouv/ma-cantine/commit/a9df9ef18d2e88a463ecab24f716864b8cecee1a))
* **Télédéclaration:** corrige l'erreur d'arrondi des décimales pour les totaux viandes et poissons des familles en TD détaillées ([#6605](https://github.com/betagouv/ma-cantine/issues/6605)) ([4a07004](https://github.com/betagouv/ma-cantine/commit/4a070045bee053f142b71c17bbeadc36fc9333b4))


### Technique

* **Télédéclarations:** lancer la commande declaration_donnees_YEAR dans une transaction ([#6589](https://github.com/betagouv/ma-cantine/issues/6589)) ([ca1806d](https://github.com/betagouv/ma-cantine/commit/ca1806dcfc6052f9fa870d9366e51b37777c8335))


### Documentation

* **API Stats:** ajoute les enum pour les filtres sectors, departments & regions ([#6584](https://github.com/betagouv/ma-cantine/issues/6584)) ([30f7778](https://github.com/betagouv/ma-cantine/commit/30f77784d71c32812874135d6f7c69278b933b4f))

## [2026.25.0](https://github.com/betagouv/ma-cantine/compare/v2026.24.0...v2026.25.0) (2026-03-30)


### Nouveautés

* **Ressources:** ajout clausier et mise à jour protocole de pesée ([#6576](https://github.com/betagouv/ma-cantine/issues/6576)) ([fd6dae4](https://github.com/betagouv/ma-cantine/commit/fd6dae4a51abfd36dfd189f3cf8b4bfefc8b526f))


### Améliorations

* **Admin:** Cantines: dans la liste des Diagnostics, afficher (et lien vers) le déclarant ([#6578](https://github.com/betagouv/ma-cantine/issues/6578)) ([aabdd2b](https://github.com/betagouv/ma-cantine/commit/aabdd2bbb4eefbf8f0ebd9b79c7a882357fb915a))
* **Admin:** Utilisateurs: affiche en bas la liste des diagnostics télédéclarés ([#6581](https://github.com/betagouv/ma-cantine/issues/6581)) ([77fc1f3](https://github.com/betagouv/ma-cantine/commit/77fc1f30ade1ab2c92177f6f52ae6aa9944f28f1))
* **Télédéclaration:** ajoute dans la config la nouvelle date de fin de campagne (prolongation au 15 avril minuit) ([#6575](https://github.com/betagouv/ma-cantine/issues/6575)) ([0638abe](https://github.com/betagouv/ma-cantine/commit/0638abe910788a3e453590b29a13f14df09dd9ee))


### Technique

* **Admin:** Cantines: accélère le chargement pour les cantines avec bcp de diagnostics (bon ok y'a pas eu encore tant de campagnes que ca :) ([#6580](https://github.com/betagouv/ma-cantine/issues/6580)) ([9d7faa6](https://github.com/betagouv/ma-cantine/commit/9d7faa62f6469b6d52d17c51679834fb81497588))
* **Admin:** Utilisateurs: accélère le chargement pour les utilisateurs avec bcp de cantines ([#6579](https://github.com/betagouv/ma-cantine/issues/6579)) ([6d9ede3](https://github.com/betagouv/ma-cantine/commit/6d9ede30d87a842d195c5a1cba825fbc9d057e72))

## [2026.24.0](https://github.com/betagouv/ma-cantine/compare/v2026.23.0...v2026.24.0) (2026-03-27)


### Nouveautés

* **Cantines:** SIRET & SIREN: récupérer les données géo en temps réel à la mise à jour aussi ([#6570](https://github.com/betagouv/ma-cantine/issues/6570)) ([c5efac6](https://github.com/betagouv/ma-cantine/commit/c5efac6ae34d40166328d22b741600c34512d00f))


### Améliorations

* **Bandeau:** Connecté, afficher un texte légèrement différent au sujet de la prolongation ([#6567](https://github.com/betagouv/ma-cantine/issues/6567)) ([680426b](https://github.com/betagouv/ma-cantine/commit/680426b88e9adca2d9e943ba2c058c8ae061dea0))
* **Bandeau:** Coté publique, rajouter une phrase sur la prolongation ([#6566](https://github.com/betagouv/ma-cantine/issues/6566)) ([9d1b44d](https://github.com/betagouv/ma-cantine/commit/9d1b44db2c75174cda7bd92347b527f37a8dc76c))
* **Open Data:** Data Gouv: dans l'url des fichiers exportés, indiquer l'heure en plus de la date (v2) ([#6572](https://github.com/betagouv/ma-cantine/issues/6572)) ([03f9ec8](https://github.com/betagouv/ma-cantine/commit/03f9ec8fdd1f92dfb4dd826d4a339e19d3004b4e))
* **Secteurs d'activités:** enlever l'obligation 'administration de tutelle' pour le secteur 'Autres structures d'enseignement' ([#6569](https://github.com/betagouv/ma-cantine/issues/6569)) ([3a4f8b8](https://github.com/betagouv/ma-cantine/commit/3a4f8b86a8324d16512cbc3ebc8ec327f40201c9))

## [2026.23.0](https://github.com/betagouv/ma-cantine/compare/v2026.22.0...v2026.23.0) (2026-03-25)


### Nouveautés

* **1TD1Site:** Script de génération des bilans des satellites pour 2024 ([#5627](https://github.com/betagouv/ma-cantine/issues/5627)) ([4072b3c](https://github.com/betagouv/ma-cantine/commit/4072b3c3f570ff52b5f477c3d9d4107d41bbea40))
* **Observatoire:** brancher 1TD1Site pour 2024 ([#6472](https://github.com/betagouv/ma-cantine/issues/6472)) ([55c0219](https://github.com/betagouv/ma-cantine/commit/55c0219b1a76983ed14a52fb09dc54e62130fec4))
* **Observatoire:** indique la mention de sites télédéclarés pour 2024 ([#6500](https://github.com/betagouv/ma-cantine/issues/6500)) ([29d6db2](https://github.com/betagouv/ma-cantine/commit/29d6db2263fc84e7976969ae494f4c4267343fb1))
* **Télédéclarations:** exclure par défaut des querysets les bilans générés [1TD1Site] ([#6471](https://github.com/betagouv/ma-cantine/issues/6471)) ([f8a96d2](https://github.com/betagouv/ma-cantine/commit/f8a96d209b52a71ba03afc8b2d6ace4932286231))
* **Télédéclarations:** met à jour les tests pour les données aggrégées dans le script 1TD1SITE ([#6469](https://github.com/betagouv/ma-cantine/issues/6469)) ([c7c6bf0](https://github.com/betagouv/ma-cantine/commit/c7c6bf079bcdbf79ebe224d52ce57ecfc0be91be))


### Améliorations

* **Diagnostics:** script pour remplir le champ `invalid_reason_list` ([#6455](https://github.com/betagouv/ma-cantine/issues/6455)) ([a58d906](https://github.com/betagouv/ma-cantine/commit/a58d906675939a7a8718fe0b8a22761a5f3cd202))


### Technique

* **1TD1Site:** améliore la gestion des arrondis dans le script de génération (yearly_meal_count en int ; decimal 2 places) ([#6473](https://github.com/betagouv/ma-cantine/issues/6473)) ([dc0707a](https://github.com/betagouv/ma-cantine/commit/dc0707a279aceb8594f206e90399e58810362ebc))
* **1TD1Site:** derniers petits ajustements avant MEP (pour 2024) 🚀 ([#6517](https://github.com/betagouv/ma-cantine/issues/6517)) ([c86f4e3](https://github.com/betagouv/ma-cantine/commit/c86f4e3d5495f927685a1a150a4fffb984d4f54c))
* **1TD1Site:** rebase sur staging ([942bca6](https://github.com/betagouv/ma-cantine/commit/942bca64a0175fd19289736176d3045843e63246))
* **Diagnostics:** nouveaux querysets pour permettre d'utiliser les TD générées de 2024 [1TD1Site] ([#6468](https://github.com/betagouv/ma-cantine/issues/6468)) ([c379115](https://github.com/betagouv/ma-cantine/commit/c37911514881ade4328690463521bd36ab1c900f))
* **Diagnostics:** renommer historical_valid_td en valid_td_all_years pour clarifier ([#6467](https://github.com/betagouv/ma-cantine/issues/6467)) ([44f87f8](https://github.com/betagouv/ma-cantine/commit/44f87f8d594c9dbe284ccae3380c8bc7843d711c))
* **Diagnostics:** séparer certaines querysets en queries pour faciliter leur réutilisation [1TD1Site] ([#6466](https://github.com/betagouv/ma-cantine/issues/6466)) ([b5648d4](https://github.com/betagouv/ma-cantine/commit/b5648d42edf93d5cd649a4a1c0c4bef325ec3b33))

## [2026.22.0](https://github.com/betagouv/ma-cantine/compare/v2026.21.4...v2026.22.0) (2026-03-25)


### Nouveautés

* **Cantines:** SIREN: récupérer les données géo en temps réel (au lieu d'attendre 1h puis le lendemain) ([#6556](https://github.com/betagouv/ma-cantine/issues/6556)) ([75e3345](https://github.com/betagouv/ma-cantine/commit/75e3345db9a16e8cedc0330af99c41a9211c73fc))


### Améliorations

* **Admin:** Cantines: afficher les champs TextChoices et leurs valeurs (modes de gestion, modes de production, modèles économiques, administrations de tutelle) ([#6562](https://github.com/betagouv/ma-cantine/issues/6562)) ([656c75d](https://github.com/betagouv/ma-cantine/commit/656c75d262fed34c970f8da4f0fb716922919e1c))
* **Admin:** Cantines: dans la vue list, ajouter un lien vers le groupe (et évite que ca prenne trop de px) ([#6558](https://github.com/betagouv/ma-cantine/issues/6558)) ([ac1e319](https://github.com/betagouv/ma-cantine/commit/ac1e31955b256201771615b96b47aea99c9de2a5))
* **Admin:** Cantines: ne pas prefixer les noms avec 'Cantines' ([#6559](https://github.com/betagouv/ma-cantine/issues/6559)) ([f86ab7e](https://github.com/betagouv/ma-cantine/commit/f86ab7efa2a345cf0a2ef3e03c195495d6d695a1))
* **Admin:** remplacer la liste des secteurs M2M par leur valeurs TextChoices ([#6557](https://github.com/betagouv/ma-cantine/issues/6557)) ([95320e7](https://github.com/betagouv/ma-cantine/commit/95320e70471c01afd4cda94e118a9c3b4bc869d5))


### Corrections (bugs, typos...)

* **API Stats:** répare les filtres sector & pat (sur les infos snapshots) ([#6553](https://github.com/betagouv/ma-cantine/issues/6553)) ([41b2b2e](https://github.com/betagouv/ma-cantine/commit/41b2b2e08f82e07c623edbbd2fc21af80503b05c))
* **Cantines:** Données géo: ne pas lancer le géo bot si le pat est manquant (pas tous les communes sont rattachées à un pat) ([#6555](https://github.com/betagouv/ma-cantine/issues/6555)) ([be7dd23](https://github.com/betagouv/ma-cantine/commit/be7dd23fef7e1f47aec8240c264fde7f531ede85))


### Technique

* **Admin:** réutiliser ReadOnlyAdminMixin à certains endroits ([#6560](https://github.com/betagouv/ma-cantine/issues/6560)) ([4be03ce](https://github.com/betagouv/ma-cantine/commit/4be03cee2a32e8c3b53dc45db861d32fe63604c7))

## [2026.21.4](https://github.com/betagouv/ma-cantine/compare/v2026.21.3...v2026.21.4) (2026-03-24)


### Améliorations

* **Télédéclarations:** lors de la màj du champ declaration_donnees_2025, ignorer les TD sans appro ([#6551](https://github.com/betagouv/ma-cantine/issues/6551)) ([43649ec](https://github.com/betagouv/ma-cantine/commit/43649ec477b27c3852bbd65456fd1d34ebd16330))
* **Télédéclarations:** mettre à jour le champ declaration_donnees_2025 en temps réel post télédéclaration (et post annulation) ([#6531](https://github.com/betagouv/ma-cantine/issues/6531)) ([9a2e508](https://github.com/betagouv/ma-cantine/commit/9a2e508332c4bb811fd3bd82a082ac6f2e3b69d4))


### Corrections (bugs, typos...)

* **Télédéclarations:** améliore le script qui stock les champs pourcentage_ & objectifs_egalim_atteints ([#6549](https://github.com/betagouv/ma-cantine/issues/6549)) ([048229e](https://github.com/betagouv/ma-cantine/commit/048229e787e032279d7268aa2aef101e6c1ce1de))


### Technique

* **Tâches asynchrones:** met le paramètre CONN_MAX_AGE à 0 coté Celery ([#6552](https://github.com/betagouv/ma-cantine/issues/6552)) ([b16c409](https://github.com/betagouv/ma-cantine/commit/b16c4099713d286c5b35dc3d933afdb1625f2ba7))
* **Tâches asynchrones:** rajouter un health check sur la DB Postgres (pour éviter les connexions qui tombent) ([#6547](https://github.com/betagouv/ma-cantine/issues/6547)) ([1246f84](https://github.com/betagouv/ma-cantine/commit/1246f84bb5cfc5441077970f1ddf9c7aef322789))
* **Télédéclarations:** bouge une ancienne commande pour les données géo des TD 2021-2022 dans le fichier commun ([#6545](https://github.com/betagouv/ma-cantine/issues/6545)) ([bc42030](https://github.com/betagouv/ma-cantine/commit/bc42030898c11c1925065628cdf5c8cbc719345c))

## [2026.21.3](https://github.com/betagouv/ma-cantine/compare/v2026.21.2...v2026.21.3) (2026-03-20)


### Améliorations

* **Cantines:** Données géo: améliorer le script de réinitialisation des données géo en cas d'incohérences (pour cleaner la base) ([#6540](https://github.com/betagouv/ma-cantine/issues/6540)) ([e0884e8](https://github.com/betagouv/ma-cantine/commit/e0884e88b7c3728227d90e297c538c35b14c6039))
* **Cantines:** Données géo: script pour récupérer toutes les infos géo d'API Recherche Entreprises (par siret) et stocker dans un fichier csv ([#6538](https://github.com/betagouv/ma-cantine/issues/6538)) ([dd7ee3e](https://github.com/betagouv/ma-cantine/commit/dd7ee3e5944c93be5477d40047296c932a16f3c4))
* **Ressources:** ajout d'1 pdf & modification d'1 xlsx ([#6537](https://github.com/betagouv/ma-cantine/issues/6537)) ([f2c0ecd](https://github.com/betagouv/ma-cantine/commit/f2c0ecd529df588f0fb4148744ee1655eee2a32d))


### Technique

* **Cantines:** Données géo: lancer le géobot aussi sur les cantines supprimées. Ajout de logs ([#6542](https://github.com/betagouv/ma-cantine/issues/6542)) ([29b9bde](https://github.com/betagouv/ma-cantine/commit/29b9bde5fbff09cadc7e44ff6b9954c1cf40c005))

## [2026.21.2](https://github.com/betagouv/ma-cantine/compare/v2026.21.1...v2026.21.2) (2026-03-19)


### Améliorations

* **Cantines:** lorsque le city_insee_code est modifié, réinitialiser les champs géo ([#6534](https://github.com/betagouv/ma-cantine/issues/6534)) ([bc29b13](https://github.com/betagouv/ma-cantine/commit/bc29b1335b30b8b1af2a35380807cbe0f7f95a47))
* **Open Data:** Data Gouv: dans l'url des fichiers exportés, indiquer l'heure en plus de la date ([#6536](https://github.com/betagouv/ma-cantine/issues/6536)) ([461f5ae](https://github.com/betagouv/ma-cantine/commit/461f5aec95e61faf6828250b26db7b68a1f5e8d5))
* **Utilisateurs:** ne pas tenter de mettre en minuscule les emails des qq utilisateurs qui conflictent avec un autre compte ([#6529](https://github.com/betagouv/ma-cantine/issues/6529)) ([a8788c9](https://github.com/betagouv/ma-cantine/commit/a8788c989961854047b8b9a3cc0008d6a188754e))


### Corrections (bugs, typos...)

* **Cantines:** ne plus rendre le champs "siret" obligatoire pour la modification d'une cantine via API ([#6527](https://github.com/betagouv/ma-cantine/issues/6527)) ([f1d4698](https://github.com/betagouv/ma-cantine/commit/f1d4698ea2e3761d9ba363c81b2546cc7c5ba003))
* **Télédéclaration:** corrige l'affichage du badge "À télédéclarer" pour un RSAT qui rejoind un groupe après avoir fait son bilan ([#6535](https://github.com/betagouv/ma-cantine/issues/6535)) ([e221002](https://github.com/betagouv/ma-cantine/commit/e221002913310db5bba89a1d62d4dfb69b493e6d))
* **Télédéclarations:** corrige le total de remplissage automatique pour la catégorie France ([#6532](https://github.com/betagouv/ma-cantine/issues/6532)) ([0597446](https://github.com/betagouv/ma-cantine/commit/059744645906efc08cfe608c4a068093128cff39))
* **Télédéclarations:** corrige les montants incorrectes de la modale de prévisualisation ([#6528](https://github.com/betagouv/ma-cantine/issues/6528)) ([d1b3ebf](https://github.com/betagouv/ma-cantine/commit/d1b3ebf0504351f43a1130af81732c472538c84c))
* **Télédéclarations:** ne pas calculer le champ viande origine France si la valeur est "je ne sais pas" dans la TD ([#6533](https://github.com/betagouv/ma-cantine/issues/6533)) ([c7d95ef](https://github.com/betagouv/ma-cantine/commit/c7d95efc31ec804b242bcf49889e402744d76e87))

## [2026.21.1](https://github.com/betagouv/ma-cantine/compare/v2026.21.0...v2026.21.1) (2026-03-18)


### Améliorations

* **Cantines:** Données géo: ne pas les ré-initialiser au changement de SIREN ([#6522](https://github.com/betagouv/ma-cantine/issues/6522)) ([2535e08](https://github.com/betagouv/ma-cantine/commit/2535e0859544d5939436911b0ec1ee896a0569b9))
* **ETL:** màj de pandas & sqlalchemy. permet de synchroniser les tables DW sans casser dbt ([#6521](https://github.com/betagouv/ma-cantine/issues/6521)) ([14ab5da](https://github.com/betagouv/ma-cantine/commit/14ab5da768cc68185ce8abcb6210e2c037a6cc9a))
* **Télédéclarations:** ajouter les champs epci & pat_list dans les snapshots ([#6518](https://github.com/betagouv/ma-cantine/issues/6518)) ([6a3c8c4](https://github.com/betagouv/ma-cantine/commit/6a3c8c42a235e6842010bbe99390f3bb204d38f4))
* **Télédéclarations:** remplir les satellites_snapshot avec les epci & pat_list (à partir de leur city_insee_code) (v16 only) ([#6520](https://github.com/betagouv/ma-cantine/issues/6520)) ([d09002b](https://github.com/betagouv/ma-cantine/commit/d09002b49b94cea39bcac467e39b9b907dd3dc47))
* **Utilisateurs:** stocker l'email en minuscule pour éviter des erreurs de synchro Brevo ([#6524](https://github.com/betagouv/ma-cantine/issues/6524)) ([21f1d1a](https://github.com/betagouv/ma-cantine/commit/21f1d1a8208b4a538958bb44ab1237918a689726))


### Corrections (bugs, typos...)

* **API Stats:** les filtres sont maintenant effectués sur les infos snapshot de la cantine qui a TD (et non la FK) ([#6498](https://github.com/betagouv/ma-cantine/issues/6498)) ([0f800fc](https://github.com/betagouv/ma-cantine/commit/0f800fc98cdac55071eb6cbc427b454e5a8c6f33))
* **Imports:** Cantines: bloquer l'ajout de restaurants SAT si le groupe a un bilan télédéclaré pendant la campagne ([#6523](https://github.com/betagouv/ma-cantine/issues/6523)) ([7b34034](https://github.com/betagouv/ma-cantine/commit/7b34034346fbb1eeff05fb9e4a4e03e28cd9597a))


### Technique

* **Secteurs:** enlève la référence à l'ancien M2M sur qq serializers cantines ([#6490](https://github.com/betagouv/ma-cantine/issues/6490)) ([cb93359](https://github.com/betagouv/ma-cantine/commit/cb933592de16f3a2a6641407f0fa4d5729bbd10e))
* **Tests:** suite à parallel, rajouter tblib pour avoir de meilleurs logs d'erreurs ([#6525](https://github.com/betagouv/ma-cantine/issues/6525)) ([3d3c279](https://github.com/betagouv/ma-cantine/commit/3d3c279c8e390bf8a629ca6a4e6e7c2da8f0f6ed))

## [2026.21.0](https://github.com/betagouv/ma-cantine/compare/v2026.20.1...v2026.21.0) (2026-03-17)


### Nouveautés

* **ETL:** scripts pour basculer certaines tables brutes vers le Data Warehouse ([#6427](https://github.com/betagouv/ma-cantine/issues/6427)) ([ecc4874](https://github.com/betagouv/ma-cantine/commit/ecc4874492b4538f9c0b85a16912301ac725e1b0))


### Améliorations

* **Brevo:** script pour comparer un export des contacts Brevo avec les utilisateurs Django ([#6510](https://github.com/betagouv/ma-cantine/issues/6510)) ([5324daf](https://github.com/betagouv/ma-cantine/commit/5324daf2aa4221d2466a9c439ffba67cdc9dcc35))
* **Brevo:** Utilisateurs: détecter le changement d'email et réinitialiser les infos Brevo ([#6513](https://github.com/betagouv/ma-cantine/issues/6513)) ([a1d7142](https://github.com/betagouv/ma-cantine/commit/a1d7142adbe0fdf7f248da289548535750ea719d))
* **Celery:** ajouter d'avantage d'info dans les résultats des tâches ([#6509](https://github.com/betagouv/ma-cantine/issues/6509)) ([0191f8d](https://github.com/betagouv/ma-cantine/commit/0191f8da47a0ec7de27c8b36cf3e0abc72abf858))
* **Exports:** augmenter la fréquence des exports cantines (Metabase & Open Data) (toutes les nuits --&gt; toutes les 6h) ([#6508](https://github.com/betagouv/ma-cantine/issues/6508)) ([7e9f1e3](https://github.com/betagouv/ma-cantine/commit/7e9f1e3d937489bd4c68a069c18ad0262bf0f19b))
* **Utilisateurs:** détecter un changement dans un champ grâce à django-dirtyfields ([#6511](https://github.com/betagouv/ma-cantine/issues/6511)) ([f31adf0](https://github.com/betagouv/ma-cantine/commit/f31adf0a71ffc620b0f7be3b9b99445205f26e20))

## [2026.20.1](https://github.com/betagouv/ma-cantine/compare/v2026.20.0...v2026.20.1) (2026-03-16)


### Améliorations

* **API Stats:** utiliser le nouveau champ 'objectifs_egalim_atteints' pour calculer le pourcentage de 'Télédéclarations qui ont atteint l'objectif EGalim' ([#6501](https://github.com/betagouv/ma-cantine/issues/6501)) ([5fd9135](https://github.com/betagouv/ma-cantine/commit/5fd9135a0f9a29635e04a27a5ca1664fca7c84b2))
* **Celery:** config supplémentaire pour tenter de mieux gérer le timeout ([#6444](https://github.com/betagouv/ma-cantine/issues/6444)) ([1e42d64](https://github.com/betagouv/ma-cantine/commit/1e42d64b74d42b3b04c11561c84e1380aa3f5494))
* **Metabase:** Télédéclarations: utiliser les nouveaux champs pourcentage_* pour les ratio_* au lieu de les recalculer ([#6502](https://github.com/betagouv/ma-cantine/issues/6502)) ([c1924a5](https://github.com/betagouv/ma-cantine/commit/c1924a5b8fdbdcec9142a355e11b4f246e7072d3))
* **Observatoire:** prend en compte la date de suppression d'une cantine pour le filtre année ([#6504](https://github.com/betagouv/ma-cantine/issues/6504)) ([fd7adf7](https://github.com/betagouv/ma-cantine/commit/fd7adf7b3a0f3477c19892fdf1fc56ad00a14434))
* **Open Data:** Télédéclarations: utiliser les nouveaux champs pourcentage_* pour les ratio_* au lieu de les recalculer ([#6503](https://github.com/betagouv/ma-cantine/issues/6503)) ([62c64b6](https://github.com/betagouv/ma-cantine/commit/62c64b6e4c52236fb5b432490d64e96e4895cfe9))
* **Télédéclarations:** pour les TD des campagnes 2023 à 2025, remplir leur sector_list à partir de leur sectors ([#6400](https://github.com/betagouv/ma-cantine/issues/6400)) ([497fc79](https://github.com/betagouv/ma-cantine/commit/497fc7908591d1855eea220685a05d3818790fd2))
* **Télédéclarations:** remplir les canteen_snapshot avec les epci & pat_list (à partir de leur city_insee_code) ([#6475](https://github.com/betagouv/ma-cantine/issues/6475)) ([2cfe61c](https://github.com/betagouv/ma-cantine/commit/2cfe61cbf28cea3633afa4b51c4ebfbd5ffec9b9))


### Corrections (bugs, typos...)

* **Observatoire:** affiche la date du jour si la date de fin de la campagne est supérieure ([#6505](https://github.com/betagouv/ma-cantine/issues/6505)) ([93c0993](https://github.com/betagouv/ma-cantine/commit/93c0993cec62c490c61b6a5468096ec5bba99fc4))

## [2026.20.0](https://github.com/betagouv/ma-cantine/compare/v2026.19.1...v2026.20.0) (2026-03-16)


### Nouveautés

* **Tableau de bord:** remplacer le badge "À compléter" par un bouton qui renvoit vers le bilan ([#6492](https://github.com/betagouv/ma-cantine/issues/6492)) ([e623dd6](https://github.com/betagouv/ma-cantine/commit/e623dd611bdc00613e29d197b86effec146fb268))
* **Télédéclarations:** stocker le pourcentage_bio, pourcentage_egalim, pourcentage_egalim_hors_bio & objectifs_egalim_atteints + afficher dans l'admin + calculer à chaque TD + commande pour remplir les anciennes TD ([#6481](https://github.com/betagouv/ma-cantine/issues/6481)) ([903ee65](https://github.com/betagouv/ma-cantine/commit/903ee65096a541d26b5bb2290fd1abc433bb2e2f))


### Améliorations

* **Admin:** Cantines: ajout d'une phrase d'explication pour le champs declaration_donnees_2025 (frequence nuit) ([#6495](https://github.com/betagouv/ma-cantine/issues/6495)) ([84f260f](https://github.com/betagouv/ma-cantine/commit/84f260fa048518ac3cc45ec1216201b159f7589a))
* **Admin:** Cantines: ajout des phrases explicatives pour les champs géo et le code insee ([#6493](https://github.com/betagouv/ma-cantine/issues/6493)) ([afd81db](https://github.com/betagouv/ma-cantine/commit/afd81dbb77aabb151af46e18848e6a28a291ea8a))
* **Metabase:** Télédéclarations: rajoute le champ is_filled aux exports ([#6491](https://github.com/betagouv/ma-cantine/issues/6491)) ([f6b8930](https://github.com/betagouv/ma-cantine/commit/f6b8930aa329afe9989503b739f7f021d4db073f))


### Corrections (bugs, typos...)

* **Suivi des achats:** augmente la pagination de 10 à 500 ([#6489](https://github.com/betagouv/ma-cantine/issues/6489)) ([96d6dd0](https://github.com/betagouv/ma-cantine/commit/96d6dd01eeb7da1736a1edbfdaa2902e87daff0c))


### Technique

* **Brevo:** simplifie le code d'inscription à la newsletter ([#6486](https://github.com/betagouv/ma-cantine/issues/6486)) ([9679ac9](https://github.com/betagouv/ma-cantine/commit/9679ac9061251dff3f3b8df9a1df9466e63bc28d))

## [2026.19.1](https://github.com/betagouv/ma-cantine/compare/v2026.19.0...v2026.19.1) (2026-03-13)


### Améliorations

* **Données Géo:** nouveau script pour récupérer toutes les communes AVEC leur codes EPCI ([#6476](https://github.com/betagouv/ma-cantine/issues/6476)) ([5da578d](https://github.com/betagouv/ma-cantine/commit/5da578d8b8d4fabcae5847da3758f2390662c229))


### Technique

* **API:** Swagger: répare tous les warnings renvoyés quand la page est chargée ([#6482](https://github.com/betagouv/ma-cantine/issues/6482)) ([544df18](https://github.com/betagouv/ma-cantine/commit/544df185a4f3ba0f70be996923916fcab7dfee8e))
* **Cantines:** rajoute un prefetch_related sur annotate_with_is_managed_by_user ([#6487](https://github.com/betagouv/ma-cantine/issues/6487)) ([657932f](https://github.com/betagouv/ma-cantine/commit/657932f39bb348d7b1d335f4831e9fc9017bc0ff))
* **ETL:** afficher la durée prise par pandas pour insert l'export. Améliorer le dataset_name ([#6485](https://github.com/betagouv/ma-cantine/issues/6485)) ([81ddb65](https://github.com/betagouv/ma-cantine/commit/81ddb6560df3608b310de4ef90266348bdfbe32a))
* **Tests:** les faire tourner 2x plus rapidement grâce à --parallel ([#6483](https://github.com/betagouv/ma-cantine/issues/6483)) ([b8307c4](https://github.com/betagouv/ma-cantine/commit/b8307c4332be17953ac21b7f2389fd549ddc434a))
* **Tests:** rajouter SKIP_TESTS_THAT_REQUIRE_INTERNET aux récentes suites de tests liés aux imports ([#6484](https://github.com/betagouv/ma-cantine/issues/6484)) ([98e2e88](https://github.com/betagouv/ma-cantine/commit/98e2e888f2f04617a2f8533a1532c2828540c970))

## [2026.19.0](https://github.com/betagouv/ma-cantine/compare/v2026.18.0...v2026.19.0) (2026-03-06)


### Nouveautés

* **Ressources:** ajout des supports du webinaire grandes collectivités ([#6470](https://github.com/betagouv/ma-cantine/issues/6470)) ([b476c6c](https://github.com/betagouv/ma-cantine/commit/b476c6c7e02613f01baa1f9bf7cf30edf6b34f88))


### Améliorations

* **Observatoire:** améliore les filtres avec recherche ([#6465](https://github.com/betagouv/ma-cantine/issues/6465)) ([7716c42](https://github.com/betagouv/ma-cantine/commit/7716c42fe18d8045e4258716b0ef4ceccaed38df))


### Technique

* **Diagnostics:** filtrer aussi les armées à partir des infos des canteen_snapshot [1TD1Site] ([#6453](https://github.com/betagouv/ma-cantine/issues/6453)) ([c47e206](https://github.com/betagouv/ma-cantine/commit/c47e20640f4732bc7c314dddefee1afb20614adc))
* **Tests:** ne pas les lancer si il y a une juste un changement .md ou .pdf ([#6459](https://github.com/betagouv/ma-cantine/issues/6459)) ([5d99b28](https://github.com/betagouv/ma-cantine/commit/5d99b28f0ef3c28c009cada35f2625a14448812a))

## [2026.18.0](https://github.com/betagouv/ma-cantine/compare/v2026.17.0...v2026.18.0) (2026-03-04)


### Nouveautés

* **Ressources:** ajout de la présentation et résultat du sondage - webinaire petites collectivités ([#6454](https://github.com/betagouv/ma-cantine/issues/6454)) ([88b119e](https://github.com/betagouv/ma-cantine/commit/88b119e19d410941c6dc128388fa6c64fb8f5c12))


### Améliorations

* **Observatoire:** mise à jour de textes ([#6450](https://github.com/betagouv/ma-cantine/issues/6450)) ([a0281f9](https://github.com/betagouv/ma-cantine/commit/a0281f93e369e3fd95edae1e8a5c9bfca3344673))


### Corrections (bugs, typos...)

* **Gaspillage alimentaire:** corrige l'erreur d'arrondi des décimales ([#6449](https://github.com/betagouv/ma-cantine/issues/6449)) ([ed122c1](https://github.com/betagouv/ma-cantine/commit/ed122c12f950555a7479c54406f46c2a88c1c71f))
* **Tests:** répare 2 flaky tests (ils étaient mal mockés) ([#6457](https://github.com/betagouv/ma-cantine/issues/6457)) ([cae15e9](https://github.com/betagouv/ma-cantine/commit/cae15e9308b96220f4feeaba0880ef2dc06071cb))

## [2026.17.0](https://github.com/betagouv/ma-cantine/compare/v2026.16.1...v2026.17.0) (2026-03-02)


### Nouveautés

* **Observatoire:** ajoute un message d'alerte pour prévenir de l'incohérence des chiffres ([#6446](https://github.com/betagouv/ma-cantine/issues/6446)) ([aa9d899](https://github.com/betagouv/ma-cantine/commit/aa9d89951c2052a7e25015c2022191cde0beccb6))
* **Ressources:** ajout tableur xlsx suivis des achats ([#6426](https://github.com/betagouv/ma-cantine/issues/6426)) ([d1384de](https://github.com/betagouv/ma-cantine/commit/d1384ded331fb1185cec903a8e1612d12e6eae15))


### Corrections (bugs, typos...)

* **Import:** corrige l'affichage de la modale de succès alors que l'import n'a pas fonctionné ([#6448](https://github.com/betagouv/ma-cantine/issues/6448)) ([4e8c2d6](https://github.com/betagouv/ma-cantine/commit/4e8c2d614541f6bc3037bb2e57fb1ac5cb483ff3))

## [2026.16.1](https://github.com/betagouv/ma-cantine/compare/v2026.16.0...v2026.16.1) (2026-02-25)


### Améliorations

* **IA:** Claude & Github Copilot instructions (.md) ([#6419](https://github.com/betagouv/ma-cantine/issues/6419)) ([1f9ed03](https://github.com/betagouv/ma-cantine/commit/1f9ed0367b088f501353f64f240844909a59dd46))
* **Télédéclarations:** nouveau champ `invalid_reason_list` pour indiquer la raison de la non prise en compte de certains bilans dans les stats (chaîne de traitement) [1TD1Site] ([#5753](https://github.com/betagouv/ma-cantine/issues/5753)) ([307b20d](https://github.com/betagouv/ma-cantine/commit/307b20d989e728ae1fa24604fbb0acd30e235537))
* **Utilisateurs:** stocker toutes les nuits le nombre de bilans à TD (NB_CANTINES_TD_TODO_2025) ([#6424](https://github.com/betagouv/ma-cantine/issues/6424)) ([caf40f5](https://github.com/betagouv/ma-cantine/commit/caf40f5201784926b998ce98121169e36d2afdd2))


### Corrections (bugs, typos...)

* **Télédéclarations:** lorsqu'une TD est annulée, vider aussi les snapshots ([#6423](https://github.com/betagouv/ma-cantine/issues/6423)) ([736c13a](https://github.com/betagouv/ma-cantine/commit/736c13aaa54e82dc69b240ef4bf2534a670023dc))


### Technique

* **deps:** mise à jour Django de 5.1.15 à 5.2.11 (et aussi DRF & Wagtail) ([#6390](https://github.com/betagouv/ma-cantine/issues/6390)) ([5e3bf0b](https://github.com/betagouv/ma-cantine/commit/5e3bf0b4c60aa65ef6786864a933ff293764326c))

## [2026.16.0](https://github.com/betagouv/ma-cantine/compare/v2026.15.1...v2026.16.0) (2026-02-20)


### Nouveautés

* **Export:** ajoute les cantines enregistrées via SIREN ([#6409](https://github.com/betagouv/ma-cantine/issues/6409)) ([09ddaf2](https://github.com/betagouv/ma-cantine/commit/09ddaf2fe8d508faa8a15ee57e4002a6f704b600))
* **Header:** supprime le bandeau rappel conso ([#6384](https://github.com/betagouv/ma-cantine/issues/6384)) ([d7468bc](https://github.com/betagouv/ma-cantine/commit/d7468bc6baa5d96ce6b30667dc9d0af1e1cc4149))
* **Imports:** Bilans détaillés: nouvelle page dédié aux imports de bilans détaillés ([#6397](https://github.com/betagouv/ma-cantine/issues/6397)) ([f80fe49](https://github.com/betagouv/ma-cantine/commit/f80fe495751eb5f6b9060a4f451273fa38172d0c))
* **Imports:** Bilans détaillés: schéma dédié (compatible Validata) et logique backend pour permettre leur imports ([#6394](https://github.com/betagouv/ma-cantine/issues/6394)) ([f07b0f6](https://github.com/betagouv/ma-cantine/commit/f07b0f6fb3528ac526c8e473674c7efd951b0688))
* **Imports:** Bilans: création d'un nouvel import via id de la cantine ([#6393](https://github.com/betagouv/ma-cantine/issues/6393)) ([4a9de8d](https://github.com/betagouv/ma-cantine/commit/4a9de8d9ed52fec61e931c797410aa01dff0bcac))
* **Imports:** Cantines: création d'un fichier d'import pour les gestionnaires seulement ([#6383](https://github.com/betagouv/ma-cantine/issues/6383)) ([aaa743b](https://github.com/betagouv/ma-cantine/commit/aaa743b0dfb99eeb3bac846776f9e72b24c642f0))
* **Imports:** Cantines: création d'un fichier dédié pour la modification des cantines ([#6407](https://github.com/betagouv/ma-cantine/issues/6407)) ([c877578](https://github.com/betagouv/ma-cantine/commit/c877578c8daa7199d3acbdcade48c99c64cabb78))
* **Imports:** Cantines: créer un fichier dédié à la création de cantine ([#6395](https://github.com/betagouv/ma-cantine/issues/6395)) ([bc118a3](https://github.com/betagouv/ma-cantine/commit/bc118a3bd8baf57795494ab479973155a0f6594d))
* **Imports:** Cantines: supprime l'import admin ([#6387](https://github.com/betagouv/ma-cantine/issues/6387)) ([19716e8](https://github.com/betagouv/ma-cantine/commit/19716e8effa0c19418c82f7f320c866f3077d911))
* **Imports:** Mise à jour des textes de la page tampon ([#6411](https://github.com/betagouv/ma-cantine/issues/6411)) ([f8310c0](https://github.com/betagouv/ma-cantine/commit/f8310c0adc6c2a9e13237a70c9ee1f83c7db9b0a))


### Améliorations

* **Diagnostic:** repasse sur les champs et améliorer leur verbose_name (apostrophe, origine France, non applicable...) ([#6402](https://github.com/betagouv/ma-cantine/issues/6402)) ([5f59d84](https://github.com/betagouv/ma-cantine/commit/5f59d844112714c41821a4d0b231e4bec3fe281d))
* **Imports:** Cantines: créer un fichier pour les tests du schémas ([#6408](https://github.com/betagouv/ma-cantine/issues/6408)) ([a65b0ab](https://github.com/betagouv/ma-cantine/commit/a65b0abc45c5f9fdc177cbc84c5bf2f55d8b39d2))


### Corrections (bugs, typos...)

* **API Stats:** ne pas exclure les TD groupes des calculs TD (en attendant 1TD1Site) ([#6399](https://github.com/betagouv/ma-cantine/issues/6399)) ([81aa5de](https://github.com/betagouv/ma-cantine/commit/81aa5de9afb9cfec8da797eed7e16110b5dd7f50))
* **Cantines:** ne pas vérifier les champs de la cantine lors de sa revendication ([#6388](https://github.com/betagouv/ma-cantine/issues/6388)) ([d7d6ff1](https://github.com/betagouv/ma-cantine/commit/d7d6ff1cbe95931a566a6129eb8e945746b58f74))
* **Imports:** Achats: corrige l'erreur sur les prix ([#6389](https://github.com/betagouv/ma-cantine/issues/6389)) ([b386a54](https://github.com/betagouv/ma-cantine/commit/b386a54005052a79685efdbae539b03407c54be8))
* **Imports:** Bilans détaillés: répare le lien vers le fichier d'exemple ([#6404](https://github.com/betagouv/ma-cantine/issues/6404)) ([d2e4e68](https://github.com/betagouv/ma-cantine/commit/d2e4e683bdc40cb581981805e810aacd8d53b011))
* **Tableau de bord:** corrige l'erreur bloquante si une cantine n'a pas de mode de production ([#6410](https://github.com/betagouv/ma-cantine/issues/6410)) ([23e4994](https://github.com/betagouv/ma-cantine/commit/23e499465ed2274e2df2cd8aef628f607d4fe255))
* **Tests:** répare un test suite aux modifs géo récentes ([#6385](https://github.com/betagouv/ma-cantine/issues/6385)) ([cddd058](https://github.com/betagouv/ma-cantine/commit/cddd0588e300edc2fcbbef5a9b39a5bc99fe50e1))


### Technique

* **Imports:** Bilans simple: prefixer les tests & les fichiers (en amont des imports bilans détaillés) ([#6392](https://github.com/betagouv/ma-cantine/issues/6392)) ([cbb6673](https://github.com/betagouv/ma-cantine/commit/cbb6673dc79d40e5e5766432a3d2574986bf5824))
* **Imports:** Bilans: script pour générer (et mettre à jour) automatiquement le schéma ([#6398](https://github.com/betagouv/ma-cantine/issues/6398)) ([84f4c8c](https://github.com/betagouv/ma-cantine/commit/84f4c8c1b4f95c8444e355a0f1ab200c6a63d423))
* **Sentry:** ajoute les nouveaux imports cantines dans les erreurs à ignorer ([#6412](https://github.com/betagouv/ma-cantine/issues/6412)) ([c0c6f1a](https://github.com/betagouv/ma-cantine/commit/c0c6f1aa3dac9042d6b39574593c50d5ea01d50b))


### Documentation

* **Télédéclaration:** ajoute + d'infos dans le tableau des versions ([#6401](https://github.com/betagouv/ma-cantine/issues/6401)) ([b96f216](https://github.com/betagouv/ma-cantine/commit/b96f216596d008dc9e1f063b6ce669f29acaf443))

## [2026.15.1](https://github.com/betagouv/ma-cantine/compare/v2026.15.0...v2026.15.1) (2026-02-13)


### Améliorations

* **Cantine:** 2 nouveaux champs pour savoir si le SIRET est inconnu ou fermé ([#6376](https://github.com/betagouv/ma-cantine/issues/6376)) ([ed42151](https://github.com/betagouv/ma-cantine/commit/ed421514d1cd121b6da4ccb6ea6b85562752a1bb))


### Technique

* **API Recherche Entreprises:** récupérer les infos etat_administratif & date_fermeture. mocker d'avantage de données ([#6375](https://github.com/betagouv/ma-cantine/issues/6375)) ([b915226](https://github.com/betagouv/ma-cantine/commit/b9152269a23ad922648fcfcfc05123cf8c9e64b0))
* **Cantines:** script pour remplir les 2 nouveaux champs siret_ ([#6374](https://github.com/betagouv/ma-cantine/issues/6374)) ([2600721](https://github.com/betagouv/ma-cantine/commit/2600721eef05eec2ea0cb7d9c6338fefb29cbdf2))
* **Tests:** services dédiés pour Postgres & Redis ([#6380](https://github.com/betagouv/ma-cantine/issues/6380)) ([3215d12](https://github.com/betagouv/ma-cantine/commit/3215d1290d5291e252a9e231ef7f1ea0a4471764))

## [2026.15.0](https://github.com/betagouv/ma-cantine/compare/v2026.14.0...v2026.15.0) (2026-02-12)


### Nouveautés

* **Ressource:** ajout des supports webinaire sur la gestion concédée ([#6377](https://github.com/betagouv/ma-cantine/issues/6377)) ([2ad75b4](https://github.com/betagouv/ma-cantine/commit/2ad75b4574ac6081b12d5cefe964049cc2e7b8cb))

## [2026.14.0](https://github.com/betagouv/ma-cantine/compare/v2026.13.1...v2026.14.0) (2026-02-11)


### Nouveautés

* **Cantines:** API: nouvel endpoint pour générer la liste de ses cantines en xlsx ([#6369](https://github.com/betagouv/ma-cantine/issues/6369)) ([4339094](https://github.com/betagouv/ma-cantine/commit/43390941afa0b3f067bd32ba337bd6a3ec40695e))
* **Export cantines:** exporte uniquement les cantines SIRET ([#6372](https://github.com/betagouv/ma-cantine/issues/6372)) ([2f20263](https://github.com/betagouv/ma-cantine/commit/2f202636058f03920de3db78f713a5b203f47a9f))
* **Tableau de bord:** ajoute la modale d'export ([#6368](https://github.com/betagouv/ma-cantine/issues/6368)) ([fc2e25b](https://github.com/betagouv/ma-cantine/commit/fc2e25b161fec736c9ad58ce6b7ad38fe3a4c80b))


### Technique

* **Exports achats:** basculer l'endpoint dans un fichier dédié ([#6373](https://github.com/betagouv/ma-cantine/issues/6373)) ([4019ee9](https://github.com/betagouv/ma-cantine/commit/4019ee9cac65f524718c2473a2700f18e04a0ac5))

## [2026.13.1](https://github.com/betagouv/ma-cantine/compare/v2026.13.0...v2026.13.1) (2026-02-10)


### Améliorations

* **Achats:** API: améliorer les performances de la réponse 'liste' (avec/sans filtres) ([#6364](https://github.com/betagouv/ma-cantine/issues/6364)) ([8396fbf](https://github.com/betagouv/ma-cantine/commit/8396fbf46285c91f2e20a3e627185b48ae6ffd5a))
* **Brevo:** enlever de Django les emails de rappels 'pas de diagnostics' (les basculer sur Brevo) ([#6282](https://github.com/betagouv/ma-cantine/issues/6282)) ([74050c1](https://github.com/betagouv/ma-cantine/commit/74050c1a246be633f456f2730cf2e43672978cff))
* **OpenData:** Cantines: exporter le csv avec un séparateur virgule. répare l'export ([#6370](https://github.com/betagouv/ma-cantine/issues/6370)) ([b339895](https://github.com/betagouv/ma-cantine/commit/b339895776f1a3ab46b7f6199547980f066353be))
* **Utilisateurs:** Brevo: utiliser les données bilans stockées dans le champ 'data' ([#6367](https://github.com/betagouv/ma-cantine/issues/6367)) ([1a97587](https://github.com/betagouv/ma-cantine/commit/1a9758727b3e9ea4687f65f66b7137cd5785c417))
* **Utilisateurs:** stocker toutes les nuits des données en lien avec les bilans des cantines gérées ([#6112](https://github.com/betagouv/ma-cantine/issues/6112)) ([ffd78ea](https://github.com/betagouv/ma-cantine/commit/ffd78ea6eda0752971600c03859173f1fdcedb93))


### Technique

* **Imports:** Cantines: maintenant qu'on récupère les données géo à la création, plus besoin de le faire pendant les imports ([#6363](https://github.com/betagouv/ma-cantine/issues/6363)) ([a4a3399](https://github.com/betagouv/ma-cantine/commit/a4a33999647380d8947bd7e87c5224e772070a2d))
* **Tâches nocturnes:** Mettre à jour les infos cantines plus tôt dans la nuit (on va en avoir besoin pour Brevo) ([#6366](https://github.com/betagouv/ma-cantine/issues/6366)) ([290c995](https://github.com/betagouv/ma-cantine/commit/290c995ba0943685a32b38b394103ae90cd301e7))

## [2026.13.0](https://github.com/betagouv/ma-cantine/compare/v2026.12.0...v2026.13.0) (2026-02-09)


### Nouveautés

* **Header:** remplace le badge dans le header pour un bandeau d'information qui indique l'environnement ([#6358](https://github.com/betagouv/ma-cantine/issues/6358)) ([c91fc9d](https://github.com/betagouv/ma-cantine/commit/c91fc9d4745012e35cc77d261f32ddd6c572f89b))


### Corrections (bugs, typos...)

* **Événements:** s'assurer qu'on renvoit bien seulement les événements en cours et à venir ([#6361](https://github.com/betagouv/ma-cantine/issues/6361)) ([309ce97](https://github.com/betagouv/ma-cantine/commit/309ce97621b64536a41b66cfa48a4089081bb131))
* **Matomo:** distingue les imports achats par id et siret depuis le nom de l'évèment ([#6359](https://github.com/betagouv/ma-cantine/issues/6359)) ([a260851](https://github.com/betagouv/ma-cantine/commit/a2608510ab0e6e87f19257b0be74f7808b3884dc))
* **Télédéclaration:** corrige le calcul des totaux EGalim avec les valeurs performances et environnalités de prises en compte ([#6362](https://github.com/betagouv/ma-cantine/issues/6362)) ([f44eb46](https://github.com/betagouv/ma-cantine/commit/f44eb467b46f0c9590351f635a4762f94d981382))


### Documentation

* màj de la doc d'onboarding ([#6357](https://github.com/betagouv/ma-cantine/issues/6357)) ([fb32fe8](https://github.com/betagouv/ma-cantine/commit/fb32fe80113077d5e0fb5fd7f873f4b37b0a1fe4))

## [2026.12.0](https://github.com/betagouv/ma-cantine/compare/v2026.11.0...v2026.12.0) (2026-02-09)


### Nouveautés

* **Ressources:** ajout du support et sondages webinaire acteurs de terrain ([#6355](https://github.com/betagouv/ma-cantine/issues/6355)) ([e5301db](https://github.com/betagouv/ma-cantine/commit/e5301db99094d716f8e9fab762222359135b100b))


### Technique

* **Metabase:** enlève certaines fonctions plus utilisées ([#6353](https://github.com/betagouv/ma-cantine/issues/6353)) ([72fe0a7](https://github.com/betagouv/ma-cantine/commit/72fe0a733bddf9589563c4bf3c6d034aa400fe42))
* **Open Data:** simplifier l'export en gérant le line_ministry dans le serializer ([#6354](https://github.com/betagouv/ma-cantine/issues/6354)) ([f14a021](https://github.com/betagouv/ma-cantine/commit/f14a0212e80981a9b5e6e3c7f755f7971d47c3a7))

## [2026.11.0](https://github.com/betagouv/ma-cantine/compare/v2026.10.0...v2026.11.0) (2026-02-04)


### Nouveautés

* **Ressources:** ajout du support et des resultats des sondages du webinaire du 3 fevrier ([#6350](https://github.com/betagouv/ma-cantine/issues/6350)) ([857f7af](https://github.com/betagouv/ma-cantine/commit/857f7af20369cf0502f7fbcdaf78e1c70f57da8c))


### Améliorations

* **Metabase:** Télédéclarations: ne plus exporter les champs management_type & economic_model avec les prefix 'A) ' [1TD1Site] ([#6343](https://github.com/betagouv/ma-cantine/issues/6343)) ([1c91602](https://github.com/betagouv/ma-cantine/commit/1c91602a29b7716ffb487b9d30ebac3b919513b3))
* **Metabase:** Télédéclarations: utiliser les management_type & economic_model du satellite [1TD1Site] ([#6341](https://github.com/betagouv/ma-cantine/issues/6341)) ([aaff445](https://github.com/betagouv/ma-cantine/commit/aaff44517f0a016d24fa3262abf06fb39679d99a))
* **Open Data:** améliorer les exports des colonnes pat_list & pat_lib_list ([#6322](https://github.com/betagouv/ma-cantine/issues/6322)) ([47df57e](https://github.com/betagouv/ma-cantine/commit/47df57e874026ddeb83e171e31fdc989f1295818))
* **Open Data:** mettre à jour les fichiers d'exports Cantines & Télédéclarations (en local) ([#6352](https://github.com/betagouv/ma-cantine/issues/6352)) ([c3b1d68](https://github.com/betagouv/ma-cantine/commit/c3b1d6815e6915058b1fb6062591b72bbcbbf9f8))

## [2026.10.0](https://github.com/betagouv/ma-cantine/compare/v2026.9.0...v2026.10.0) (2026-02-03)


### Nouveautés

* **Ressource:** mise à jour antisèche et kit du télédéclarant ([#6346](https://github.com/betagouv/ma-cantine/issues/6346)) ([852ec2a](https://github.com/betagouv/ma-cantine/commit/852ec2a46977b5431f760f4ad095f9ad2e4301a0))

## [2026.9.0](https://github.com/betagouv/ma-cantine/compare/v2026.8.0...v2026.9.0) (2026-02-02)


### Nouveautés

* **Cantines:** ajoute une règle métier sur le ministère de tutelle ([#6319](https://github.com/betagouv/ma-cantine/issues/6319)) ([40e1514](https://github.com/betagouv/ma-cantine/commit/40e151426df61eef20439f56f65328cbd94598e5))
* **Imports:** Cantines: déplace la colonne "Administration de tutelle" dans l'import commun ([#6318](https://github.com/betagouv/ma-cantine/issues/6318)) ([756b73b](https://github.com/betagouv/ma-cantine/commit/756b73b5b504f2d11b5f21cfc661abe7c9373195))
* **Imports:** remplace les fichiers d'exemples CSV par les Excel ([#6323](https://github.com/betagouv/ma-cantine/issues/6323)) ([d418998](https://github.com/betagouv/ma-cantine/commit/d4189986c812a22fd2826bd940ec2c183a4c8cc5))


### Améliorations

* **Achats:** Caractéristiques: améliorer le wording pour 'performance' & 'externalités' ([#6342](https://github.com/betagouv/ma-cantine/issues/6342)) ([7d9b78c](https://github.com/betagouv/ma-cantine/commit/7d9b78c6cdf35d53136248627e588720f9c2accc))
* **Metabase:** Télédéclarations: exporter aussi la version de la TD ([#6317](https://github.com/betagouv/ma-cantine/issues/6317)) ([eb2eab0](https://github.com/betagouv/ma-cantine/commit/eb2eab04b0f5c1f656c01ae9b25fdc7bae4a2395))
* **Metabase:** Télédéclarations: ordonner par teledeclaration_date ([#6315](https://github.com/betagouv/ma-cantine/issues/6315)) ([2b2ed41](https://github.com/betagouv/ma-cantine/commit/2b2ed41d05f549b3ec94f5a42a4082803ce027cd))
* **Metabase:** Télédéclarations: utiliser les city_insee_code, department & region du satellite [1TD1Site] ([#6325](https://github.com/betagouv/ma-cantine/issues/6325)) ([8e76975](https://github.com/betagouv/ma-cantine/commit/8e769756ddffe2cd74f661cf84a0140a785f7018))
* **Metabase:** Télédéclarations: utiliser les sector_list du satellite [1TD1Site] ([#6324](https://github.com/betagouv/ma-cantine/issues/6324)) ([1175eba](https://github.com/betagouv/ma-cantine/commit/1175eba58a9dc7c4f799aadf4f7e329abee6f972))
* **Open Data:** Télédéclaration: avoir une seule colonne id (enlever le doublon teledeclaration_id) ([#6316](https://github.com/betagouv/ma-cantine/issues/6316)) ([49658e6](https://github.com/betagouv/ma-cantine/commit/49658e60dbaeab8f972f6537701f0753fccd42bb))


### Corrections (bugs, typos...)

* **ETL:** Simplifie les exports secteur & catégorie (et répare l'export Metabase) ([#6321](https://github.com/betagouv/ma-cantine/issues/6321)) ([7be0526](https://github.com/betagouv/ma-cantine/commit/7be052601e808df049e9881e0eaa490bb08514f7))


### Technique

* **Cantines:** nouvelle property has_missing_geo_data pour détecter si elle a des champs géo manquants ([#6303](https://github.com/betagouv/ma-cantine/issues/6303)) ([77ead7e](https://github.com/betagouv/ma-cantine/commit/77ead7e9a01a0ab22ed546a9ce4227f215ddd497))
* **Données Géo:** améliorer les mocks pour les tests ([#6304](https://github.com/betagouv/ma-cantine/issues/6304)) ([4616a01](https://github.com/betagouv/ma-cantine/commit/4616a01399642cd3b063f1142b9df55ef532b323))
* **ETL:** Télédéclaration: bouge les views dédié aux exports dans le fichier séparé ([#6314](https://github.com/betagouv/ma-cantine/issues/6314)) ([558fee9](https://github.com/betagouv/ma-cantine/commit/558fee9e47a0151e40ce658c6325e504d18707da))
* **ETL:** Télédéclarations: homogénéiser les tests entre Metabase et Open Data ([#6308](https://github.com/betagouv/ma-cantine/issues/6308)) ([ef99178](https://github.com/betagouv/ma-cantine/commit/ef9917854f05f6e26ca1c32c232ff7e8b0c67e4c))
* **Secteurs:** utils pour mieux jongler avec les verbose_name et les lib ([#6320](https://github.com/betagouv/ma-cantine/issues/6320)) ([c28fec8](https://github.com/betagouv/ma-cantine/commit/c28fec8862d2a2d960cc11d92a40c700a00ae7d8))

## [2026.8.0](https://github.com/betagouv/ma-cantine/compare/v2026.7.0...v2026.8.0) (2026-01-29)


### Nouveautés

* **Bandeau:** Ajoute le bandeau d'alerte pour le rappel des laits infantiles ([#6312](https://github.com/betagouv/ma-cantine/issues/6312)) ([e5748aa](https://github.com/betagouv/ma-cantine/commit/e5748aae3b73524ae94a315bf59278af787716e8))
* **Cantines:** supprime le champ déclaratif "satellite_canteens_count" ([#6299](https://github.com/betagouv/ma-cantine/issues/6299)) ([5b9f026](https://github.com/betagouv/ma-cantine/commit/5b9f026742b02454ab9fe0908b7dc99f07ece721))
* **Imports:** Achats: ajoute une ressource pour retrouver l'ID de sa cantine ([#6300](https://github.com/betagouv/ma-cantine/issues/6300)) ([61707c8](https://github.com/betagouv/ma-cantine/commit/61707c8a9d5f101293b9357c170afe538301f520))
* **Ressources:** ajout du kit du teledeclarant ([#6309](https://github.com/betagouv/ma-cantine/issues/6309)) ([4fa5167](https://github.com/betagouv/ma-cantine/commit/4fa5167c5e5bf05d1dc547fe75c4df88aeedf453))


### Améliorations

* **Metabase:** Cantines: ajouter le champ 'groupe_id' dans les exports ([#6306](https://github.com/betagouv/ma-cantine/issues/6306)) ([fe930bb](https://github.com/betagouv/ma-cantine/commit/fe930bbdf762e0e43142441a065d20dfe642776a))
* **Open Data:** Cantines: lors de l'export, ne plus aller chercher les données géo, on les a déjà en DB ([#6307](https://github.com/betagouv/ma-cantine/issues/6307)) ([6d61ae1](https://github.com/betagouv/ma-cantine/commit/6d61ae1da64db37dd0d18cf8ae645930c95683be))


### Technique

* **ETL:** Cantines: homogénéiser les tests entre Metabase et Open Data ([#6305](https://github.com/betagouv/ma-cantine/issues/6305)) ([8e2b4c5](https://github.com/betagouv/ma-cantine/commit/8e2b4c519837a19f5e9e808e057205e1f2399274))

## [2026.7.0](https://github.com/betagouv/ma-cantine/compare/v2026.6.0...v2026.7.0) (2026-01-28)


### Nouveautés

* **Cantines:** récupérer les données géo en temps réel (au lieu d'attendre 1h puis le lendemain) ([#6266](https://github.com/betagouv/ma-cantine/issues/6266)) ([c36e4e9](https://github.com/betagouv/ma-cantine/commit/c36e4e9e902321eb375b66c621c203a7d14ebb5f))
* **Imports:** Achats: permettre d'importer des achats via le numéro ID de la cantine ([#6293](https://github.com/betagouv/ma-cantine/issues/6293)) ([303de4f](https://github.com/betagouv/ma-cantine/commit/303de4f0d0bb7536478786576aa6ade1df913879))
* **Imports:** améliore la page tampon avant d'ajouter les nouveaux imports via ID ([#6287](https://github.com/betagouv/ma-cantine/issues/6287)) ([b5305ae](https://github.com/betagouv/ma-cantine/commit/b5305ae353ac594551d27db320dd9ef11f7a9ce5))
* **Imports:** Cantines et Bilans: améliorations du message d'erreur pour une en-tête de fichier incorrecte ([#6289](https://github.com/betagouv/ma-cantine/issues/6289)) ([3315f77](https://github.com/betagouv/ma-cantine/commit/3315f7798e090a97fe3dc3fac34acb8f889d771f))
* **Imports:** Cantines: ajoute le colonne "groupe_id" ([#6273](https://github.com/betagouv/ma-cantine/issues/6273)) ([081283f](https://github.com/betagouv/ma-cantine/commit/081283f08dec3bbf5cf076f4addb14b6de548c66))
* **Ressources:** ajout des supports de webinaire sur les cuisines centrales et satellites ([#6302](https://github.com/betagouv/ma-cantine/issues/6302)) ([f6b75bc](https://github.com/betagouv/ma-cantine/commit/f6b75bc089049b81ee8e3adba08fa4035e56d043))


### Améliorations

* **Admin:** Cantines: mettre les champs ville & code postal en lecture-seule (le code INSEE est le pivot) ([#6291](https://github.com/betagouv/ma-cantine/issues/6291)) ([e07b569](https://github.com/betagouv/ma-cantine/commit/e07b569a7e26c0f239e46e7d107768ae638b6ef9))
* **Admin:** Cantines: ré-organiser les champs en groupes (fieldsets) ([#6294](https://github.com/betagouv/ma-cantine/issues/6294)) ([046feb3](https://github.com/betagouv/ma-cantine/commit/046feb3759142c2e0ad0cd589b2512403288b496))
* **Admin:** donner une plus grande largeur aux checkbox ([#6292](https://github.com/betagouv/ma-cantine/issues/6292)) ([6c71d90](https://github.com/betagouv/ma-cantine/commit/6c71d909949ff01d2d408151b345e072a9094da5))


### Corrections (bugs, typos...)

* **Ressources:** mise à jour de la convention de délégation ([#6301](https://github.com/betagouv/ma-cantine/issues/6301)) ([ee1243d](https://github.com/betagouv/ma-cantine/commit/ee1243ddaeb22e0dfa1e3b9ee6d5abce223553dc))


### Technique

* **Cantines:** désactiver le géo bot "temps réel" quand on utilise la factory (tests) ([#6298](https://github.com/betagouv/ma-cantine/issues/6298)) ([2c65cf3](https://github.com/betagouv/ma-cantine/commit/2c65cf364ceec1d5619c271f772d756763432421))
* **Historisations:** ajout de tests pour expliciter le fonctionnement actuel ([#6295](https://github.com/betagouv/ma-cantine/issues/6295)) ([c6371bf](https://github.com/betagouv/ma-cantine/commit/c6371bf355db74ead6522f2d8685a9873284671c))
* **Import:** créer une classe "base" commune qui supprime le code dupliqué ([#6279](https://github.com/betagouv/ma-cantine/issues/6279)) ([5ff87f0](https://github.com/betagouv/ma-cantine/commit/5ff87f0ea3e5d0a990db321d18a5ae7bcabc02e5))
* **Tests:** Cantines: utiliser skip_postgeneration_save pour éviter d'appeler 2x save dans la factory (qui utilise post_generation) ([#6297](https://github.com/betagouv/ma-cantine/issues/6297)) ([a24edb2](https://github.com/betagouv/ma-cantine/commit/a24edb2c5ac21f10ed1a3dc1d79ac4ab40a1098d))

## [2026.6.0](https://github.com/betagouv/ma-cantine/compare/v2026.5.0...v2026.6.0) (2026-01-26)


### Nouveautés

* **Admin:** configurer l'affichage des groupes pour pouvoir sélectionner des utilisateurs ([#6267](https://github.com/betagouv/ma-cantine/issues/6267)) ([18f9e1f](https://github.com/betagouv/ma-cantine/commit/18f9e1f673674d176894816c2637a0456baa5a37))


### Améliorations

* **API Data Gouv:** PATs: utiliser le cache pour appeler l'API qu'1 seule fois par semaine ([#6263](https://github.com/betagouv/ma-cantine/issues/6263)) ([24a65d0](https://github.com/betagouv/ma-cantine/commit/24a65d00881d912f2dc766d433a3a3ed222fe29b))
* **Brevo:** enlever de Django les emails de rappels 'pas de cantines' (les basculer sur Brevo) ([#6283](https://github.com/betagouv/ma-cantine/issues/6283)) ([0305b5b](https://github.com/betagouv/ma-cantine/commit/0305b5b0dcae9cd518abedf66424c311c6f6a311))
* **Open Data:** Cantines: ajouter la colonne groupe_id ([#6285](https://github.com/betagouv/ma-cantine/issues/6285)) ([8f81292](https://github.com/betagouv/ma-cantine/commit/8f81292677cb04d4dbfe3b169a6dd9e3952a4313))


### Technique

* **API Decoupage Administratif:** mieux mocker les appels API dans les tests ([#6284](https://github.com/betagouv/ma-cantine/issues/6284)) ([feb5a49](https://github.com/betagouv/ma-cantine/commit/feb5a49e038bf8b8bfcb519af211bae4010369c7))
* **API Recherche Entreprises:** mieux mocker les appels API dans les tests ([#6286](https://github.com/betagouv/ma-cantine/issues/6286)) ([7943f33](https://github.com/betagouv/ma-cantine/commit/7943f33b7fc0b168c048032502e29b03f686cde3))
* **Tests:** màj des fixtures (et enlever les SectorM2M) ([#6281](https://github.com/betagouv/ma-cantine/issues/6281)) ([9d0f1bf](https://github.com/betagouv/ma-cantine/commit/9d0f1bf6bad085c8a1b52d4c9c6473d0c623c1db))

## [2026.5.0](https://github.com/betagouv/ma-cantine/compare/v2026.4.0...v2026.5.0) (2026-01-23)


### Nouveautés

* **Imports:** Cantines: renommer "siret_livreur_repas" pour "siret_cuisine_centrale" ([#6261](https://github.com/betagouv/ma-cantine/issues/6261)) ([ad7729a](https://github.com/betagouv/ma-cantine/commit/ad7729a3414e820acb38315d76bb1a45d4c8d3ef))


### Améliorations

* **Admin:** cacher les Télédéclarations (ont été remplacés par les Diagnostics) ([#6269](https://github.com/betagouv/ma-cantine/issues/6269)) ([ab7878c](https://github.com/betagouv/ma-cantine/commit/ab7878cbf3ec04a94bec8d7a6c892a1f15f0fb2f))
* **Admin:** Cantines: améliorer l'affichage du filtre par secteurs ([#6268](https://github.com/betagouv/ma-cantine/issues/6268)) ([2f48ea3](https://github.com/betagouv/ma-cantine/commit/2f48ea3c205ff739c7066d2ab26e87bea1ccbc5f))
* **API Découpage Administratif:** utiliser le cache pour appeler l'API qu'1 seule fois par semaine ([#6262](https://github.com/betagouv/ma-cantine/issues/6262)) ([e202bbc](https://github.com/betagouv/ma-cantine/commit/e202bbcc4df6591d31ca9ed236b559821abffd83))
* **Cantines:** connaitre facilement la valeur précédente des champs qui sont modifiés, grâce à django-dirtyfields ([#6260](https://github.com/betagouv/ma-cantine/issues/6260)) ([2d9fa4a](https://github.com/betagouv/ma-cantine/commit/2d9fa4a23615d96730765ae04658a97bf2b75ed7))
* **Cantines:** lorsque le SIRET est modifié, réinitialiser tous les champs géo ([#6259](https://github.com/betagouv/ma-cantine/issues/6259)) ([73f2d35](https://github.com/betagouv/ma-cantine/commit/73f2d35cb12df111e0408afbd8b9195e96114aa5))
* **Ressource:** mise à jour des annexes du protocole de pesées ([#6272](https://github.com/betagouv/ma-cantine/issues/6272)) ([a52b8b3](https://github.com/betagouv/ma-cantine/commit/a52b8b304f87138e97ea0c1de68096735dcdaf83))


### Corrections (bugs, typos...)

* **Gaspillage alimentaire:** corrige le non affichage de l'input ([#6277](https://github.com/betagouv/ma-cantine/issues/6277)) ([5875e88](https://github.com/betagouv/ma-cantine/commit/5875e886b7382a448f3207c83272fbcac16109a3))
* **Groupes:** empêcher toute modification de cantines vers central ou central_serving ([#6265](https://github.com/betagouv/ma-cantine/issues/6265)) ([bb0a97f](https://github.com/betagouv/ma-cantine/commit/bb0a97f1a158831b99630cbdf0400af5a8f7f615))
* **Inscription:** corrige la redirection vers le tableau de bord après la création de compte ([#6276](https://github.com/betagouv/ma-cantine/issues/6276)) ([b60d39d](https://github.com/betagouv/ma-cantine/commit/b60d39d724c1064d9fe8fb87c5473649aa777cca))
* **Télédéclaration:** corrige la vérification des totaux viandes et poissons concaténée ([#6278](https://github.com/betagouv/ma-cantine/issues/6278)) ([dea4853](https://github.com/betagouv/ma-cantine/commit/dea485340a784d21ab1cee2064810cc3ac054606))

## [2026.4.0](https://github.com/betagouv/ma-cantine/compare/v2026.3.0...v2026.4.0) (2026-01-20)


### Nouveautés

* **Groupe:** ajouter le garde-fou au moment de télédéclarer pour un groupe avec des SAT déjà télédéclarés ([#6248](https://github.com/betagouv/ma-cantine/issues/6248)) ([763b0f1](https://github.com/betagouv/ma-cantine/commit/763b0f1d23606a4e1094f97ef400151da15f2e7b))
* **Ressources:** ajout du lien vers l'article "Bien calculer son nombre de couverts" ([#6257](https://github.com/betagouv/ma-cantine/issues/6257)) ([ad1b409](https://github.com/betagouv/ma-cantine/commit/ad1b409d55143878a3760ac8885d89ad468ae057))


### Améliorations

* **Cantines:** Actions: si le groupe a au moins 1 satellite avec des données manquantes, renvoyer FILL_SATELLITE_CANTEEN_DATA ([#6247](https://github.com/betagouv/ma-cantine/issues/6247)) ([1e84d64](https://github.com/betagouv/ma-cantine/commit/1e84d64b83c3a237655c037f93772d9fa31aebe7))


### Corrections (bugs, typos...)

* **Imports:** Cantine admin: corrige le fichier d'exemple ([#6254](https://github.com/betagouv/ma-cantine/issues/6254)) ([2c5dffa](https://github.com/betagouv/ma-cantine/commit/2c5dffa62879f0366858b84344d54098121f1092))
* **Logo:** corrige l'affichage du logo ma-cantine sur les pages mobile de l'ancien frontend ([#6253](https://github.com/betagouv/ma-cantine/issues/6253)) ([0cfcc39](https://github.com/betagouv/ma-cantine/commit/0cfcc3968c33046ed0df734a4ad81726c1db13fd))
* **Page cantine:** supprimer le lien "Contactez-nous" ([#6252](https://github.com/betagouv/ma-cantine/issues/6252)) ([4c8e638](https://github.com/betagouv/ma-cantine/commit/4c8e63801b5154fa6688c71e4fde6e8b920459ac))
* **Télédéclaration:** supprime la vérification inexactes de la sommes de totaux EGalim + France ([#6251](https://github.com/betagouv/ma-cantine/issues/6251)) ([09653ce](https://github.com/betagouv/ma-cantine/commit/09653ce53189ffcccc25e3d124441f861959c9a1))


### Technique

* **Cantines:** améliorations mineures sur la gestion des champs géo ([#6255](https://github.com/betagouv/ma-cantine/issues/6255)) ([e266bca](https://github.com/betagouv/ma-cantine/commit/e266bca9c1cf7441c235fd7b642881442d0f55a1))
* **Cantines:** améliorer les tests sur l'API de modification ([#6258](https://github.com/betagouv/ma-cantine/issues/6258)) ([c86f27a](https://github.com/betagouv/ma-cantine/commit/c86f27ac3dec8f7154152c6c67ece85efc0aa35d))
* **Cantines:** faire le ménage des is_central_cuisine plus utilisés ([#6245](https://github.com/betagouv/ma-cantine/issues/6245)) ([1f09c73](https://github.com/betagouv/ma-cantine/commit/1f09c738cfe46da5d56b69496da516c17722cf3f))
* **Liens documentation:** stocker les urls vers les ressources dans un fichier dédié  ([#6256](https://github.com/betagouv/ma-cantine/issues/6256)) ([0a8594c](https://github.com/betagouv/ma-cantine/commit/0a8594c122628931e6f178c916dbae8f4fd3f2b3))
* **Open Data:** enlever les exports parquet (gérés automatiquement par data.gouv) ([#6243](https://github.com/betagouv/ma-cantine/issues/6243)) ([e97f01a](https://github.com/betagouv/ma-cantine/commit/e97f01a1c4445cf31e8759b7c5fb604f4d328da5))

## [2026.3.0](https://github.com/betagouv/ma-cantine/compare/v2026.2.0...v2026.3.0) (2026-01-19)


### Nouveautés

* **Gérer mes satellites:** afficher la commune et le code postal dans le tableau ([#6236](https://github.com/betagouv/ma-cantine/issues/6236)) ([c646b65](https://github.com/betagouv/ma-cantine/commit/c646b653400f6bf4989f75a2bea3b3d0584ce207))
* **Gérer mes satellites:** ajoute une barre de recherche ([#6239](https://github.com/betagouv/ma-cantine/issues/6239)) ([5004fe2](https://github.com/betagouv/ma-cantine/commit/5004fe278352a52a04e6a3e165571843bb83f444))
* **Gérer mes satellites:** remplace les multiples actions en menu déroulant  ([#6234](https://github.com/betagouv/ma-cantine/issues/6234)) ([a3609e0](https://github.com/betagouv/ma-cantine/commit/a3609e077f178aef36356e3f208165c0dffe5073))
* **Imports:** Achats: améliorations du message d'erreur pour une en-tête de fichier incorrecte ([#6242](https://github.com/betagouv/ma-cantine/issues/6242)) ([74f3fe3](https://github.com/betagouv/ma-cantine/commit/74f3fe30508b6cdd4f33965bc70bda13e9c7a18a))


### Corrections (bugs, typos...)

* **Imports:** diverses corrections ([#6237](https://github.com/betagouv/ma-cantine/issues/6237)) ([226fd6c](https://github.com/betagouv/ma-cantine/commit/226fd6c02663f6d1dba8e6609eab5a876eacbe23))
* **Ressources:** supprime les espaces des noms de fichiers ([#6235](https://github.com/betagouv/ma-cantine/issues/6235)) ([67ef8e1](https://github.com/betagouv/ma-cantine/commit/67ef8e1e7884f5b4f99480fa4d054d2c37557dd1))


### Technique

* **Admin:** Echec d'import: améliorations (rendre l'utilisateur cliquable, afficher le message d'erreur) ([#6223](https://github.com/betagouv/ma-cantine/issues/6223)) ([ee590e7](https://github.com/betagouv/ma-cantine/commit/ee590e76e055e1614489f5c22ae2403062f33643))
* **Admin:** ordonner les config par groupes (list/fields/add) ([#6222](https://github.com/betagouv/ma-cantine/issues/6222)) ([ded4809](https://github.com/betagouv/ma-cantine/commit/ded4809d0367225980c75e0840396ac0ebbfd0b2))
* **Cantines:** API: utiliser un annotate pour is_managed_by_user (liste des satellites, page d'une cantine...) ([#6230](https://github.com/betagouv/ma-cantine/issues/6230)) ([a358990](https://github.com/betagouv/ma-cantine/commit/a35899092baf2312d78cd0108fa0097366b8b2f0))
* **Composants:** renomme des composants pour les organiser dans le dossier ([#6217](https://github.com/betagouv/ma-cantine/issues/6217)) ([85c66c7](https://github.com/betagouv/ma-cantine/commit/85c66c70d070819cc3283537cb4408d892df2eee))
* **Cuisines centrales:** supprime les références à ces anciens type de production dans le code vue3 ([#6241](https://github.com/betagouv/ma-cantine/issues/6241)) ([a1fb8f1](https://github.com/betagouv/ma-cantine/commit/a1fb8f13b502065bfb68fb48b2c30b091a3206d6))
* **Groupe:** créer un composant dédié pour l'affichage du tableau des satellites ([#6232](https://github.com/betagouv/ma-cantine/issues/6232)) ([43b8785](https://github.com/betagouv/ma-cantine/commit/43b87856ccc4ca673581c75816fae1250682614e))
* **Supprimer une cantine:** migration de la page en vue 3 ([#6240](https://github.com/betagouv/ma-cantine/issues/6240)) ([4813f7d](https://github.com/betagouv/ma-cantine/commit/4813f7d6dbb9b82f17088473b61c456c058bf8ff))

## [2026.2.0](https://github.com/betagouv/ma-cantine/compare/v2026.1.0...v2026.2.0) (2026-01-15)


### Nouveautés

* **Ressources:** ajout des supports webinaire 14/01/26 ([#6233](https://github.com/betagouv/ma-cantine/issues/6233)) ([83867db](https://github.com/betagouv/ma-cantine/commit/83867db296c77321b0c7e3be5b7055cf96b0ef2f))


### Améliorations

* **Ressources:** ajout de l'antiseche ([#6221](https://github.com/betagouv/ma-cantine/issues/6221)) ([f9ac776](https://github.com/betagouv/ma-cantine/commit/f9ac77629326428885ef44effe7307d66e1beeb8))


### Corrections (bugs, typos...)

* **Cantines:** Données géographiques: pouvoir enregistrer les modifications même si la cantine a des données manquantes par ailleurs ([#6229](https://github.com/betagouv/ma-cantine/issues/6229)) ([afea7d6](https://github.com/betagouv/ma-cantine/commit/afea7d66b62f521a1779eeb64136b2d6a7a233bb))
* **Graphique synthèse des achats:** corrige la différence entre le pourcentage renvoyé depuis le bilan et celui de la page publique de la cantine ([#6231](https://github.com/betagouv/ma-cantine/issues/6231)) ([7e2729f](https://github.com/betagouv/ma-cantine/commit/7e2729fd71e30cea6334847713880b2127442a7e))

## [2026.1.0](https://github.com/betagouv/ma-cantine/compare/v2026.0.3...v2026.1.0) (2026-01-14)


### Nouveautés

* **Tableau de bord:** cache les restaurants satellites des groupes et ajoute un lien vers la page de gestion ([#6214](https://github.com/betagouv/ma-cantine/issues/6214)) ([3a2fc82](https://github.com/betagouv/ma-cantine/commit/3a2fc8219ac5aa528caad46954de37690a919151))


### Améliorations

* **Gérer mes satellites:** petites améliorations d'interfaces (ordonner par nom, largeur colonnes..) ([#6216](https://github.com/betagouv/ma-cantine/issues/6216)) ([0b333b2](https://github.com/betagouv/ma-cantine/commit/0b333b2d0fd5d61e67d4d56e6d298db6de99c470))
* **Télédéclaration:** ajouter des champs supplémentaires (géo en particulier) dans les snapshots cantines & satellites ([#6202](https://github.com/betagouv/ma-cantine/issues/6202)) ([61a766c](https://github.com/betagouv/ma-cantine/commit/61a766ccff26fecb7849f2d7030c96b922b5680b))


### Corrections (bugs, typos...)

* **Cantine:** corrige le message d'erreur satellite manquant affiché sur des cantines non groupe ([#6215](https://github.com/betagouv/ma-cantine/issues/6215)) ([783e4f6](https://github.com/betagouv/ma-cantine/commit/783e4f6a012a8df36f6da4627d7ce30ff35ef98d))

## [2026.0.3](https://github.com/betagouv/ma-cantine/compare/v2026.0.2...v2026.0.3) (2026-01-13)


### Améliorations

* **Admin:** Cantines: accélérer la page 'détail d'une cantine' ([#6212](https://github.com/betagouv/ma-cantine/issues/6212)) ([22fe5f9](https://github.com/betagouv/ma-cantine/commit/22fe5f989f1e18821ebb6de00277081a8b2c73f5))
* **Admin:** Cantines: accélérer la page 'liste des cantines' ([#6211](https://github.com/betagouv/ma-cantine/issues/6211)) ([066396d](https://github.com/betagouv/ma-cantine/commit/066396dc4f8065b05a1903e91cccb2a58dbd01dc))
* **Cantines:** API: permettre de supprimer une cantine qui aurait des données manquantes ([#6198](https://github.com/betagouv/ma-cantine/issues/6198)) ([89447d8](https://github.com/betagouv/ma-cantine/commit/89447d83fdb31c7b6ff5a8e9686507a43b1e4e76))
* **Groupe:** utiliser le message d'erreur du serveur pour l'ajout ou le retrait d'un SAT avec un bilan télédéclaré ([#6210](https://github.com/betagouv/ma-cantine/issues/6210)) ([1ca1525](https://github.com/betagouv/ma-cantine/commit/1ca152515daefb9f1bfd08555a6c707a06ae395e))

## [2026.0.2](https://github.com/betagouv/ma-cantine/compare/v2026.0.1...v2026.0.2) (2026-01-13)


### Améliorations

* **Open Data:** Télédéclaration: améliorer la gestion des secteurs ([#6209](https://github.com/betagouv/ma-cantine/issues/6209)) ([41becd5](https://github.com/betagouv/ma-cantine/commit/41becd5e65bcc977f7cc2a206e184ad424cbd121))


### Corrections (bugs, typos...)

* **Groupe:** corrige l'affichage du bloc 'Restaurants Satellites non renseigné' ([#6207](https://github.com/betagouv/ma-cantine/issues/6207)) ([b7e1b91](https://github.com/betagouv/ma-cantine/commit/b7e1b91ef9ac1c45d6fc5f66f60709dfe2795a2f))
* **Télédéclaration:** corrige les vérifications sur les totaux des familles de la version simplifiée ([#6205](https://github.com/betagouv/ma-cantine/issues/6205)) ([92e1750](https://github.com/betagouv/ma-cantine/commit/92e175050a7b407302af4c379e20c88d3abec212))
* **Télédéclaration:** remplir le teledeclaration_id avec celle du bilan ([#6200](https://github.com/betagouv/ma-cantine/issues/6200)) ([c2938ac](https://github.com/betagouv/ma-cantine/commit/c2938ac1537ec23a431af71eae1f453462c8d596))


### Technique

* **API:** nouvelle organisation pour la gestion des erreurs renvoyées par l'API  ([#6199](https://github.com/betagouv/ma-cantine/issues/6199)) ([fa225af](https://github.com/betagouv/ma-cantine/commit/fa225af7837d1db7fda891fb4793e9f0565f9b87))
* **Diagnostics:** Tests: bouger les tests lié à la télédéclaration dans un fichier dédié ([#6203](https://github.com/betagouv/ma-cantine/issues/6203)) ([dd79f63](https://github.com/betagouv/ma-cantine/commit/dd79f632fb65d92d065b6ffab58f7dc6f411a7bd))
* **Open Data:** Cantines: retirer toute mention à sector_m2m (ancienne relation) ([#6204](https://github.com/betagouv/ma-cantine/issues/6204)) ([e26dd01](https://github.com/betagouv/ma-cantine/commit/e26dd0151b6fe39ba939d5db756283650a41aaa0))

## [2026.0.1](https://github.com/betagouv/ma-cantine/compare/v2026.0.0...v2026.0.1) (2026-01-12)


### Améliorations

* **TD:** Cantines: remplir le champ declaration_donnees_2025 toutes les nuits (pour Open Data & Metabase) ([#6163](https://github.com/betagouv/ma-cantine/issues/6163)) ([685d4af](https://github.com/betagouv/ma-cantine/commit/685d4af4039b6990ab7d5aa923328c95dcb5d8d5))


### Corrections (bugs, typos...)

* **Utilisateurs:** Brevo: nouveau champ pour indiquer si l'utilisateur a été supprimé de Brevo (et éviter les erreurs de synchro) ([#6177](https://github.com/betagouv/ma-cantine/issues/6177)) ([0861201](https://github.com/betagouv/ma-cantine/commit/08612014f40b68e05fba3ab3a737c5a3196414ac))

## [2026.0.0](https://github.com/betagouv/ma-cantine/compare/v2025.50.0...v2026.0.0) (2026-01-12)


### Nouveautés

* **Groupe:** afficher le badge "à compléter" pour les satellites peut importe le type de déclaration du groupe ([#6187](https://github.com/betagouv/ma-cantine/issues/6187)) ([fd61c4c](https://github.com/betagouv/ma-cantine/commit/fd61c4c590de8a435a53231481483016814a6d71))


### Améliorations

* **Metabase:** exporter les TD avec le même nom de table (désactiver le versionnage) ([#6195](https://github.com/betagouv/ma-cantine/issues/6195)) ([f1d5d03](https://github.com/betagouv/ma-cantine/commit/f1d5d037d0e2f79aad353d6d622945dd17e8f515))
* **Metabase:** exporter les TD toutes les 6h ([#6194](https://github.com/betagouv/ma-cantine/issues/6194)) ([bcc1839](https://github.com/betagouv/ma-cantine/commit/bcc18396135d14c13c8b8f7ec68432405dfb9fb1))
* **Metabase:** Groupes: ajuster les exports TD ([#6193](https://github.com/betagouv/ma-cantine/issues/6193)) ([438e056](https://github.com/betagouv/ma-cantine/commit/438e056367aa85615949b6e2c44bfd15dafe6498))


### Technique

* **Cantines:** renommer le flag run_validations en skip_validations ([#6191](https://github.com/betagouv/ma-cantine/issues/6191)) ([b6f0024](https://github.com/betagouv/ma-cantine/commit/b6f00244f41c737be23e1d70000d62e7ff974c8d))
* **Cantines:** stocker le champ is_filled + le mettre à jour à chaque save ([#6190](https://github.com/betagouv/ma-cantine/issues/6190)) ([79db688](https://github.com/betagouv/ma-cantine/commit/79db68812f20be19b488c651a2b006c6c7745da7))
* **Cantines:** utiliser save(skip_validations=True) au lieu de .filter().update() ([#6192](https://github.com/betagouv/ma-cantine/issues/6192)) ([450b973](https://github.com/betagouv/ma-cantine/commit/450b97336288b9e5e808c36238e794775b5b1fa7))
* **Groupes:** désactiver le test sur la migration maintenant qu'elle est derrière nous ([#6196](https://github.com/betagouv/ma-cantine/issues/6196)) ([5084396](https://github.com/betagouv/ma-cantine/commit/5084396713936da13ce5da2ec15db4003f6b6148))
* release 2026.0.0 ([bb3e085](https://github.com/betagouv/ma-cantine/commit/bb3e08564cdb5e59645216f496d3ba90bbc77c48))

## [2025.50.0](https://github.com/betagouv/ma-cantine/compare/v2025.49.0...v2025.50.0) (2026-01-11)


### Nouveautés

* **Cantine:** afficher l'id de l'établissement dans la page "Gérer mon établissement" ([#6135](https://github.com/betagouv/ma-cantine/issues/6135)) ([09aee98](https://github.com/betagouv/ma-cantine/commit/09aee981628ef0d99d85a9daec1813f2472ee743))
* **Cantines:** nouveau champ 'groupe' pour lier les cantines entre elles ([#6133](https://github.com/betagouv/ma-cantine/issues/6133)) ([fc297a8](https://github.com/betagouv/ma-cantine/commit/fc297a84ea92b6f09d998380fb08941c18777e1c))
* **Cantines:** nouveau type de production 'groupe' ([#6125](https://github.com/betagouv/ma-cantine/issues/6125)) ([994dcd7](https://github.com/betagouv/ma-cantine/commit/994dcd718e8f74a2b72854985bdbe67aef32da92))
* **Cantine:** supprime central et central serving du formulaire d'ajout et de modification de cantine ([#6147](https://github.com/betagouv/ma-cantine/issues/6147)) ([040756b](https://github.com/betagouv/ma-cantine/commit/040756b832a2ec7de3035b0a185a75b6784e5e7c))
* **Gérer mes satellites:** petites corrections sur la page et affichage du badge des satellites ([#6146](https://github.com/betagouv/ma-cantine/issues/6146)) ([cac25fd](https://github.com/betagouv/ma-cantine/commit/cac25fda25782b4a1ff24deeca7756b87ec0afad))
* **Groupe:** affiche la page de création de groupe ([#6144](https://github.com/betagouv/ma-cantine/issues/6144)) ([731c030](https://github.com/betagouv/ma-cantine/commit/731c030242d46cbd416b2edaf9b5c6a7140d378f))
* **Groupe:** affiche le nombre de satellites liés depuis le tableau de bord ([#6145](https://github.com/betagouv/ma-cantine/issues/6145)) ([7553ab0](https://github.com/betagouv/ma-cantine/commit/7553ab0fb3d90b93349ea9fe03c9b614d6e88945))
* **Groupe:** affiche les informations du nouveau type dans la page "Tableau de bord" ([#6132](https://github.com/betagouv/ma-cantine/issues/6132)) ([e426c4d](https://github.com/betagouv/ma-cantine/commit/e426c4ddc0cf98a2d3821e2c2a56221668eb5d67))
* **Groupe:** afficher le badge "A compléter" si un SAT du groupe a des données incomplètes ([#6185](https://github.com/betagouv/ma-cantine/issues/6185)) ([40689b8](https://github.com/betagouv/ma-cantine/commit/40689b8a3e5523d46bf8ebbebf03a04d533e7058))
* **Groupe:** afficher les informations du groupe pour un restaurant satellite ([#6143](https://github.com/betagouv/ma-cantine/issues/6143)) ([eb32b8b](https://github.com/betagouv/ma-cantine/commit/eb32b8befffc7eec8a9ad977208a5432e6292a9c))
* **Groupe:** afficher les ressources Crisp ([#6157](https://github.com/betagouv/ma-cantine/issues/6157)) ([3d0c62d](https://github.com/betagouv/ma-cantine/commit/3d0c62d21ace471625218d139f6e8a380f66011d))
* **Groupe:** ajout de la page de création avec les informations en statique ([#6126](https://github.com/betagouv/ma-cantine/issues/6126)) ([f011129](https://github.com/betagouv/ma-cantine/commit/f011129a4896145b4210b45e18ad4872f7373a8b))
* **Groupe:** ajouter un satellite à son groupe depuis la page "Gérer mes satellites" ([#6149](https://github.com/betagouv/ma-cantine/issues/6149)) ([cb25bb4](https://github.com/betagouv/ma-cantine/commit/cb25bb476a65a1fb7e97568848c1af4a6a9d02e6))
* **Groupe:** connecte les pages de création et modification de groupe à l'api ([#6130](https://github.com/betagouv/ma-cantine/issues/6130)) ([9fb6157](https://github.com/betagouv/ma-cantine/commit/9fb6157ec7e886e3b2d8c369961cbf4c5909adf4))
* **Groupe:** migrer les 'central' & 'central_serving' en 'groupe' ([#6152](https://github.com/betagouv/ma-cantine/issues/6152)) ([287f18f](https://github.com/betagouv/ma-cantine/commit/287f18ffda2bf5c8a06876b75df0cc5c42939750))
* **Groupe:** mise à jour de la page "Gérer mon établissement" ([#6134](https://github.com/betagouv/ma-cantine/issues/6134)) ([8d02074](https://github.com/betagouv/ma-cantine/commit/8d02074a5dccea398a42cafa3e7d025b5be9b191))
* **Groupe:** mise à jour du parcours de création de bilan et télédéclaration ([#6164](https://github.com/betagouv/ma-cantine/issues/6164)) ([7cdaefa](https://github.com/betagouv/ma-cantine/commit/7cdaefa4354c3b8cca5e7fa2a1719de74b04c688))
* **Groupe:** Refonte des checks "données manquantes" ([#6155](https://github.com/betagouv/ma-cantine/issues/6155)) ([daa3ec2](https://github.com/betagouv/ma-cantine/commit/daa3ec27d1725b1a872a242b4e93a3a0cd02820e))
* **Groupe:** remplace "SIREN de l'unité légale" par "SIREN" ([#6131](https://github.com/betagouv/ma-cantine/issues/6131)) ([6818a02](https://github.com/betagouv/ma-cantine/commit/6818a02017df7c88f0573902e7e2710ed66781f3))
* **Groupe:** supprime l'ancienne page de création des cantines satellites reliées à une cuisine centrale ([#6128](https://github.com/betagouv/ma-cantine/issues/6128)) ([3c9a7a9](https://github.com/betagouv/ma-cantine/commit/3c9a7a94cb7115cde65195b599409bdf01c22a98))
* **Groupe:** Télédéclaration: bloquer si les données de la cantine ne sont pas complètes ([#6165](https://github.com/betagouv/ma-cantine/issues/6165)) ([34b8b0a](https://github.com/betagouv/ma-cantine/commit/34b8b0a0de20689163ccc1f02da3728a09ab4e7b))
* **Import:** Cantines: supprime le type de production "central" et met à jour les champs liés ([#6172](https://github.com/betagouv/ma-cantine/issues/6172)) ([3577dba](https://github.com/betagouv/ma-cantine/commit/3577dba87889823fb41b0d93f1ad17585b55b890))
* **Restaurants Satellites:** parcours lors qu'un SAT est rattaché à un groupe ([#6180](https://github.com/betagouv/ma-cantine/issues/6180)) ([1442edc](https://github.com/betagouv/ma-cantine/commit/1442edc9e1f830804ba5e37f2a2a428813741634))


### Améliorations

* **Cantine:** renomme les fichiers pour distinguer les groupes des autres établissements ([#6127](https://github.com/betagouv/ma-cantine/issues/6127)) ([0b5d278](https://github.com/betagouv/ma-cantine/commit/0b5d27870f875c3aeef5090c650da5ecb88c48af))
* **Cantines:** API: ne plus autoriser la création de cantines central & central_serving ([#6188](https://github.com/betagouv/ma-cantine/issues/6188)) ([7d72910](https://github.com/betagouv/ma-cantine/commit/7d729105904e8fe714bff85f2c05afb9a4954f8c))
* **Cantines:** cacher les groupes de 'Trouver une cantine' & de l'Open Data ([#6129](https://github.com/betagouv/ma-cantine/issues/6129)) ([94faf9d](https://github.com/betagouv/ma-cantine/commit/94faf9d09a45476b2082305d588f2c212031d49a))
* **Gérer mes satellites:** petits correctifs et améliorations de la page ([#6138](https://github.com/betagouv/ma-cantine/issues/6138)) ([a324ecd](https://github.com/betagouv/ma-cantine/commit/a324ecd9469887d71db683ad582713eba3b336da))
* **Groupe:** affiche le badge "À compléter" si un groupe a des satellites incomplets ([#6184](https://github.com/betagouv/ma-cantine/issues/6184)) ([ba9dae8](https://github.com/betagouv/ma-cantine/commit/ba9dae8c038665d757b4e14684209aaf2e1e60f0))
* **Groupe:** empecher de rattacher (ou enlever) un satellite si le groupe a une TD ([#6186](https://github.com/betagouv/ma-cantine/issues/6186)) ([1966568](https://github.com/betagouv/ma-cantine/commit/1966568896e2c456a7528f41c24ec6e0f86a16a3))
* **Groupes:** API: endpoint pour ajouter (et enlever) des satellites ([#6137](https://github.com/betagouv/ma-cantine/issues/6137)) ([1bd47ad](https://github.com/betagouv/ma-cantine/commit/1bd47ad82b4054ee0a1788f34c6aee28bd8e88d5))
* **Groupes:** API: endpoint pour récupérer la liste des cantines rattachées ([#6136](https://github.com/betagouv/ma-cantine/issues/6136)) ([d7f7eca](https://github.com/betagouv/ma-cantine/commit/d7f7eca78be059c85a7f3008cda0fd8219026f47))
* **Groupes:** API: renvoyer l'action à effectuer pour chacun des satellites ([#6141](https://github.com/betagouv/ma-cantine/issues/6141)) ([a0f6f5f](https://github.com/betagouv/ma-cantine/commit/a0f6f5f5009a78ace126d24a0f5265f0cb74d898))
* **Groupes:** API: renvoyer les infos du groupe dans l'endpoint 'single_canteen' ([#6139](https://github.com/betagouv/ma-cantine/issues/6139)) ([5af4add](https://github.com/betagouv/ma-cantine/commit/5af4add2a286dc27c539af0f2b408b189d184429))
* **Groupes:** API: renvoyer les infos du nombre de satellites dans l'endpoint 'single_canteen' ([#6140](https://github.com/betagouv/ma-cantine/issues/6140)) ([0bd9f35](https://github.com/betagouv/ma-cantine/commit/0bd9f35a7406bd9e7b32e92c68c237baabd94725))
* **Groupes:** Bilans: renvoyer les bilans du groupe si satellite ([#6175](https://github.com/betagouv/ma-cantine/issues/6175)) ([ea09242](https://github.com/betagouv/ma-cantine/commit/ea092429065a1ca3bd65bf52d6c3834c2acc1c40))
* **Groupes:** permettre leur suppression seulement si aucun satellite rattaché ([#6162](https://github.com/betagouv/ma-cantine/issues/6162)) ([37afd53](https://github.com/betagouv/ma-cantine/commit/37afd53c9daaa5f44fd0911ea49f58692d5b399f))
* **Groupes:** Télédéclaration: faire aussi un snapshot de leur satellites + remplir correctement teledeclaration_mode ([#6158](https://github.com/betagouv/ma-cantine/issues/6158)) ([5d49ceb](https://github.com/betagouv/ma-cantine/commit/5d49ceba578214ff0b7136136e8e0ef4fa669492))
* **Groupe:** Télédéclaration: empêcher la TD si un des satellites a des données manquantes ([#6182](https://github.com/betagouv/ma-cantine/issues/6182)) ([c7f1e86](https://github.com/betagouv/ma-cantine/commit/c7f1e868860343dd4759c979edfafff82ce7624a))


### Corrections (bugs, typos...)

* **Cantines:** Règles métiers: les ministères de tutelle sont uniquement obligatoires pour les établissements public ([#6179](https://github.com/betagouv/ma-cantine/issues/6179)) ([c226bf6](https://github.com/betagouv/ma-cantine/commit/c226bf657e08e8b67182c76e6b012eee563c249b))
* **Groupe:** API: pouvoir ajouter (et enlever) des satellites qui ont des infos manquantes ([#6167](https://github.com/betagouv/ma-cantine/issues/6167)) ([d04f547](https://github.com/betagouv/ma-cantine/commit/d04f547d77f8e7272c8c5cde0fa9127ab2d23335))
* **Groupe:** corrections suite au recettage ([#6166](https://github.com/betagouv/ma-cantine/issues/6166)) ([a57bb1c](https://github.com/betagouv/ma-cantine/commit/a57bb1cb29c10f5a92c5dd7fdd37af8b6a5b7c23))
* **Groupe:** diverses améliorations pour la page "Gérer mes satellites" ([#6170](https://github.com/betagouv/ma-cantine/issues/6170)) ([5850e91](https://github.com/betagouv/ma-cantine/commit/5850e91f6a40874f8ce45a7a9170a537ccf3bcc0))
* **Groupe:** diverses corrections frontend ([#6148](https://github.com/betagouv/ma-cantine/issues/6148)) ([1db838e](https://github.com/betagouv/ma-cantine/commit/1db838e1231014242146f5c041de090cbbfa825f))
* **Groupe:** diverses corrections frontend ([#6159](https://github.com/betagouv/ma-cantine/issues/6159)) ([7a67566](https://github.com/betagouv/ma-cantine/commit/7a675664ab21614710e4b6cf47758fbbea57da73))
* **Groupe:** le champ central_producer_siret d'un satellite n'est plus obligatoire ([#6178](https://github.com/betagouv/ma-cantine/issues/6178)) ([c7a271e](https://github.com/betagouv/ma-cantine/commit/c7a271ea1275fdc1a3688978f00f828eb4768bbc))
* **Groupe:** permettre aux satellites avec des groupes en "APPRO" de télédéclarer les autres volets ([#6183](https://github.com/betagouv/ma-cantine/issues/6183)) ([2a29655](https://github.com/betagouv/ma-cantine/commit/2a296551705509333c995dec6cc68219553d4690))
* **Télédéclaration détaillée:** corrige le message d'erreur des totaux suite à un problème d'arrondis ([#6173](https://github.com/betagouv/ma-cantine/issues/6173)) ([951fad9](https://github.com/betagouv/ma-cantine/commit/951fad9d6a6a5c2979d6637f64afebb0f42cdcc0))


### Technique

* **Cantines:** ajoute une property is_deleted pour les cantines soft-deleted ([#6161](https://github.com/betagouv/ma-cantine/issues/6161)) ([da5bcfe](https://github.com/betagouv/ma-cantine/commit/da5bcfe619d26f802d162aa247687b6a827f32b0))
* **Cantines:** API: enlever les anciens endpoints CC-CSAT ([#6153](https://github.com/betagouv/ma-cantine/issues/6153)) ([526899f](https://github.com/betagouv/ma-cantine/commit/526899fc00e4b68c593d57886f2b087666e8e160))
* **Cantines:** enlève le signal post-modification de central (plus besoin) ([#6160](https://github.com/betagouv/ma-cantine/issues/6160)) ([6190e44](https://github.com/betagouv/ma-cantine/commit/6190e44e35cacbfe53b17c39871b640076a41a6c))
* **Cantines:** permettre d'ignorer les règles métiers grâce à run_validations=False ([#6156](https://github.com/betagouv/ma-cantine/issues/6156)) ([cd7edf7](https://github.com/betagouv/ma-cantine/commit/cd7edf7bbe1e09a39167385e28fab2178ce1ee35))
* **Groupe:** API: ajout de tests supplémentaires sur les nouveaux endpoints ([#6142](https://github.com/betagouv/ma-cantine/issues/6142)) ([4579dcd](https://github.com/betagouv/ma-cantine/commit/4579dcdba1b9004e6ec5ea7ff2364c8f1c8f805f))
* **Groupe:** nouvelle property satellites_missing_data_count pour connaitre le nombre de satellites avec des données manquantes ([#6181](https://github.com/betagouv/ma-cantine/issues/6181)) ([cf11577](https://github.com/betagouv/ma-cantine/commit/cf115776b1b79640b85d845ea2014cac4b5f4048))
* **Groupes:** Brevo: corrige le nb_cantines_groupe ([#6176](https://github.com/betagouv/ma-cantine/issues/6176)) ([be900f8](https://github.com/betagouv/ma-cantine/commit/be900f81fcbf77eb5520246527efcfa69f57ee8a))

## [2025.49.0](https://github.com/betagouv/ma-cantine/compare/v2025.48.0...v2025.49.0) (2026-01-06)


### Nouveautés

* **Imports:** Bilans simples: rend la nouvelle page visible à nos utilisateurs ([#6082](https://github.com/betagouv/ma-cantine/issues/6082)) ([5a574bf](https://github.com/betagouv/ma-cantine/commit/5a574bf9155deca79a49caad3c55775ab63d73f2))


### Améliorations

* **Bilans:** ajouter de nouvelles règles métiers au niveau du modèle (valeur totale) (2/2) ([#6120](https://github.com/betagouv/ma-cantine/issues/6120)) ([cfc87f7](https://github.com/betagouv/ma-cantine/commit/cfc87f753e720570a85465607eb0910ba8f4138a))
* **Bilans:** ajouter de nouvelles règles métiers au niveau du modèle (valeur totale) (bilans simples) ([#6119](https://github.com/betagouv/ma-cantine/issues/6119)) ([c531d40](https://github.com/betagouv/ma-cantine/commit/c531d404139b1227731a699c2a91836c86a19333))


### Corrections (bugs, typos...)

* **Cantines:** API: répare l'endpoint recherche par siren ([#6123](https://github.com/betagouv/ma-cantine/issues/6123)) ([8876a65](https://github.com/betagouv/ma-cantine/commit/8876a65403ef141ca3623dfed803c7960ce712c1))
* **Cantines:** API: répare l'endpoint recherche par siren (ajout de tests) ([#6124](https://github.com/betagouv/ma-cantine/issues/6124)) ([aa4c44f](https://github.com/betagouv/ma-cantine/commit/aa4c44fb3e2021f656f01e5d133119f2a06e915f))


### Technique

* **Achats:** éviter une requête N+1 sur l'endpoint /api/v1/purchases ([#6122](https://github.com/betagouv/ma-cantine/issues/6122)) ([d7ed2e8](https://github.com/betagouv/ma-cantine/commit/d7ed2e8458fe47d28ef97262947f0a0e69618563))

## [2025.48.0](https://github.com/betagouv/ma-cantine/compare/v2025.47.0...v2025.48.0) (2026-01-05)


### Nouveautés

* **Bilans:** autoriser la création de bilans uniquement pour l'année précédente et l'année suivante ([#6116](https://github.com/betagouv/ma-cantine/issues/6116)) ([927cb2f](https://github.com/betagouv/ma-cantine/commit/927cb2f6083985efa13bf0c87002201668274523))
* **Bilans:** Imports: création de la page avec les données statiques (bilans simples) ([#6075](https://github.com/betagouv/ma-cantine/issues/6075)) ([2b01d1a](https://github.com/betagouv/ma-cantine/commit/2b01d1aaec390cca6bec2ef5acd3fce5a27d4456))
* **Bilans:** Imports: mise en place de l'import avec Validata et le nouveau schéma (bilans simples) ([#6078](https://github.com/betagouv/ma-cantine/issues/6078)) ([2c1eb45](https://github.com/betagouv/ma-cantine/commit/2c1eb450a8b499f4af39d9f53ebdff71b2e22856))
* **Bilans:** Imports: v1 du schéma pour le bilan simplifié (compatible Validata) ([#6053](https://github.com/betagouv/ma-cantine/issues/6053)) ([c752172](https://github.com/betagouv/ma-cantine/commit/c7521729c3c5c254e4e85fa922b61c23d7dddd5b))
* **Ressources:** ajout du guide pratique "plus de bio" ([#6107](https://github.com/betagouv/ma-cantine/issues/6107)) ([3b6fe23](https://github.com/betagouv/ma-cantine/commit/3b6fe23edf1efda55b39b42724fcb83ff74eacf7))
* **Télédéclaration:** nouvelle campagne pour l'année 2025 ([#6103](https://github.com/betagouv/ma-cantine/issues/6103)) ([19a050f](https://github.com/betagouv/ma-cantine/commit/19a050f0f4e032972c0165448ba53fff98bcbaf5))


### Améliorations

* **Bilans:** Admin: lancer les validation à la création & modification ([#6117](https://github.com/betagouv/ma-cantine/issues/6117)) ([13c6cee](https://github.com/betagouv/ma-cantine/commit/13c6cee44629b6ef74e427e902accf58f9c4b6b7))
* **Bilans:** ajouter de nouvelles règles métiers au niveau du modèle (bilans simples) ([#6086](https://github.com/betagouv/ma-cantine/issues/6086)) ([6280698](https://github.com/betagouv/ma-cantine/commit/62806981b64d719848838ce65a754d250686d630))
* **Imports:** améliore le message d'erreur pour les lignes vides ([#6104](https://github.com/betagouv/ma-cantine/issues/6104)) ([f21a36a](https://github.com/betagouv/ma-cantine/commit/f21a36a7327649188b9eb6f86bdb61b7f9aaee91))


### Corrections (bugs, typos...)

* **Badges:** le badge télédéclaré est prioritaire par rapport aux informations manquantes ([#6118](https://github.com/betagouv/ma-cantine/issues/6118)) ([e75fe74](https://github.com/betagouv/ma-cantine/commit/e75fe740540ac50a3e2d60f21ef2c762da0c7b1f))
* **Brevo:** ne pas tenter de synchroniser le champ email vu qu'il est déjà connu par Brevo ([#6085](https://github.com/betagouv/ma-cantine/issues/6085)) ([3f0c8db](https://github.com/betagouv/ma-cantine/commit/3f0c8db12ddf75f51483fc7f84ce1ddf44ac7d55))
* **Imports:** Bilans: autorise les formats texte et nombre pour le champ "année_bilan" ([#6115](https://github.com/betagouv/ma-cantine/issues/6115)) ([1d709cd](https://github.com/betagouv/ma-cantine/commit/1d709cdb874b5224b946f7e4b3bfa02b20eeca72))
* **Imports:** Bilans: remplace provenance France par origine France ([#6106](https://github.com/betagouv/ma-cantine/issues/6106)) ([1cc73f8](https://github.com/betagouv/ma-cantine/commit/1cc73f8aba0cd06d9a61c94161f1f7c2ffc7e711))
* **Télédéclaration:** justificatif de la télédéclaration détaillée n'affiche pas tous les champs ([#6105](https://github.com/betagouv/ma-cantine/issues/6105)) ([d0bba30](https://github.com/betagouv/ma-cantine/commit/d0bba303dad7cb276544bff13cb89b4ff448a8d6))
* **Télédéclaration:** le sous-badge "à compléter" s'affichait pour une cuisine centrale sans secteurs ([#6108](https://github.com/betagouv/ma-cantine/issues/6108)) ([daeb7dc](https://github.com/betagouv/ma-cantine/commit/daeb7dc83442579cc5c178d0945e069a33bdbda3))
* **Trouver une cantine:** corrige l'affichage répétitif des villes ([#6109](https://github.com/betagouv/ma-cantine/issues/6109)) ([f82707e](https://github.com/betagouv/ma-cantine/commit/f82707e3cee405d2a58fe0da9ac427ba87abff6e))


### Technique

* **Bilans:** Imports: commente l'ancien code en attendant de finir l'intégration des nouveaux imports bilans ([#6080](https://github.com/betagouv/ma-cantine/issues/6080)) ([264d06f](https://github.com/betagouv/ma-cantine/commit/264d06ff5f0b7da118279e94ebba96630ba0726f))
* **Brevo:** fait le ménage dans la logique pour filtrer les utilisateurs ([#6084](https://github.com/betagouv/ma-cantine/issues/6084)) ([fc26cb5](https://github.com/betagouv/ma-cantine/commit/fc26cb50130c5bda251c501f2ed62b6c87328291))
* **Brevo:** rajoute un champ avec le nombre de groupe (CC) ([#6111](https://github.com/betagouv/ma-cantine/issues/6111)) ([c24c59a](https://github.com/betagouv/ma-cantine/commit/c24c59aae607a3baf1615027ed93389c2d14981c))
* **Brevo:** renomme 1 champ. supprime un autre non utilisé ([#6110](https://github.com/betagouv/ma-cantine/issues/6110)) ([d1ad10c](https://github.com/betagouv/ma-cantine/commit/d1ad10c9f7d6f4d8f088a56fe8caa9cb0f2826d0))
* **Diagnostics:** ajouter un related_name sur la FK canteen ([#6113](https://github.com/betagouv/ma-cantine/issues/6113)) ([b5eacdf](https://github.com/betagouv/ma-cantine/commit/b5eacdfc9d209a58be187c11aa13b53096e4ae62))
* **Imports:** ménage pour homogénéiser entre cantines, achats & bilans ([#6083](https://github.com/betagouv/ma-cantine/issues/6083)) ([8999ec6](https://github.com/betagouv/ma-cantine/commit/8999ec6bba23597b861a3ba9fb7e3f845c483b54))


### Documentation

* **Open Data:** mettre les constants dans datagouv.py & documenter l'ajout de nouveaux fichiers ([#6079](https://github.com/betagouv/ma-cantine/issues/6079)) ([9f10193](https://github.com/betagouv/ma-cantine/commit/9f101932481bba713d3397bc799f0f2991b9f157))

## [2025.47.0](https://github.com/betagouv/ma-cantine/compare/v2025.46.0...v2025.47.0) (2025-12-23)


### Nouveautés

* **Observatoire:** rend les statistiques de la campagne de télédéclaration 2025 publiques ([#6068](https://github.com/betagouv/ma-cantine/issues/6068)) ([2e79822](https://github.com/betagouv/ma-cantine/commit/2e798229945eca17e417b888bd169ee31e8f7e75))
* **Open Data:** exporte les données de la campagne de télédéclaration 2025 ([#6073](https://github.com/betagouv/ma-cantine/issues/6073)) ([51ed5cf](https://github.com/betagouv/ma-cantine/commit/51ed5cf1f907d9562550148de9cfa230a20f18e5))
* **Utilisateurs:** Brevo: utiliser les données stockées dans le nouveau champ 'data' ([#6072](https://github.com/betagouv/ma-cantine/issues/6072)) ([c1aea24](https://github.com/betagouv/ma-cantine/commit/c1aea246b281455e40d299e29d6de559547220a5))
* **Utilisateurs:** stocker toutes les nuits des données en lien avec les cantines gérées ([#6069](https://github.com/betagouv/ma-cantine/issues/6069)) ([48775c5](https://github.com/betagouv/ma-cantine/commit/48775c5af4e32e226ac60f64192de7c89e5ac7ae))


### Améliorations

* **Open Data:** mieux exporter les secteurs des cantines ([#6076](https://github.com/betagouv/ma-cantine/issues/6076)) ([54d75c1](https://github.com/betagouv/ma-cantine/commit/54d75c15a56f08fe8acda919fd59686201160623))


### Corrections (bugs, typos...)

* **Observatoire:** cache temporairement le graphique "Viandes origine France" ([#6077](https://github.com/betagouv/ma-cantine/issues/6077)) ([b5a02db](https://github.com/betagouv/ma-cantine/commit/b5a02db2972ddbe61c2a3e4797fa5abdb5bb7af5))


### Technique

* **Cantines:** évite d'avoir à dupliquer les QuerySet dans Manager ([#6071](https://github.com/betagouv/ma-cantine/issues/6071)) ([4e3fe60](https://github.com/betagouv/ma-cantine/commit/4e3fe60338b5ee0f80946aba89c626ad969c39cc))

## [2025.46.0](https://github.com/betagouv/ma-cantine/compare/v2025.45.1...v2025.46.0) (2025-12-22)


### Nouveautés

* **Badge:** valide le badge végétarien pour les cantines d'au minimum 200 couverts journaliers et un plan de diversification alimentaire ([#6051](https://github.com/betagouv/ma-cantine/issues/6051)) ([268b9aa](https://github.com/betagouv/ma-cantine/commit/268b9aa88d918f9331b6662ec8fdcef41cf75d0b))
* **Cantines:** affiche le numéro ID de la cantine ([#6066](https://github.com/betagouv/ma-cantine/issues/6066)) ([21c0b38](https://github.com/betagouv/ma-cantine/commit/21c0b38bb159cf57a0947e2b784fc0fe826118ec))
* **Imports:** Achats: utilise Validata pour vérifier le fichier importé et autorise Excel ([#6057](https://github.com/betagouv/ma-cantine/issues/6057)) ([e4d99ec](https://github.com/betagouv/ma-cantine/commit/e4d99ecd867409e370ea3bf1e21651ec687a63bc))
* **Ressources:** ajoute le bilan 2025 ([#6067](https://github.com/betagouv/ma-cantine/issues/6067)) ([c3cb4e2](https://github.com/betagouv/ma-cantine/commit/c3cb4e2b6c6c9793cf0d3ffeeba873281938c9b0))
* **Télédéclaration:** mise à jour des questions du volet "Menu végétarien" ([#6049](https://github.com/betagouv/ma-cantine/issues/6049)) ([808fc7a](https://github.com/betagouv/ma-cantine/commit/808fc7a44f9a3a9c493c0797163f5688ae68cb6f))
* **Télédéclaration:** Végétarien: déplace le bouton de remplissage automatique à la première question ([#6061](https://github.com/betagouv/ma-cantine/issues/6061)) ([9227c28](https://github.com/betagouv/ma-cantine/commit/9227c2810f8d46cda53da301d33f7aa12b2ae0e1))


### Améliorations

* **Brevo:** ajout des champs de bases utilisateurs (nom, prénom, email, dernière connexion) ([#6062](https://github.com/betagouv/ma-cantine/issues/6062)) ([43f4dfe](https://github.com/betagouv/ma-cantine/commit/43f4dfe050e4caa1b85d8e8b137b1821d3173d86))
* **Ressources:** homogénéise les noms des fichiers des rapports statistiques EGalim ([#6070](https://github.com/betagouv/ma-cantine/issues/6070)) ([bf0773b](https://github.com/betagouv/ma-cantine/commit/bf0773b26b223ec1b234e809e873a358e52e47b5))
* **Utilisateurs:** nouveau champ 'data' (JSONField) pour stocker des données calculées ([#6064](https://github.com/betagouv/ma-cantine/issues/6064)) ([bb48c5a](https://github.com/betagouv/ma-cantine/commit/bb48c5a3c23d918984a6f9996d83b1c36d58b22b))


### Corrections (bugs, typos...)

* **Imports:** Achats: remet un test de valeur non valide du regex ([#6059](https://github.com/betagouv/ma-cantine/issues/6059)) ([d735595](https://github.com/betagouv/ma-cantine/commit/d73559552457d6bc95b684cd82e82c55eb0205a9))
* **Imports:** affiche le format "excel" pour tous les imports ([#6063](https://github.com/betagouv/ma-cantine/issues/6063)) ([e16e155](https://github.com/betagouv/ma-cantine/commit/e16e1551d1193221c5e3e527cef160942eb3acbc))
* **Imports:** corrige des erreurs de formats des cellules d'Excel et autorise les majuscule dans le nom de colonnes ([#6065](https://github.com/betagouv/ma-cantine/issues/6065)) ([bcb7296](https://github.com/betagouv/ma-cantine/commit/bcb72961129eaebae7509bfa43941f89536bfc6d))
* **Télédéclaration:** Affiche le champ "Service proposé" ([#6060](https://github.com/betagouv/ma-cantine/issues/6060)) ([46135ee](https://github.com/betagouv/ma-cantine/commit/46135ee82a4b9d9a13a61c58fbe975b13c7a5ebb))


### Technique

* **Imports:** homogénéiser le nommage des views & tests ([#6052](https://github.com/betagouv/ma-cantine/issues/6052)) ([e7c858a](https://github.com/betagouv/ma-cantine/commit/e7c858a193c7f4ed0815d7ae1d736392e906f0a0))
* **Validata:** faire un peu le ménage dans les erreurs remontées ([#6050](https://github.com/betagouv/ma-cantine/issues/6050)) ([1a3f4a9](https://github.com/betagouv/ma-cantine/commit/1a3f4a9e25c95f6d8ac37fc37252524745d02df2))


### Documentation

* **Télédéclaration:** ajout d'un serializer pour l'endpoint campaign dates ([#6026](https://github.com/betagouv/ma-cantine/issues/6026)) ([efeb9b8](https://github.com/betagouv/ma-cantine/commit/efeb9b8c8d0d4de4107788dbf4c176d30bbef9a0))

## [2025.45.1](https://github.com/betagouv/ma-cantine/compare/v2025.45.0...v2025.45.1) (2025-12-19)


### Corrections (bugs, typos...)

* **Achats:** rend le champ caractéristique optionnel ([#6055](https://github.com/betagouv/ma-cantine/issues/6055)) ([029016a](https://github.com/betagouv/ma-cantine/commit/029016a8b82d7524fb2f3d9f085e14cbdf75aaa2))

## [2025.45.0](https://github.com/betagouv/ma-cantine/compare/v2025.44.0...v2025.45.0) (2025-12-17)


### Nouveautés

* **Achats:** Formulaire: rend les champs familles et caractéristiques obligatoires ([#6048](https://github.com/betagouv/ma-cantine/issues/6048)) ([d89fb3a](https://github.com/betagouv/ma-cantine/commit/d89fb3a53bb93bc5061cbcacab2542169a9af828))
* **Imports:** ajouter une prévisualisation de fichiers d'exemples valide et non-valide ([#6040](https://github.com/betagouv/ma-cantine/issues/6040)) ([51a5f31](https://github.com/betagouv/ma-cantine/commit/51a5f31aead62180c0fd4fdeb54ca809dd4ee4af))


### Améliorations

* **Achats:** renomme 'DEPARTMENT' en 'DEPARTEMENT' ([#6042](https://github.com/betagouv/ma-cantine/issues/6042)) ([cd76d2f](https://github.com/betagouv/ma-cantine/commit/cd76d2ff3281a322a1cf5f7445ad4aa3d466c67b))
* **Gaspillage alimentaire:** champ nombre de repas devient un champ libre ([#6044](https://github.com/betagouv/ma-cantine/issues/6044)) ([11fa0e7](https://github.com/betagouv/ma-cantine/commit/11fa0e734cd54e46881b434336bf3c910bdff4c7))
* **Imports:** Achats: rendre le champ caracteristiques obligatoire ([#6039](https://github.com/betagouv/ma-cantine/issues/6039)) ([c6c999e](https://github.com/betagouv/ma-cantine/commit/c6c999e42088b03da319981bcc8f7babe0fabdf8))
* **Tableur excel:** supprime le tableur obsolète ([#6047](https://github.com/betagouv/ma-cantine/issues/6047)) ([7c6eb2f](https://github.com/betagouv/ma-cantine/commit/7c6eb2f98a695e6eaa1a14cab986384ebab0c386))


### Corrections (bugs, typos...)

* **Télédéclaration:** ré-organise les icones EGalim et commerce équitable ([#6041](https://github.com/betagouv/ma-cantine/issues/6041)) ([f9bb794](https://github.com/betagouv/ma-cantine/commit/f9bb794680cf4151cf17f412891b4105edb7b741))


### Technique

* évite d'avoir en parallèle plusieurs Github Actions de test pour la même PR ([#6043](https://github.com/betagouv/ma-cantine/issues/6043)) ([f9fea13](https://github.com/betagouv/ma-cantine/commit/f9fea13d11c6f12de98b57b45c71b8c3eb373ef2))


### Documentation

* améliore la lisibilité des settings. documente la facon actuelle de lancer nos tests ([#6037](https://github.com/betagouv/ma-cantine/issues/6037)) ([846434c](https://github.com/betagouv/ma-cantine/commit/846434cfdb7deb332360eb312f06d86dbb724dc3))

## [2025.44.0](https://github.com/betagouv/ma-cantine/compare/v2025.43.0...v2025.44.0) (2025-12-16)


### Nouveautés

* **Import:** Cantines: remplacer les valeurs anglaises par leur version "verbeuse" française ([#6012](https://github.com/betagouv/ma-cantine/issues/6012)) ([dbe634f](https://github.com/betagouv/ma-cantine/commit/dbe634f975ea57ae9adf14cc5e570c509ecd42a3))
* **Imports:** Cantines: autorise les valeurs en anglais à l'import sans les afficher aux utilisateurs ([#6016](https://github.com/betagouv/ma-cantine/issues/6016)) ([793e9ce](https://github.com/betagouv/ma-cantine/commit/793e9ce0f63e2e71c6a7a98e0f3ca4cf1304a7c7))
* **Imports:** Cantines: supprime le type "Cuisine centrale et site" ([#6019](https://github.com/betagouv/ma-cantine/issues/6019)) ([a895264](https://github.com/betagouv/ma-cantine/commit/a895264ea5ba41580e70cdc6cf124eb9eb778831))


### Améliorations

* **Imports:** Achats: rendre le champ "famille_produits" obligatoire ([#5985](https://github.com/betagouv/ma-cantine/issues/5985)) ([c8c7c6a](https://github.com/betagouv/ma-cantine/commit/c8c7c6ad43bf8ff87f3c54e3dc70a359f6aba847))
* **Imports:** Cantines: amélioration des terminologies du schéma ([#5998](https://github.com/betagouv/ma-cantine/issues/5998)) ([28ee396](https://github.com/betagouv/ma-cantine/commit/28ee396bcdbac39ca58e67adb56918a94373ae7e))
* **Imports:** Schémas: rendre dynamique l'URL en fonction de la branche git ([#6033](https://github.com/betagouv/ma-cantine/issues/6033)) ([eb71955](https://github.com/betagouv/ma-cantine/commit/eb719555faacfdfa2968e4ce9753b3eafacbb173))


### Corrections (bugs, typos...)

* **CI:** lancer la suite de tests seulement à l'ouverture de la PR (fix 'on') ([#6032](https://github.com/betagouv/ma-cantine/issues/6032)) ([64dd905](https://github.com/betagouv/ma-cantine/commit/64dd905613a26a8b1b1c796ce8806f8a92daa897))
* **Imports:** Cantines: met à jour le fichier démo ([#6021](https://github.com/betagouv/ma-cantine/issues/6021)) ([0c82ac8](https://github.com/betagouv/ma-cantine/commit/0c82ac8a7315446cd1cf4d230c9f9e593ed54133))
* **Imports:** Cantines: supprime du fichier d'exemple le SIRET commençant par un zéro ([#6035](https://github.com/betagouv/ma-cantine/issues/6035)) ([fd7b312](https://github.com/betagouv/ma-cantine/commit/fd7b312cf8046a321f8119324fa75c7332e3976a))
* **Télédéclaration:** répare un test suite au bump de la version de la TD à 16 ([#6030](https://github.com/betagouv/ma-cantine/issues/6030)) ([429ec03](https://github.com/betagouv/ma-cantine/commit/429ec03921754bfb872b774c733c803abc787c25))


### Technique

* **CI:** permet à la variable "GIT_BRANCH" d'être une config d'environnement ([#6038](https://github.com/betagouv/ma-cantine/issues/6038)) ([de1dea9](https://github.com/betagouv/ma-cantine/commit/de1dea9f83a0c58e987aac190befe4bd39e23d35))


### Documentation

* **Télédéclaration:** bump à la version 16. Lister les changements ([#6005](https://github.com/betagouv/ma-cantine/issues/6005)) ([1e2eb17](https://github.com/betagouv/ma-cantine/commit/1e2eb1792f2d6c7812d34720ef264ff0521d8f98))

## [2025.43.0](https://github.com/betagouv/ma-cantine/compare/v2025.42.1...v2025.43.0) (2025-12-12)


### Nouveautés

* **Ressources:** ajout du support webinaire ([#6014](https://github.com/betagouv/ma-cantine/issues/6014)) ([562c413](https://github.com/betagouv/ma-cantine/commit/562c413ad692f70c57cbb4d9d048ffbc0b2b6f27))


### Améliorations

* **Achats:** Admin: accélérer le chargement ([#5983](https://github.com/betagouv/ma-cantine/issues/5983)) ([de1e87e](https://github.com/betagouv/ma-cantine/commit/de1e87e43e956aff11851c27fe99b03f0fadc1d7))
* **Achats:** Règles métiers: au moment du save, vérifier les règles de bases ([#5984](https://github.com/betagouv/ma-cantine/issues/5984)) ([81f209a](https://github.com/betagouv/ma-cantine/commit/81f209a3f4dc0de564ddafc8a8cc3d57cbe676f6))


### Corrections (bugs, typos...)

* **Cantines:** Affiche: répare l'affichage des données dans le cas de satellites qui ont TD mais pas leur centrale ([#6022](https://github.com/betagouv/ma-cantine/issues/6022)) ([6ece192](https://github.com/betagouv/ma-cantine/commit/6ece192c3247a70a009ff80fbbc806db026d62d1))
* **Trouver une cantine:** corrige les graphiques "taux télédéclaration" qui ne s'affichaient  ([#6018](https://github.com/betagouv/ma-cantine/issues/6018)) ([7520269](https://github.com/betagouv/ma-cantine/commit/7520269a4d07d3bad714dd768fdbe20624476e0f))


### Technique

* **Télédéclaration:** bouge la logique TD des Diagnostic dans un fichier séparé ([#6003](https://github.com/betagouv/ma-cantine/issues/6003)) ([d66f81e](https://github.com/betagouv/ma-cantine/commit/d66f81eb5c57ce8f0d76f434a26be6c51ca42146))

## [2025.42.1](https://github.com/betagouv/ma-cantine/compare/v2025.42.0...v2025.42.1) (2025-12-10)


### Améliorations

* **Cantines:** enlever le formulaire de contact sur la page vitrine de chaque cantine ([#5914](https://github.com/betagouv/ma-cantine/issues/5914)) ([b95a1d6](https://github.com/betagouv/ma-cantine/commit/b95a1d6c025e10acae0d1d7592a215143d1adfe3))


### Corrections (bugs, typos...)

* **CI:** corrige les tests en erreur de l'import diagnostic ([#6010](https://github.com/betagouv/ma-cantine/issues/6010)) ([e477ceb](https://github.com/betagouv/ma-cantine/commit/e477ceb673e1bb4880d2dcad560dff2989d20136))
* **Crisp:** supprime et remplace les références à l'ancienne url de documentation de Gitbook ([#6002](https://github.com/betagouv/ma-cantine/issues/6002)) ([81ba35a](https://github.com/betagouv/ma-cantine/commit/81ba35a271e1240ba244fb5466d8fe7321ee2c95))
* **Foire aux questions:** supprime la page ([#6007](https://github.com/betagouv/ma-cantine/issues/6007)) ([a52a4cd](https://github.com/betagouv/ma-cantine/commit/a52a4cdac9482c40fd6e1f010e8bba8c99158156))
* **Imports:** ouvre le centre de ressources dans un nouvel onglet ([#6000](https://github.com/betagouv/ma-cantine/issues/6000)) ([344ce52](https://github.com/betagouv/ma-cantine/commit/344ce524c78b255ffa7f9372d4d3ede2e84163a7))
* **Menu:** supprime le lien vers la page d'import des fichiers du sous-menu "Aide" ([#6008](https://github.com/betagouv/ma-cantine/issues/6008)) ([a2afeb6](https://github.com/betagouv/ma-cantine/commit/a2afeb6b70471410dc126a09fc2d0e60f20278c6))
* **Tableau de bord:** met à jour les tuiles de bas de page ([#6006](https://github.com/betagouv/ma-cantine/issues/6006)) ([caa6b02](https://github.com/betagouv/ma-cantine/commit/caa6b02944779fa86c407bd9cf05e588090bc28c))
* **Télédéclaration:** Justificatif: répare l'affichage des secteurs de la cantine ([#6009](https://github.com/betagouv/ma-cantine/issues/6009)) ([7fae2d5](https://github.com/betagouv/ma-cantine/commit/7fae2d58c5d0c782700d35ad62a746a249b319f8))
* **Webinaires:** mise à jour de la page ([#6004](https://github.com/betagouv/ma-cantine/issues/6004)) ([a83d3e8](https://github.com/betagouv/ma-cantine/commit/a83d3e8eec480a7a7e11cd9b750a60641cc0a543))

## [2025.42.0](https://github.com/betagouv/ma-cantine/compare/v2025.41.1...v2025.42.0) (2025-12-09)


### Nouveautés

* **Ressources:** ajout de l'infographie de l'ademe sur le gaspillage ([#5970](https://github.com/betagouv/ma-cantine/issues/5970)) ([53aac73](https://github.com/betagouv/ma-cantine/commit/53aac732809526764e9730896d8d8c8127458540))
* **Télédéclaration:** affiche le coût des denrées dans le tunnel "Appro" ([#5991](https://github.com/betagouv/ma-cantine/issues/5991)) ([3cf8cc7](https://github.com/betagouv/ma-cantine/commit/3cf8cc743ff809f3f5d5236a63d09b3b59f1fb64))
* **Télédéclaration:** afficher les nouveaux champs de la TD détaillée hors-tunnel ([#5973](https://github.com/betagouv/ma-cantine/issues/5973)) ([6018b0c](https://github.com/betagouv/ma-cantine/commit/6018b0c3ba68e20fdb583db49c7b00fc61db2e9d))
* **Télédéclaration:** ajoute le remplissage automatique à partir des achats pour les catégories bio + commerce équitable ([#5980](https://github.com/betagouv/ma-cantine/issues/5980)) ([46f6e01](https://github.com/betagouv/ma-cantine/commit/46f6e01a39927d6de60c9c53ee025c4994d4c19f))
* **Télédéclaration:** ajoute les champs du commerce équitable dans l'étape bio ([#5972](https://github.com/betagouv/ma-cantine/issues/5972)) ([3537161](https://github.com/betagouv/ma-cantine/commit/353716120e604bff3f6e24b70fc35cddc4d020af))
* **Télédéclaration:** branche la correction d'un bilan et l'affichage dynamique une fois le bilan télédéclaré ([#5992](https://github.com/betagouv/ma-cantine/issues/5992)) ([4c6a632](https://github.com/betagouv/ma-cantine/commit/4c6a632aa1ef5aaa31204b59c546d58c5e74a268))
* **Télédéclaration:** rend obligatoire des champs de la TD détaillée ([#5969](https://github.com/betagouv/ma-cantine/issues/5969)) ([de76751](https://github.com/betagouv/ma-cantine/commit/de7675167eb85ca18b7fff793ba943eacbba2459))


### Améliorations

* **Admin:** ré-afficher la gestion des groupes d'utilisateurs ([#5967](https://github.com/betagouv/ma-cantine/issues/5967)) ([9dc4a26](https://github.com/betagouv/ma-cantine/commit/9dc4a26bb823dc28dc79207537a277101d591631))
* **Télédéclaration:** améliore le parcours entre les pages "Bilan" et "Modifier ma cantine" ([#5993](https://github.com/betagouv/ma-cantine/issues/5993)) ([0ebd29d](https://github.com/betagouv/ma-cantine/commit/0ebd29dfa2ff65b5dcae903047006d68af9c7e5f))
* **Télédéclaration:** améliore les catégories "dont origine France" de la TD détaillée ([#5987](https://github.com/betagouv/ma-cantine/issues/5987)) ([8f5d940](https://github.com/betagouv/ma-cantine/commit/8f5d94089af067a5a08d621efbca5b1868c677fc))
* **Télédéclaration:** au remplissage automatique depuis les achats autorise les valeurs vides pour les champs non obligatoires ([#5975](https://github.com/betagouv/ma-cantine/issues/5975)) ([0c5f718](https://github.com/betagouv/ma-cantine/commit/0c5f71812edc95e2b9c71908b88223ca4f49a4a7))
* **Télédéclaration:** mise à jour des terminologies ([#5974](https://github.com/betagouv/ma-cantine/issues/5974)) ([71321f0](https://github.com/betagouv/ma-cantine/commit/71321f098102eb15341b30e010c882c0d04f9723))
* **Télédéclaration:** nouvel endpoint coté Diagnostic pour annuler une télédéclaration ([#5989](https://github.com/betagouv/ma-cantine/issues/5989)) ([e1b7044](https://github.com/betagouv/ma-cantine/commit/e1b704424f5acc4ae7fbf2e68bcf2ddf4a720f94))
* **Télédéclaration:** nouvel endpoint coté Diagnostic pour télédéclarer ([#5981](https://github.com/betagouv/ma-cantine/issues/5981)) ([d451100](https://github.com/betagouv/ma-cantine/commit/d4511005e81a37ef9a4f492bca7f5d2667eb9843))


### Corrections (bugs, typos...)

* **Télédéclaration:** ajoute les nouveaux champs dans les totaux provenant des achats ([#5976](https://github.com/betagouv/ma-cantine/issues/5976)) ([3866fdd](https://github.com/betagouv/ma-cantine/commit/3866fddc84feccfca9d5dedadd69e9f8f0151bc2))
* **Télédéclaration:** branche le bouton "Télédéclarer" sur la nouvelle route api ([#5986](https://github.com/betagouv/ma-cantine/issues/5986)) ([2ed5e90](https://github.com/betagouv/ma-cantine/commit/2ed5e9008f201d290cbf7e9f88b4f9a0c17edd68))
* **Télédéclaration:** calculer les actions 'Télédéclaré' sur la table Diagnostic ([#5988](https://github.com/betagouv/ma-cantine/issues/5988)) ([f86eb39](https://github.com/betagouv/ma-cantine/commit/f86eb39001871db5ce4d3459d1cd6ee58b8cfe1e))
* **Télédéclaration:** corrige l'erreur de variable inconnue ([#5968](https://github.com/betagouv/ma-cantine/issues/5968)) ([d20adf5](https://github.com/betagouv/ma-cantine/commit/d20adf595d918a1cfdb672ea37b18571b42166f3))
* **Télédéclaration:** recettage (plusieurs corrections) ([#5994](https://github.com/betagouv/ma-cantine/issues/5994)) ([ec1d2cc](https://github.com/betagouv/ma-cantine/commit/ec1d2cc0e2491860b0bb94ef0d06802546996f56))
* **Télédéclaration:** rend obligatoire l'étape 'choix du mode de saisie' (simplifiée ou détaillée) ([#5978](https://github.com/betagouv/ma-cantine/issues/5978)) ([4bbcb98](https://github.com/betagouv/ma-cantine/commit/4bbcb989f7de77ab34ef705f1bd1e3bab02737ea))


### Technique

* **Achats:** réorganise les tests (list / get / create / update / delete) ([#5977](https://github.com/betagouv/ma-cantine/issues/5977)) ([79215b7](https://github.com/betagouv/ma-cantine/commit/79215b7b14cb45aa6fdfea889c0548a986adb3ba))
* **API:** enlever les camelize et JSONResponse inutiles ([#5909](https://github.com/betagouv/ma-cantine/issues/5909)) ([d4f79d1](https://github.com/betagouv/ma-cantine/commit/d4f79d14c6b22f37c4a436709e76279a7f698df7))
* **API:** généraliser l'usage de PATCH (au lieu de PUT) pour la modification ([#5966](https://github.com/betagouv/ma-cantine/issues/5966)) ([9eefdca](https://github.com/betagouv/ma-cantine/commit/9eefdca59a370dcda304725150c36bc9eaa694c9))
* **Diagnostics:** réorgnise les tests (create / update) ([#5979](https://github.com/betagouv/ma-cantine/issues/5979)) ([ccd8451](https://github.com/betagouv/ma-cantine/commit/ccd8451bf489cad1dea2be431177db732f208c1f))
* **Télédéclaration:** ajoute les règles métiers "remplie" sur les TD simplifiée et détaillée (et sépare avant/après 2025) ([#5960](https://github.com/betagouv/ma-cantine/issues/5960)) ([8c82094](https://github.com/betagouv/ma-cantine/commit/8c82094728a85f84469e77dc6c91b3a5d8e086b8))
* **Télédéclaration:** renomme le nouvel endpoint de création de TD en '/teledeclaration/create' ([#5990](https://github.com/betagouv/ma-cantine/issues/5990)) ([ab35213](https://github.com/betagouv/ma-cantine/commit/ab352130348bff8651950078ea80e32e27c1f60b))
* **Télédéclaration:** supprime les anciennes URL de création et annulation de TD ([#5996](https://github.com/betagouv/ma-cantine/issues/5996)) ([d2952a8](https://github.com/betagouv/ma-cantine/commit/d2952a820804a4d38b6d89a9f7c3ac74d10b8265))

## [2025.41.1](https://github.com/betagouv/ma-cantine/compare/v2025.41.0...v2025.41.1) (2025-12-03)


### Améliorations

* **Evaluation Gaspillage:** API: les rendre visible dans le swagger et permettre aux éditeurs de les créer & modifier ([#5962](https://github.com/betagouv/ma-cantine/issues/5962)) ([0fdb8ae](https://github.com/betagouv/ma-cantine/commit/0fdb8ae202ce100c24221361185eb502c380536b))


### Technique

* **deps:** bump django from 5.1.14 to 5.1.15 ([#5964](https://github.com/betagouv/ma-cantine/issues/5964)) ([73f3b2a](https://github.com/betagouv/ma-cantine/commit/73f3b2a9bebd9c8572859b85db00ea589a2a7aed))
* **Télédéclaration:** renomme 'short_distribution' en 'circuit_court' ([#5965](https://github.com/betagouv/ma-cantine/issues/5965)) ([b787b2a](https://github.com/betagouv/ma-cantine/commit/b787b2adabdbd8354e51035ba46779bfe610fbdf))

## [2025.41.0](https://github.com/betagouv/ma-cantine/compare/v2025.40.0...v2025.41.0) (2025-12-03)


### Nouveautés

* **Bandeau information:** ajout d'un bandeau d'information pour communiquer globalement sur le site ([#5791](https://github.com/betagouv/ma-cantine/issues/5791)) ([51daa3b](https://github.com/betagouv/ma-cantine/commit/51daa3b0d8fe759a7e3128d631ffcead98d4c1e1))
* **Télédéclaration:** affiche les nouveaux champs dans les informations du bilan à télédéclarer ([#5922](https://github.com/betagouv/ma-cantine/issues/5922)) ([ae1a865](https://github.com/betagouv/ma-cantine/commit/ae1a86537a0c1bd876ad3849ea0cfdade16277e8))
* **Télédéclaration:** ajout de l'étape "origine France" dans le tunnel ([#5898](https://github.com/betagouv/ma-cantine/issues/5898)) ([6fd56ef](https://github.com/betagouv/ma-cantine/commit/6fd56ef724504d84dfc383474aa6d84d99da4113))
* **Télédéclaration:** ajout des champs "Dont commerce équitable" (tunnel simplifiée) ([#5921](https://github.com/betagouv/ma-cantine/issues/5921)) ([b0da757](https://github.com/betagouv/ma-cantine/commit/b0da7570cc72210d77802c0d4bdf32d9fb5fad13))
* **Télédéclaration:** ajout du champ "produits de la mer et de l’aquaculture origine France" ([#5919](https://github.com/betagouv/ma-cantine/issues/5919)) ([be4caae](https://github.com/betagouv/ma-cantine/commit/be4caae317bb990ce0f4c2a9bd2a334b422d6b88))
* **Télédéclaration:** des champs deviennent obligatoires ([#5897](https://github.com/betagouv/ma-cantine/issues/5897)) ([68a1a4e](https://github.com/betagouv/ma-cantine/commit/68a1a4e45856800b7fc57525d9836d871fc83144))


### Améliorations

* **Diagnostic:** créer les nouveaux champs 'dont commerce équitable' (bilans simplifiés et détaillés) ([#5907](https://github.com/betagouv/ma-cantine/issues/5907)) ([039321b](https://github.com/betagouv/ma-cantine/commit/039321b07ac130ab1dd7701c91eff3119eb579c8))
* **Télédéclaration:** ajouter les dates de campagne 2026 dans le code ([#5913](https://github.com/betagouv/ma-cantine/issues/5913)) ([9e5eb15](https://github.com/betagouv/ma-cantine/commit/9e5eb157a8b9dbac4444eb8e730b6dd884c3d205))
* **Télédéclaration:** homogénéisation du vocabulaire (origine France et Produits de la mer) ([#5920](https://github.com/betagouv/ma-cantine/issues/5920)) ([2185f38](https://github.com/betagouv/ma-cantine/commit/2185f38bbfc3cf40f8348f67f4f37ccdc859bfa7))
* **Télédéclaration:** met à jour les descriptions des champs (origine france, qq descriptions) ([#5900](https://github.com/betagouv/ma-cantine/issues/5900)) ([5580e21](https://github.com/betagouv/ma-cantine/commit/5580e21f833c84a9fb6670b2cf27d17c528d013d))


### Corrections (bugs, typos...)

* **Télédéclaration:** maj des actions suite aux changements sur les champs obligatoires ([#5952](https://github.com/betagouv/ma-cantine/issues/5952)) ([528f8b7](https://github.com/betagouv/ma-cantine/commit/528f8b7014c7c0cc6e0938fe02b8b64dd3f72cfa))
* **Télédéclaration:** mise à jour des terminologies suite au recettage de la télédéclaration simplifiée ([#5957](https://github.com/betagouv/ma-cantine/issues/5957)) ([37a8ea4](https://github.com/betagouv/ma-cantine/commit/37a8ea4551cb0ac03daf1cf5d7e6f337efa50891))
* **Télédéclaration:** renommer le champ value_egalim_others_dont_commerce_equitable_ht ([#5951](https://github.com/betagouv/ma-cantine/issues/5951)) ([e96e396](https://github.com/betagouv/ma-cantine/commit/e96e39624feb2ae9f464cf69d57c5d10122bbca4))
* **Télédéclaration:** répare un test suite au changement vers 'provenance France' ([#5955](https://github.com/betagouv/ma-cantine/issues/5955)) ([1a46800](https://github.com/betagouv/ma-cantine/commit/1a468009a88593b91cbfb15c35d86709770611c6))
* **Télédéclarations:** réparer les tests avant MEP ([#5961](https://github.com/betagouv/ma-cantine/issues/5961)) ([8812bd0](https://github.com/betagouv/ma-cantine/commit/8812bd01e514c90bcd05923255414683da55b0fc))
* **Télédéclarations:** Tunnel simplifié: répare le pré-remplissage à partir des achats ([#5950](https://github.com/betagouv/ma-cantine/issues/5950)) ([ee40c81](https://github.com/betagouv/ma-cantine/commit/ee40c81d52a6e9f9f6189f94d21d408c7cdc522d))
* **Télédéclaration:** Tunnel simplifié: corrige la sauvegarde des nouvelles valeurs ([#5949](https://github.com/betagouv/ma-cantine/issues/5949)) ([b70787d](https://github.com/betagouv/ma-cantine/commit/b70787d82fc0443c3774a1c66fb14374ade1d909))


### Technique

* **Diagnostic:** clean du modèle avant d'ajouter les nouveaux champs ([#5906](https://github.com/betagouv/ma-cantine/issues/5906)) ([865da2e](https://github.com/betagouv/ma-cantine/commit/865da2e268bfb6f6b69f89e2c43b5cd5369d0f5f))
* **Télédéclaration:** API: supprime les serializers plus utilisés ([#5958](https://github.com/betagouv/ma-cantine/issues/5958)) ([09ffda7](https://github.com/betagouv/ma-cantine/commit/09ffda7a4971ffaf7fdeb16379ec5af125c0f80a))
* **Télédéclaration:** clarifier les champs (1/3): meat & fish deviennent viandes_volailles et produits_de_la_mer. Enlever _ht ([#5953](https://github.com/betagouv/ma-cantine/issues/5953)) ([329f56c](https://github.com/betagouv/ma-cantine/commit/329f56c6a2a48e849bc71b82f7e21a468d20e5c3))
* **Télédéclaration:** clarifier les champs (2/3): renommer les autres champs en français. Enlever _ht ([#5956](https://github.com/betagouv/ma-cantine/issues/5956)) ([62f15b6](https://github.com/betagouv/ma-cantine/commit/62f15b67e5bd3ca7a33bac09fd07a5daec198a06))
* **Télédéclaration:** clarifier les champs (3/3): renommer 'value' en 'valeur' ([#5959](https://github.com/betagouv/ma-cantine/issues/5959)) ([49f7558](https://github.com/betagouv/ma-cantine/commit/49f755829990de4ee239475b32e9d09e9b5eaf3c))
* **Tests:** enlever les warning min_value ou max_value 'should be a Decimal instance' ([#5917](https://github.com/betagouv/ma-cantine/issues/5917)) ([2421667](https://github.com/betagouv/ma-cantine/commit/2421667df1d02df3434d33db319cf22c0f1a2f61))

## [2025.40.0](https://github.com/betagouv/ma-cantine/compare/v2025.39.1...v2025.40.0) (2025-12-01)


### Nouveautés

* **Secteurs:** utilise le nouveau champ secteur dans le frontend ([#5915](https://github.com/betagouv/ma-cantine/issues/5915)) ([ce9255c](https://github.com/betagouv/ma-cantine/commit/ce9255c9155681a1b767c7acf4e5a025112038ec))


### Améliorations

* **Cantines:** migrer le champ 'secteurs' d'une relation (M2M) vers un champ liste (ArrayField) [1/2] ([#5886](https://github.com/betagouv/ma-cantine/issues/5886)) ([f88bdf4](https://github.com/betagouv/ma-cantine/commit/f88bdf4c20b95782e64f8a17475f0d6992c9a8d6))
* **Cantines:** Règles métiers: ajouter les contraintes sur les secteurs ([#5895](https://github.com/betagouv/ma-cantine/issues/5895)) ([f6f7a46](https://github.com/betagouv/ma-cantine/commit/f6f7a46a83fddd7abb961cd379cb44b6b4138452))
* **Ressources:** ajoute 4 documents ([#5923](https://github.com/betagouv/ma-cantine/issues/5923)) ([3888d0d](https://github.com/betagouv/ma-cantine/commit/3888d0dfac95190833bb86019009d540454b5db3))


### Corrections (bugs, typos...)

* **API Stats:** corrige les stats 'inconnu' suite aux changements sur les secteurs ([#5908](https://github.com/betagouv/ma-cantine/issues/5908)) ([ef0daf4](https://github.com/betagouv/ma-cantine/commit/ef0daf488d651b7369118f9da7de0cf5d11c9452))
* **CI:** remplacer 'npm install' par 'npm ci' pour les instances déployées ([#5911](https://github.com/betagouv/ma-cantine/issues/5911)) ([3f8d4b1](https://github.com/betagouv/ma-cantine/commit/3f8d4b14eee5d2214511eb730edf1ad07576a3ed))
* **Tests:** répare un test sur les exports open_data qui échoue régulièrement ([#5905](https://github.com/betagouv/ma-cantine/issues/5905)) ([c93747a](https://github.com/betagouv/ma-cantine/commit/c93747ac2a586814ed88fdac9764def6cf6a4f37))
* **Tests:** s'assurer qu'il n'y a pas d'emails générés en double ([#5901](https://github.com/betagouv/ma-cantine/issues/5901)) ([ae0ddaf](https://github.com/betagouv/ma-cantine/commit/ae0ddaf81106fda3225af5d06ba5e63b03bb1138))


### Technique

* **API:** enlever l'endpoint 'canteenLocations' qui n'est pas utilisé ([#5910](https://github.com/betagouv/ma-cantine/issues/5910)) ([ad39192](https://github.com/betagouv/ma-cantine/commit/ad391924c4d9f0d16df42e70d550282bc0a3d1ad))
* **API:** Ministères de tutelle: améliorer la documentation ([#5903](https://github.com/betagouv/ma-cantine/issues/5903)) ([4c7f804](https://github.com/betagouv/ma-cantine/commit/4c7f804a3793d5f31fdcfda18fbbfd55ee16861e))
* **API:** Secteurs: renvoyer la liste à partir des enum (et non du M2M) ([#5902](https://github.com/betagouv/ma-cantine/issues/5902)) ([12733a8](https://github.com/betagouv/ma-cantine/commit/12733a81588f82ab2e1c9272964cf7fab333708e))
* **Securité:** dependabot: rajouter un cooldown de 7 jours ([#5925](https://github.com/betagouv/ma-cantine/issues/5925)) ([509cdff](https://github.com/betagouv/ma-cantine/commit/509cdffdcab8ae36e9bc9a1ea0a5701a557f4754))
* **Sécurité:** npm: utiliser le flag ignore-scripts (protection Shai-Hulud) ([#5924](https://github.com/betagouv/ma-cantine/issues/5924)) ([94c6dd1](https://github.com/betagouv/ma-cantine/commit/94c6dd1fc5e1ae90925e3751426775ab08b89ad3))
* **Tests:** remplacer Factory.create() par Factory() ([#5916](https://github.com/betagouv/ma-cantine/issues/5916)) ([cc6968c](https://github.com/betagouv/ma-cantine/commit/cc6968c61f858f461eae48c7b6800cb964543136))

## [2025.39.1](https://github.com/betagouv/ma-cantine/compare/v2025.39.0...v2025.39.1) (2025-11-18)


### Améliorations

* **Cantines:** Règles métiers: enlever les contraintes sur le siret de la CC ([#5884](https://github.com/betagouv/ma-cantine/issues/5884)) ([b457b36](https://github.com/betagouv/ma-cantine/commit/b457b363220c1e722bba82ae22e91ee4892392ac))
* **Cantines:** supprime le sélecteur de cuisine centrale ([#5891](https://github.com/betagouv/ma-cantine/issues/5891)) ([46227aa](https://github.com/betagouv/ma-cantine/commit/46227aa86c11c4bd6ad9fca5d0f0ec2bbb133c72))
* **Tableau de bord:** multiples améliorations ([#5888](https://github.com/betagouv/ma-cantine/issues/5888)) ([1267809](https://github.com/betagouv/ma-cantine/commit/12678094e042059375ededb24328154e3081d8cd))


### Corrections (bugs, typos...)

* **Données personnelles:** homogénéise le nom de la plateforme ([#5889](https://github.com/betagouv/ma-cantine/issues/5889)) ([fce131a](https://github.com/betagouv/ma-cantine/commit/fce131ac7f3fe37eede7f09814d62a1527e3ab0e))
* **Observatoire:** répare la stat 'viande & aquaculture EGalim' ([#5893](https://github.com/betagouv/ma-cantine/issues/5893)) ([fcb8fae](https://github.com/betagouv/ma-cantine/commit/fcb8faea41e1b013fbced3ebe0adbd86110dda7d))
* **Secteurs:** API: répare un bug sur le swagger suite au récent renommage ([#5892](https://github.com/betagouv/ma-cantine/issues/5892)) ([a828b51](https://github.com/betagouv/ma-cantine/commit/a828b518d5d27b54be97d8988d567f3cac9f3218))


### Technique

* **Secteurs:** créer les enum dans le code à partir des données présentes en DB ([#5878](https://github.com/betagouv/ma-cantine/issues/5878)) ([0069f23](https://github.com/betagouv/ma-cantine/commit/0069f2347d35b8fbd7d1e588f3ae21b5143f4f7b))

## [2025.39.0](https://github.com/betagouv/ma-cantine/compare/v2025.38.0...v2025.39.0) (2025-11-14)


### Nouveautés

* **Badge:** ajoute le nouvel affichage du badge en vue2 ([#5883](https://github.com/betagouv/ma-cantine/issues/5883)) ([5acddcd](https://github.com/betagouv/ma-cantine/commit/5acddcd96e83ec543f9074727dd67ce342956c58))
* **Comprendre mes obligation:** remplace la page par le contenu récupéré depuis Crisp ([#5505](https://github.com/betagouv/ma-cantine/issues/5505)) ([87ec4cc](https://github.com/betagouv/ma-cantine/commit/87ec4cc0c0577512723184b1c67e703e3577b77b))
* **Tableu de bord:** ajout du bouton "Je donne mon avis" ([#5874](https://github.com/betagouv/ma-cantine/issues/5874)) ([a7ca3cd](https://github.com/betagouv/ma-cantine/commit/a7ca3cdfd1e821b37086fa8009115e51510cd85c))


### Améliorations

* **Imports bilan:** suppression des pages en attendant leur mise à jour  ([#5873](https://github.com/betagouv/ma-cantine/issues/5873)) ([fb2799b](https://github.com/betagouv/ma-cantine/commit/fb2799b3a9cfe016c7ac6be9c220712a47259967))
* **Imports:** simplification de la page tampon ([#5870](https://github.com/betagouv/ma-cantine/issues/5870)) ([fd6ac98](https://github.com/betagouv/ma-cantine/commit/fd6ac985df6eff65d0a88c58db071c3b1ab7fc10))
* **Tableau de bord:** mise en avant des tuiles ([#5882](https://github.com/betagouv/ma-cantine/issues/5882)) ([132d0aa](https://github.com/betagouv/ma-cantine/commit/132d0aaccddaf4d05cd433d27ebf0822a338370b))
* **Tableau de bord:** ré-organisation des colonnes "Statut" et "Actions" pour regrouper dans "Télédéclaration" ([#5877](https://github.com/betagouv/ma-cantine/issues/5877)) ([8895310](https://github.com/betagouv/ma-cantine/commit/88953102d04c1f4e33eafca12b74866606865be2))
* **Tableau de bord:** simplification du badge ([#5881](https://github.com/betagouv/ma-cantine/issues/5881)) ([062eb3a](https://github.com/betagouv/ma-cantine/commit/062eb3af59b8efefa4b18079f715158d125b09e9))


### Corrections (bugs, typos...)

* **Tableau de bord:** renommer 'Créer une cantine' en 'Ajouter une cantine' pour homogénéiser ([#5885](https://github.com/betagouv/ma-cantine/issues/5885)) ([2b34a4d](https://github.com/betagouv/ma-cantine/commit/2b34a4d293ea677cbbffccb19bd60512ba588516))


### Technique

* **Admin:** basculer la liste des secteurs en lecture-seule ([#5875](https://github.com/betagouv/ma-cantine/issues/5875)) ([bcb09d6](https://github.com/betagouv/ma-cantine/commit/bcb09d69f849e8679c95cd0afd3c58098212fda4))
* bouge les CreationSource dans un fichier dédié ([#5880](https://github.com/betagouv/ma-cantine/issues/5880)) ([53939ff](https://github.com/betagouv/ma-cantine/commit/53939ffaba475c267184158943219c1be0e9e35f))
* Checker le linting de l'app Vue 3 + noms de tâches plus claires ([#5871](https://github.com/betagouv/ma-cantine/issues/5871)) ([e0978b7](https://github.com/betagouv/ma-cantine/commit/e0978b7be37f874a1fb233a37d9b8af4792aa65a))
* **Geo:** bouger les départements & les régions dans le même fichier ([#5879](https://github.com/betagouv/ma-cantine/issues/5879)) ([63ab776](https://github.com/betagouv/ma-cantine/commit/63ab7761a0f142a0aa834704bc9cf95bb48ac15b))
* **Secteurs:** renommer 'sectors' en 'sectors_m2m' ([#5876](https://github.com/betagouv/ma-cantine/issues/5876)) ([1ab566d](https://github.com/betagouv/ma-cantine/commit/1ab566dfd42e80b8c2a73108368d551ba0c4a400))

## [2025.38.0](https://github.com/betagouv/ma-cantine/compare/v2025.37.0...v2025.38.0) (2025-11-10)


### Nouveautés

* **Tableau de bord:** ajout du bouton d'action rapide ([#5862](https://github.com/betagouv/ma-cantine/issues/5862)) ([de67620](https://github.com/betagouv/ma-cantine/commit/de676207387eb7bbdfba71f6e9c21f051b8d6360))
* **Tableau de bord:** ajoute la barre de recherche ([#5863](https://github.com/betagouv/ma-cantine/issues/5863)) ([f6e1165](https://github.com/betagouv/ma-cantine/commit/f6e1165c589c1976555cc9180702eaf04eb59124))
* **Tableau de bord:** remplace l'ancienne page par la nouvelle ([#5866](https://github.com/betagouv/ma-cantine/issues/5866)) ([5c392ea](https://github.com/betagouv/ma-cantine/commit/5c392eaa673c9f99adfe281a3b2684f415e546bb))


### Améliorations

* **Accessibilité:** ajout du plugin 'eslint-plugin-vuejs-accessibility' pour détecter quelques erreurs de bases ([#5868](https://github.com/betagouv/ma-cantine/issues/5868)) ([c086e87](https://github.com/betagouv/ma-cantine/commit/c086e879f467de617cb3c52ba0fa24d1392a41d8))
* **Tableau de bord:** améliore le responsive, l'accessibilité et petite simplification de code ([#5864](https://github.com/betagouv/ma-cantine/issues/5864)) ([171942d](https://github.com/betagouv/ma-cantine/commit/171942dbe9fe8f2bc98c226220f879e1cb6e4e78))


### Corrections (bugs, typos...)

* **Tableau de bord:** corrige l'url du lien "Modifier la cantine" ([#5869](https://github.com/betagouv/ma-cantine/issues/5869)) ([55da84f](https://github.com/betagouv/ma-cantine/commit/55da84f4eefb6a77bdd577b198371c8a4598c9a0))
* **Tableau de bord:** multiples corrections suite au recettage ([#5867](https://github.com/betagouv/ma-cantine/issues/5867)) ([14a71a4](https://github.com/betagouv/ma-cantine/commit/14a71a4c485e4c7f3a54f33f824f72153cf1c791))

## [2025.37.0](https://github.com/betagouv/ma-cantine/compare/v2025.36.1...v2025.37.0) (2025-11-06)


### Nouveautés

* **Ressources:** ajout des documents de notre ancien support gitbook ([#5848](https://github.com/betagouv/ma-cantine/issues/5848)) ([691b199](https://github.com/betagouv/ma-cantine/commit/691b199191f7ea5ce0dd36c03ae5d41580529a57))
* **Tableau de bord:** ajout du bouton "Gérer mes cantines" ([#5853](https://github.com/betagouv/ma-cantine/issues/5853)) ([b49a39c](https://github.com/betagouv/ma-cantine/commit/b49a39c72d55d5ecd372467be435aa41434b1d9d))
* **Tableau de bord:** ajoute la pagination ([#5852](https://github.com/betagouv/ma-cantine/issues/5852)) ([f3cf800](https://github.com/betagouv/ma-cantine/commit/f3cf8000aa96c2d08b99e0d6e69d35ae2f5e8df0))


### Améliorations

* **Cantines:** Règles métiers: ajout des min sur daily_meal_count (3) & yearly_meal_count (420) ([#5847](https://github.com/betagouv/ma-cantine/issues/5847)) ([3175065](https://github.com/betagouv/ma-cantine/commit/31750657fbd78fd03f666de9423e2d01d2663514))
* **Cantines:** Règles métiers: rendre le champ siret unique (sur les cantines ouvertes) ([#5849](https://github.com/betagouv/ma-cantine/issues/5849)) ([2675442](https://github.com/betagouv/ma-cantine/commit/26754429bd1e98cde475685bc54694fce9ca5a93))
* **Création de cantines:** intégrer la vérification du nombre minimum de repas jours et annuels côté frontend  ([#5857](https://github.com/betagouv/ma-cantine/issues/5857)) ([3bfe964](https://github.com/betagouv/ma-cantine/commit/3bfe9645f545c74320f6afd2e9913ca415dc94cc))
* **Footer:** ajout d'un lien vers le code source ([#5861](https://github.com/betagouv/ma-cantine/issues/5861)) ([a531a66](https://github.com/betagouv/ma-cantine/commit/a531a66e7dc9faebc23c2ed4af81e4b18131308f))


### Corrections (bugs, typos...)

* **Ajouter une cantine:** modification du texte d'introduction ([#5854](https://github.com/betagouv/ma-cantine/issues/5854)) ([1fa3595](https://github.com/betagouv/ma-cantine/commit/1fa359567ab427de04fa38f22c5dc251ae744f4a))
* **Cantines:** Règles métiers: répare un test suite aux nouvelles contraintes sur le min des meal_count. ref [#5847](https://github.com/betagouv/ma-cantine/issues/5847) ([#5855](https://github.com/betagouv/ma-cantine/issues/5855)) ([c31becd](https://github.com/betagouv/ma-cantine/commit/c31becdf6a6476fccecdead52d2d928c7eddac60))
* **Formulaire de contact:** envoyer les emails au format text/html ([#5856](https://github.com/betagouv/ma-cantine/issues/5856)) ([e46cd39](https://github.com/betagouv/ma-cantine/commit/e46cd39bdfc2f27aebcf469de7e28b57da500aad))


### Technique

* **deps:** bump django from 5.1.13 to 5.1.14 ([#5860](https://github.com/betagouv/ma-cantine/issues/5860)) ([a63a92f](https://github.com/betagouv/ma-cantine/commit/a63a92fb7bfc4b68a5aaed3e4f031e48ce4e7b92))
* **Tests:** Cantines: réorganise les fichiers de tests pour en avoir 1 par endpoint ([#5845](https://github.com/betagouv/ma-cantine/issues/5845)) ([7d40390](https://github.com/betagouv/ma-cantine/commit/7d403908850cbf961e2a98e1135c16d3ef9175c2))
* **Tests:** Imports cantines: clean & ajout de tests 'model' (post-Validata) ([#5850](https://github.com/betagouv/ma-cantine/issues/5850)) ([6c1b433](https://github.com/betagouv/ma-cantine/commit/6c1b433d22941bf11dabdfae62410a8490785815))


### Documentation

* **README:** ajout de Crisp dans les outils ([#5859](https://github.com/betagouv/ma-cantine/issues/5859)) ([9f1173a](https://github.com/betagouv/ma-cantine/commit/9f1173a0003a9c7d4a47cf0687cd823ecdeac924))
* **README:** on ne se sert plus d'ELK (Elastic & Kibana) ([#5858](https://github.com/betagouv/ma-cantine/issues/5858)) ([ac001ac](https://github.com/betagouv/ma-cantine/commit/ac001ac5eef99b61ba1487b8bf7f6e55a0e57810))

## [2025.36.1](https://github.com/betagouv/ma-cantine/compare/v2025.36.0...v2025.36.1) (2025-11-03)


### Améliorations

* **Imports:** Cantines: enlève les champs city_insee_code & postal_code ([#5833](https://github.com/betagouv/ma-cantine/issues/5833)) ([008db4c](https://github.com/betagouv/ma-cantine/commit/008db4ce6fb16a58290b24e08d4435854273787f))


### Technique

* **Admin:** ne plus faire d'imports relatifs (utils, softdeletionadmin) ([#5836](https://github.com/betagouv/ma-cantine/issues/5836)) ([ca7ee60](https://github.com/betagouv/ma-cantine/commit/ca7ee60baab46fd5a7146c28aaab58976016fe85))
* **deps-dev:** ajout des mises à jour manquantes de dependabot ([#5844](https://github.com/betagouv/ma-cantine/issues/5844)) ([05e0611](https://github.com/betagouv/ma-cantine/commit/05e06114b8a90124f08c5c13edb88c3990823801))
* **deps-dev:** bump @rushstack/eslint-patch in /2024-frontend ([b62aa60](https://github.com/betagouv/ma-cantine/commit/b62aa60acb53cab4f5d078005f9167b124a66150))
* **deps-dev:** bump @vitejs/plugin-vue in /2024-frontend ([27f809f](https://github.com/betagouv/ma-cantine/commit/27f809f21490d62476bcdf11e5702126f09d5d6d))
* **deps-dev:** bump eslint from 9.32.0 to 9.39.0 in /2024-frontend ([8a04d23](https://github.com/betagouv/ma-cantine/commit/8a04d23a7aa981d2176a6bee761a86da79f70c14))
* **deps-dev:** bump prettier from 3.5.3 to 3.6.2 in /2024-frontend ([fb9739a](https://github.com/betagouv/ma-cantine/commit/fb9739a380fba5b06dc74e62f453377311802cbb))
* **deps-dev:** bump vite from 6.3.6 to 7.1.12 in /2024-frontend ([422166c](https://github.com/betagouv/ma-cantine/commit/422166c2b04b84d0a099456834ee29e28ea74082))
* **deps:** bump @gouvminint/vue-dsfr in /2024-frontend ([b19c448](https://github.com/betagouv/ma-cantine/commit/b19c448fcdedbc7c9563f60bcb7d904d791982b6))
* **deps:** bump django-vite-plugin from 4.1.0 to 4.1.2 ([cc17d4d](https://github.com/betagouv/ma-cantine/commit/cc17d4d7ae35303fa065788be3657fc8038b4a3c))
* **deps:** bump django-vite-plugin in /2024-frontend ([bd55d57](https://github.com/betagouv/ma-cantine/commit/bd55d5736b0594af6574200fa507186c660e5aec))
* **deps:** bump vue-router from 4.5.1 to 4.6.3 in /2024-frontend ([8934d3d](https://github.com/betagouv/ma-cantine/commit/8934d3d1bd3b67fa63f6986bd5fa35be4b4e5c30))
* **Diagnostic:** basculer les validations dans un fichier dédié ([#5832](https://github.com/betagouv/ma-cantine/issues/5832)) ([caa764c](https://github.com/betagouv/ma-cantine/commit/caa764c2659e910d40b2e759e37ad1be24ab7d0c))
* **Tests:** basculer 'assert_import_failure_created' dans utils ([#5834](https://github.com/betagouv/ma-cantine/issues/5834)) ([51da402](https://github.com/betagouv/ma-cantine/commit/51da4029ba3159045eabf9ca49fb3b1d8323a927))
* **Tests:** ne plus faire d'imports relatifs (utils) ([#5835](https://github.com/betagouv/ma-cantine/issues/5835)) ([7c7be4d](https://github.com/betagouv/ma-cantine/commit/7c7be4d5ed79aed6513ef280bc9ceda32e05fbbc))

## [2025.36.0](https://github.com/betagouv/ma-cantine/compare/v2025.35.0...v2025.36.0) (2025-10-31)


### Nouveautés

* **Tableau de bord:** ajout du menu déroulant "Paramètres" pour chaque ligne ([#5810](https://github.com/betagouv/ma-cantine/issues/5810)) ([94415f3](https://github.com/betagouv/ma-cantine/commit/94415f3a9b4b4492ef99752ede871c5fb10e458b))
* **Tableau de bord:** intégration de la vue tableau sans les actions ([#5808](https://github.com/betagouv/ma-cantine/issues/5808)) ([927bfca](https://github.com/betagouv/ma-cantine/commit/927bfca86521fe80e6b851f4896c0c4e8551681e))


### Améliorations

* **Cantines:** Règles métiers: règles spécifiques aux cantines satellites (siret CC doit appartenir à une cantine) (à la création) ([#5817](https://github.com/betagouv/ma-cantine/issues/5817)) ([c5899af](https://github.com/betagouv/ma-cantine/commit/c5899af4ed87333681a6d42c927d2d2822324406))
* **Cantines:** Règles métiers: règles spécifiques aux cantines satellites (siret CC doit appartenir à une centrale) (à la création)  ([#5800](https://github.com/betagouv/ma-cantine/issues/5800)) ([4ab63d2](https://github.com/betagouv/ma-cantine/commit/4ab63d2141160e42f12b5554bd074529eb4097c5))
* **Cantines:** Règles métiers: rendre le champ 'nombre de satellites' obligatoire si CC ([#5793](https://github.com/betagouv/ma-cantine/issues/5793)) ([edef7ec](https://github.com/betagouv/ma-cantine/commit/edef7ec5f8a792b82e11fcf298cd78501aad939e))
* **Imports:** Cantines: ajout du champ nombre_satellites (nécessaire pour les CC) ([#5803](https://github.com/betagouv/ma-cantine/issues/5803)) ([57f2825](https://github.com/betagouv/ma-cantine/commit/57f28255ec3333818d4346085b4b138739d54cd1))
* **Tableau de bord:** ré-organisation du code ([#5807](https://github.com/betagouv/ma-cantine/issues/5807)) ([c1561db](https://github.com/betagouv/ma-cantine/commit/c1561db2965716bcbaec9d49c29896782f3f8ce2))


### Corrections (bugs, typos...)

* **Imports:** pointer vers la bonne URL du schéma suite au merge de [#5803](https://github.com/betagouv/ma-cantine/issues/5803) ([3751d0f](https://github.com/betagouv/ma-cantine/commit/3751d0f5a86f634306a2830c9328ad29595c0d46))


### Technique

* **pre-commit:** ignorer les fichiers de tests avec encodage complexes (utf-16, windows) ([#5816](https://github.com/betagouv/ma-cantine/issues/5816)) ([524f8fd](https://github.com/betagouv/ma-cantine/commit/524f8fd1852f7e4cd85df9c9191e2ef2a8b78aae))
* **PRs:** auto-assign même sur les PR en draft ([#5815](https://github.com/betagouv/ma-cantine/issues/5815)) ([728e241](https://github.com/betagouv/ma-cantine/commit/728e24146d210abcbe03e2c1d53d0781f719e089))
* **PRs:** basculer la GA auto-reviewer sur ubuntu-slim ([#5813](https://github.com/betagouv/ma-cantine/issues/5813)) ([fdba8c3](https://github.com/betagouv/ma-cantine/commit/fdba8c3ed9d28115ddfbfa5f217a56e8e7a6be1a))
* **release-please:** basculer sur ubuntu-slim ([#5812](https://github.com/betagouv/ma-cantine/issues/5812)) ([18c26fb](https://github.com/betagouv/ma-cantine/commit/18c26fb8437efe86f717d530ba418b7224dd6104))

## [2025.35.0](https://github.com/betagouv/ma-cantine/compare/v2025.34.1...v2025.35.0) (2025-10-29)


### Nouveautés

* **Tableau de bord:** création de la page vue3 (cachée aux utilisateurs) ([#5784](https://github.com/betagouv/ma-cantine/issues/5784)) ([c4dfd58](https://github.com/betagouv/ma-cantine/commit/c4dfd58ed080032a98a161d87e81dce9e4afcaa3))
* **Tableau de bord:** intégration de la vue pour un utilisateur sans cantine ([#5785](https://github.com/betagouv/ma-cantine/issues/5785)) ([e1c7498](https://github.com/betagouv/ma-cantine/commit/e1c74986ae52de149f762e8c0fb516d9430ea026))


### Améliorations

* **Cantines:** Règles métiers: le SIRET doit être unique (à la création) ([#5797](https://github.com/betagouv/ma-cantine/issues/5797)) ([72ce192](https://github.com/betagouv/ma-cantine/commit/72ce1921fd37fdcb9b61b1379762310e06fefc0e))
* **Cantines:** Règles métiers: nombre de repas annuels &gt; nombre de repas quotidien ([#5796](https://github.com/betagouv/ma-cantine/issues/5796)) ([bb2df2e](https://github.com/betagouv/ma-cantine/commit/bb2df2e7aa25dfeb6d9b5fcecb20668e383690af))
* **Cantines:** Règles métiers: règles spécifiques aux cantines satellites (siret CC doit être différent de siret SAT) (à la création) ([#5801](https://github.com/betagouv/ma-cantine/issues/5801)) ([d8b3281](https://github.com/betagouv/ma-cantine/commit/d8b328156a634e0d7046565580f209950c0b30de))
* **Cantines:** Règles métiers: règles spécifiques aux cantines satellites (siret CC obligatoire) (à la création) ([#5794](https://github.com/betagouv/ma-cantine/issues/5794)) ([714cc75](https://github.com/betagouv/ma-cantine/commit/714cc751cb5a4c8aaa96a6dc1ae444e942f29f6e))


### Corrections (bugs, typos...)

* **Tableau de bord:** correctifs du recettage lot 1 ([#5799](https://github.com/betagouv/ma-cantine/issues/5799)) ([7a3440d](https://github.com/betagouv/ma-cantine/commit/7a3440d0c4d4998afd808138b4f188d90587b99b))


### Technique

* **Imports:** petit ménage suite à l'ajout des règles métiers récentes ([#5802](https://github.com/betagouv/ma-cantine/issues/5802)) ([d928df3](https://github.com/betagouv/ma-cantine/commit/d928df31e37ccfba1599b7bd7caf5b61d113fa12))
* **Linting:** ajout de ruff (pour remplacer flake8, black & isort) ([#5806](https://github.com/betagouv/ma-cantine/issues/5806)) ([ea56ee7](https://github.com/betagouv/ma-cantine/commit/ea56ee76e33be4289671a4a4adddbf235a539019))
* **pre-commit:** mise à jour des versions (avant ruff) ([#5805](https://github.com/betagouv/ma-cantine/issues/5805)) ([abca0e6](https://github.com/betagouv/ma-cantine/commit/abca0e65a1cfbf818b89bdd09cf3cbcdca3ab08e))
* **release-please:** maj de la config à la v4 (depuis la v3) ([#5804](https://github.com/betagouv/ma-cantine/issues/5804)) ([bdf0c69](https://github.com/betagouv/ma-cantine/commit/bdf0c699b043c37f76b2c762d6aa3a8d33188fdc))

## [2025.34.1](https://github.com/betagouv/ma-cantine/compare/v2025.34.0...v2025.34.1) (2025-10-21)


### Améliorations

* **Cantines:** Imports: autorise le type "nombre" et "texte" pour les valeurs de siret ([#5783](https://github.com/betagouv/ma-cantine/issues/5783)) ([c329cdb](https://github.com/betagouv/ma-cantine/commit/c329cdbc7439ecca8db915aee49ad9a66d52d33e))
* **Cantines:** Règles métiers: rendre le champ siret (ou siren) obligatoire ([#5789](https://github.com/betagouv/ma-cantine/issues/5789)) ([fa6bc7d](https://github.com/betagouv/ma-cantine/commit/fa6bc7da0fdb18f127f48ba1e53b652c585918b2))
* **Cantines:** Règles métiers: rendre le champ siret obligatoire si cuisine centrale ([#5792](https://github.com/betagouv/ma-cantine/issues/5792)) ([45b94c9](https://github.com/betagouv/ma-cantine/commit/45b94c98c9c3cb85c42e44b1761df25b85f30d84))
* **Contact:** ajout de champs au formulaire de contact et suppression bandeau email ([#5786](https://github.com/betagouv/ma-cantine/issues/5786)) ([5897dad](https://github.com/betagouv/ma-cantine/commit/5897dad61c1e4d8ff2e908e9c986e3b5b8420312))
* **Imports:** améliore le tracking pour différencier les fichiers csv des excels ([#5782](https://github.com/betagouv/ma-cantine/issues/5782)) ([8c0ea8e](https://github.com/betagouv/ma-cantine/commit/8c0ea8ef1f52062689f708eb7c49e6449a46765a))


### Technique

* **Cantines:** Règles métiers: autoriser les nombres pour les champs siret & siren ([#5790](https://github.com/betagouv/ma-cantine/issues/5790)) ([ceb8d06](https://github.com/betagouv/ma-cantine/commit/ceb8d060f7bbba083fddb3c2d49aad88cfccd25d))
* **deps-dev:** bump @rushstack/eslint-patch in /2024-frontend ([2e7e3f4](https://github.com/betagouv/ma-cantine/commit/2e7e3f481bb552f0a4652365a8e5cc86bc9fa19d))
* **deps:** bump vue from 3.5.20 to 3.5.22 in /2024-frontend ([21a8ebe](https://github.com/betagouv/ma-cantine/commit/21a8ebe6b06296b7dba2a7f40476e5dff90ffeb4))
* **deps:** bump vue-i18n from 11.1.10 to 11.1.12 in /2024-frontend ([2cc5c25](https://github.com/betagouv/ma-cantine/commit/2cc5c256844325d38de307ae12f8661e1d8cd6cc))

## [2025.34.0](https://github.com/betagouv/ma-cantine/compare/v2025.33.2...v2025.34.0) (2025-10-17)


### Nouveautés

* **Imports cantines:** autorise l'import de fichiers au format Excel (.xlsx) ([#5755](https://github.com/betagouv/ma-cantine/issues/5755)) ([29ea842](https://github.com/betagouv/ma-cantine/commit/29ea8426576e375f62d548bd486d2d5b5d183acb))


### Améliorations

* **Bilans:** Imports: rend obligatoires la colonne 'modèle économique' ([#5778](https://github.com/betagouv/ma-cantine/issues/5778)) ([fd6415a](https://github.com/betagouv/ma-cantine/commit/fd6415aea343f48d8cd518727de216a18034442d))
* **Cantines:** Imports: rend obligatoires les colonnes 'modèle économique' (tout le monde) et 'source des données' (admin) ([#5776](https://github.com/betagouv/ma-cantine/issues/5776)) ([5e76244](https://github.com/betagouv/ma-cantine/commit/5e76244ff96c4fbe2fa17a4853fe7602b567d62a))
* **Cantines:** Règles métiers: au moment du save, vérifier les règles déjà présentes sur le modèle au moment (nom, siret, siren, choices...) ([#5770](https://github.com/betagouv/ma-cantine/issues/5770)) ([79657e4](https://github.com/betagouv/ma-cantine/commit/79657e42d9b3c58b9e57320a7e182eeb82877726))
* **Cantines:** Règles métiers: rendre les champs daily_meal_count & yearly_meal_count obligatoires ([#5773](https://github.com/betagouv/ma-cantine/issues/5773)) ([4bd8f19](https://github.com/betagouv/ma-cantine/commit/4bd8f19a6cc3069b3345621586a69a4af5191ea4))
* **Cantines:** Règles métiers: rendre les champs management_type, production_type & economic_model obligatoires ([#5772](https://github.com/betagouv/ma-cantine/issues/5772)) ([c3564a4](https://github.com/betagouv/ma-cantine/commit/c3564a4741a122c64088b0e74d74c7ba6776ca7c))
* **Statistiques:** Ajout du lien vers le dashboard Metabase 'stats publique' dans le footer ([#5771](https://github.com/betagouv/ma-cantine/issues/5771)) ([6f1c9e6](https://github.com/betagouv/ma-cantine/commit/6f1c9e6d12ad2b67a5f1dd62476634a808da8689))


### Corrections (bugs, typos...)

* **Cantines:** Règles métiers: répare les tests (atomicité) ([#5779](https://github.com/betagouv/ma-cantine/issues/5779)) ([7edfe74](https://github.com/betagouv/ma-cantine/commit/7edfe74e145656d1adc1c1135086bca55446c566))
* **Ministère:** changement du nom du ministère et de la marianne ([#5775](https://github.com/betagouv/ma-cantine/issues/5775)) ([a023706](https://github.com/betagouv/ma-cantine/commit/a0237065f9abaa6aa097b9592892da271c78b4a7))
* **Restaurants satelllites:** mise à jour des terminologie oubliées ([#5777](https://github.com/betagouv/ma-cantine/issues/5777)) ([8a01ef9](https://github.com/betagouv/ma-cantine/commit/8a01ef93f1155abae7b3396bc2ca8be595845263))


### Technique

* **Cantines:** Metabase: utiliser source au lieu de SerializerMethodField ([#5766](https://github.com/betagouv/ma-cantine/issues/5766)) ([be9148b](https://github.com/betagouv/ma-cantine/commit/be9148b9b4c91573c3aa23a035d9c7167de8df98))
* **Cantines:** Règles métiers: cleaner les tests avant les modifs ([#5768](https://github.com/betagouv/ma-cantine/issues/5768)) ([baa6f15](https://github.com/betagouv/ma-cantine/commit/baa6f15284f08c1c574da04bac7f8be35a8dce24))
* **deps:** bump django from 5.1.10 to 5.1.13 ([#5740](https://github.com/betagouv/ma-cantine/issues/5740)) ([7c513f4](https://github.com/betagouv/ma-cantine/commit/7c513f434bbaef0375733c9f261fdfa48e479517))
* **Statistiques:** enlever le lien vers 'Indicateurs clés' dans le header ([#5774](https://github.com/betagouv/ma-cantine/issues/5774)) ([e77bc66](https://github.com/betagouv/ma-cantine/commit/e77bc66c6fa340d68a1fa42ba6f6e2e57bc29960))
* **Tests:** paramètre pour pouvoir ignorer les tests nécessitant internet ([#5780](https://github.com/betagouv/ma-cantine/issues/5780)) ([fc443dd](https://github.com/betagouv/ma-cantine/commit/fc443ddf3df9be3b85b2a79187798b113ab9599e))

## [2025.33.2](https://github.com/betagouv/ma-cantine/compare/v2025.33.1...v2025.33.2) (2025-10-13)


### Améliorations

* **Homogénéisation terminologie:** homogénéisation du terme "Cuisine centrale" ([#5722](https://github.com/betagouv/ma-cantine/issues/5722)) ([b93c43d](https://github.com/betagouv/ma-cantine/commit/b93c43d45704de1f217ae54c37916ad0aa520791))
* **Homogénéisation terminologie:** homogénéisation du terme "Restaurant avec cuisine sur place" ([#5762](https://github.com/betagouv/ma-cantine/issues/5762)) ([2039878](https://github.com/betagouv/ma-cantine/commit/2039878885d75aee9e84dd9440292ba6b2ff3301))
* **Homogénéisation terminologie:** homogénéisation du terme "Restaurant satellite" ([#5719](https://github.com/betagouv/ma-cantine/issues/5719)) ([b60ae55](https://github.com/betagouv/ma-cantine/commit/b60ae5517c6bf65534997321dd16163f27979dbe))
* **Imports:** utilise Validata pour vérifier le fichier et son format ([#5742](https://github.com/betagouv/ma-cantine/issues/5742)) ([60df3c0](https://github.com/betagouv/ma-cantine/commit/60df3c086152f2acb79c915d75a637ce8a5ae705))
* **Modèle économique:** homogénéisation de la terminologie affichée à l'utilisateur ([#5759](https://github.com/betagouv/ma-cantine/issues/5759)) ([7405025](https://github.com/betagouv/ma-cantine/commit/740502520a11f161c7e50abfd3d6ae303a2bf566))
* **Modèle économique:** mise à jour de la terminologie dans le backend ([#5764](https://github.com/betagouv/ma-cantine/issues/5764)) ([6737cae](https://github.com/betagouv/ma-cantine/commit/6737caee7c9acb046b747859d670861b17edefcf))


### Corrections (bugs, typos...)

* **Terminologies:** divers correctifs d'homogénéisation ([#5760](https://github.com/betagouv/ma-cantine/issues/5760)) ([9c1c490](https://github.com/betagouv/ma-cantine/commit/9c1c490e2b50bcf9ed359e5da94aa2253100f466))
* **Url:** encode les urls pour ne plus avoir de "page non trouvée" pour les cantines avec des caractères spéciaux ([#5765](https://github.com/betagouv/ma-cantine/issues/5765)) ([ce499d6](https://github.com/betagouv/ma-cantine/commit/ce499d67133c614a28a88e16a786fa8182676c29))


### Technique

* **Cantines:** Script pour créer les quelques cantines satellites hard-supprimées qui apparraissent dans les TD [1TD1Site] ([#5751](https://github.com/betagouv/ma-cantine/issues/5751)) ([9e77e8a](https://github.com/betagouv/ma-cantine/commit/9e77e8ab20997494e34238809c03fc309e98cee0))
* **Diagnostics:** 2 TD de 2022 étaient filtrées dans l'export open data. Les filtrer partout (chaîne de traitement) ([#5744](https://github.com/betagouv/ma-cantine/issues/5744)) ([11a33e0](https://github.com/betagouv/ma-cantine/commit/11a33e08ffc3a1f32481dda6975d6b1037d3daae))
* **Management Commands:** renommer pour clarifier (prefix avec le nom du modèle concerné) ([#5750](https://github.com/betagouv/ma-cantine/issues/5750)) ([630fdac](https://github.com/betagouv/ma-cantine/commit/630fdac51233a6a3d106ca380d166b9e3feb4a52))
* **Metabase:** Cantines: ordonner par date de création ([#5748](https://github.com/betagouv/ma-cantine/issues/5748)) ([88721ae](https://github.com/betagouv/ma-cantine/commit/88721ae0705d41db8b91f6eacf8ac8ba58827154))
* **Open Data:** Cantines: ordonner l'export par date de création ([#5745](https://github.com/betagouv/ma-cantine/issues/5745)) ([069d0aa](https://github.com/betagouv/ma-cantine/commit/069d0aa6135c88e5096bfe2f443cf84a5ac55450))
* **Teledeclaration:** indiquer la version dans un fichier de config dédié ([#5717](https://github.com/betagouv/ma-cantine/issues/5717)) ([d73d926](https://github.com/betagouv/ma-cantine/commit/d73d926d1c37bac96fc30b501b8ea2494355883a))

## [2025.33.1](https://github.com/betagouv/ma-cantine/compare/v2025.33.0...v2025.33.1) (2025-10-06)


### Corrections (bugs, typos...)

* **Celery:** ajouter les paramètres manquant pour les exports ([#5746](https://github.com/betagouv/ma-cantine/issues/5746)) ([b1e16e0](https://github.com/betagouv/ma-cantine/commit/b1e16e0c7b26f2ddbfb45a0e7f9cef1ac18c25c8))


### Technique

* **Diagnostic:** migrer les views Open Data & Metabase [1TD1Site] ([#5743](https://github.com/betagouv/ma-cantine/issues/5743)) ([f589b86](https://github.com/betagouv/ma-cantine/commit/f589b8627077a4587321cb75f2715d6a30f38154))
* **Metabase:** extraire les données à partir de la table Diagnostic au lieu de Teledeclaration [1TD1Site] ([#5676](https://github.com/betagouv/ma-cantine/issues/5676)) ([97b3156](https://github.com/betagouv/ma-cantine/commit/97b315606e9e3d2f920985dd27174b4b091aa0dd))

## [2025.33.0](https://github.com/betagouv/ma-cantine/compare/v2025.32.1...v2025.33.0) (2025-10-02)


### Nouveautés

* **Gérer mes satellites:** migration de la page en vue3 ([#5713](https://github.com/betagouv/ma-cantine/issues/5713)) ([b1dca8c](https://github.com/betagouv/ma-cantine/commit/b1dca8cda08022929e30a9bb12c59b33433a2916))
* **Gérer mes satellites:** remplace l'url de la page pour la nouvelle ([#5714](https://github.com/betagouv/ma-cantine/issues/5714)) ([e5b2d76](https://github.com/betagouv/ma-cantine/commit/e5b2d76291be90bd2f54380d36fec3ffc23912be))
* **Gestion cantine:** création d'une page pour voir les informations enregistrées de mon établissement ([#5702](https://github.com/betagouv/ma-cantine/issues/5702)) ([e57ea95](https://github.com/betagouv/ma-cantine/commit/e57ea950c59afd4b42e7e3ae1bc56b7bc3142d6a))


### Améliorations

* **Gérer mes satellites:** ajout du lien vers la page d'import des cantines ([#5741](https://github.com/betagouv/ma-cantine/issues/5741)) ([49d2558](https://github.com/betagouv/ma-cantine/commit/49d2558a07c506b219768873c34305016ebd4ffa))


### Corrections (bugs, typos...)

* **Diagnostics:** script pour ajouter le canteen_id manquant dans les premières versions de TD (avant v4, 2020-2021) ([#5711](https://github.com/betagouv/ma-cantine/issues/5711)) ([c64731d](https://github.com/betagouv/ma-cantine/commit/c64731d64d35fd101e3759558a5a86e5ecdfa1ff))
* **Progression:** corrige l'affichage des cantines satellites dans la prévisualisation ([#5718](https://github.com/betagouv/ma-cantine/issues/5718)) ([f8aec50](https://github.com/betagouv/ma-cantine/commit/f8aec50837c3996292e8c3719eed308b486e321d))


### Documentation

* **Teledeclaration:** Fichier dédié pour expliquer les différentes versions au cours des années ([#5673](https://github.com/betagouv/ma-cantine/issues/5673)) ([ba6809a](https://github.com/betagouv/ma-cantine/commit/ba6809ace67a0b38054584873c0ed90fc4eef49b))


### Technique

* **Admin:** Cantines: accélérer le chargement de la page (section dédiée aux gestionnaires) ([#5739](https://github.com/betagouv/ma-cantine/issues/5739)) ([8b8661e](https://github.com/betagouv/ma-cantine/commit/8b8661e7df9495e3ffe86e1d4c0f77f5693a7cdc))
* **Admin:** Utilisateurs: répare et améliore la section dédiée aux cantines gérées ([#5738](https://github.com/betagouv/ma-cantine/issues/5738)) ([556adc5](https://github.com/betagouv/ma-cantine/commit/556adc55991b2448d173bc623fe92f887e0fcc8f))
* **API Recherche Entreprise:** ajout d'un paramètre Matomo pour leur suivi ([#5710](https://github.com/betagouv/ma-cantine/issues/5710)) ([9ed3a20](https://github.com/betagouv/ma-cantine/commit/9ed3a20f74cb65377b5d93ee1036b48035cc3759))
* **Open Data:** indiquer explicitement les identifiants des jeux de données ([#5709](https://github.com/betagouv/ma-cantine/issues/5709)) ([cb31a52](https://github.com/betagouv/ma-cantine/commit/cb31a524ec47b7dcffa73cb8d97671527cd42a40))

## [2025.32.1](https://github.com/betagouv/ma-cantine/compare/v2025.32.0...v2025.32.1) (2025-09-23)


### Améliorations

* **Diagnostic:** nouveau champ pour stocker la valeur annuelle totale des achats egalim hors bio (aggrégées si TD détaillée) [1TD1Site] ([#5677](https://github.com/betagouv/ma-cantine/issues/5677)) ([79acdb9](https://github.com/betagouv/ma-cantine/commit/79acdb96609c81b373b1d94c6e7054d2843a8b80))
* **Diagnostics:** API : une fois le diagnostic télédéclaré, le mettre en lecture-seule [1TD1Site] ([#5707](https://github.com/betagouv/ma-cantine/issues/5707)) ([f91efde](https://github.com/betagouv/ma-cantine/commit/f91efde26d3d5af885aac803437edfa999bd256c))
* **Diagnostics:** Imports : une fois le diagnostic télédéclaré, le mettre en lecture-seule [1TD1Site] ([#5706](https://github.com/betagouv/ma-cantine/issues/5706)) ([98e29d6](https://github.com/betagouv/ma-cantine/commit/98e29d61c32f3dcdaa16cd1f247e369d2caefc6a))


### Corrections (bugs, typos...)

* **Admin:** permet de supprimer en rapidemment les cantines d'un gestionnaire ([#5701](https://github.com/betagouv/ma-cantine/issues/5701)) ([c2f8900](https://github.com/betagouv/ma-cantine/commit/c2f89008ea449d7a01b63f3c225531535fdaef3c))
* **Cantines:** Commande pour remplir le champ declaration_donnees_YEAR: prendre en compte les cantines supprimées ([#5674](https://github.com/betagouv/ma-cantine/issues/5674)) ([a8d4bc9](https://github.com/betagouv/ma-cantine/commit/a8d4bc900353a95fb643ad407a85006bd3f159fd))


### Technique

* **Admin:** permettre de chercher par ID les cantines, diagnostics & users ([#5704](https://github.com/betagouv/ma-cantine/issues/5704)) ([5e1f1e2](https://github.com/betagouv/ma-cantine/commit/5e1f1e204136e0a851097298e70f939f862b3ad3))
* **Cantines:** helper method pour réinitialiser les données geo (et permettre de relancer le geo bot) ([#5695](https://github.com/betagouv/ma-cantine/issues/5695)) ([11d1cb6](https://github.com/betagouv/ma-cantine/commit/11d1cb65e1f1453e86d4b307245a48402f6d070d))
* **Open Data:** Cantines : bouger la requête dans une ViewSet dédié pour homogénéiser avec les autres exports ([#5697](https://github.com/betagouv/ma-cantine/issues/5697)) ([ae65f1e](https://github.com/betagouv/ma-cantine/commit/ae65f1efcdd8d3e8007146638fd4f3fd1c3d7467))
* **Open Data:** clarifier la commande export_dataset ([#5699](https://github.com/betagouv/ma-cantine/issues/5699)) ([ca7a127](https://github.com/betagouv/ma-cantine/commit/ca7a127348434a63b4d180bcd306ed7c18a6da58))
* **Open Data:** lancer l'export le weekend et après le geo bot ([#5703](https://github.com/betagouv/ma-cantine/issues/5703)) ([7661074](https://github.com/betagouv/ma-cantine/commit/7661074cdf7287437c7875cb50ad79c74dc5310a))

## [2025.32.0](https://github.com/betagouv/ma-cantine/compare/v2025.31.0...v2025.32.0) (2025-09-12)


### Nouveautés

* **Création cantine:** redirige la cantine centrale vers la page de gestion des satellites après sa création ([#5687](https://github.com/betagouv/ma-cantine/issues/5687)) ([2d5d17b](https://github.com/betagouv/ma-cantine/commit/2d5d17ba3485bf19133eb18358aa05ebd77e1337))
* **Création satellite:** ajout du formulaire ([#5685](https://github.com/betagouv/ma-cantine/issues/5685)) ([d1614c4](https://github.com/betagouv/ma-cantine/commit/d1614c4739fefa9328821c567e6b34e14873e28c))
* **Création satellites:** nouvelle page vue3 ([#5684](https://github.com/betagouv/ma-cantine/issues/5684)) ([c37eea0](https://github.com/betagouv/ma-cantine/commit/c37eea0f89981382959d216aeab50202547fd33a))
* **Création satellite:** suppression de l'ancien formulaire ([#5689](https://github.com/betagouv/ma-cantine/issues/5689)) ([fe6f4a9](https://github.com/betagouv/ma-cantine/commit/fe6f4a9f62f06a077949efe5b6cf078e2c0d7ff4))
* **Modification cantine:** vérifie les champs au pré-remplissage ([#5694](https://github.com/betagouv/ma-cantine/issues/5694)) ([8d2cb27](https://github.com/betagouv/ma-cantine/commit/8d2cb2708858a4a19114823a02b4540186dc60a8))


### Améliorations

* **Diagnostic:** nouveau champ pour stocker l'ID historique de la TD [1TD1site] ([#5686](https://github.com/betagouv/ma-cantine/issues/5686)) ([677a5d3](https://github.com/betagouv/ma-cantine/commit/677a5d3c646e2f9d984b338f508b65e998a15861))
* **Noms des pages:** organise la structure des urls des pages d'une cantine ([#5682](https://github.com/betagouv/ma-cantine/issues/5682)) ([d9d8ae6](https://github.com/betagouv/ma-cantine/commit/d9d8ae68488473e92e3698b7e32a34a05bbfbbd4))
* **Open Data:** nouvelle colonne teledeclaration_id ([#5691](https://github.com/betagouv/ma-cantine/issues/5691)) ([bee6bec](https://github.com/betagouv/ma-cantine/commit/bee6bec12e7140144bac2b3f033cdc47fec8d191))
* **Open Data:** ordonner les exports par date de télédéclaration ([#5690](https://github.com/betagouv/ma-cantine/issues/5690)) ([1f61ece](https://github.com/betagouv/ma-cantine/commit/1f61eced3ce8e16e847eb8599a926d82120d38af))


### Corrections (bugs, typos...)

* **Cantines:** corrige les urls de redirection lors de la création d'une cantine ([#5693](https://github.com/betagouv/ma-cantine/issues/5693)) ([209cdd0](https://github.com/betagouv/ma-cantine/commit/209cdd00f9e5917ddd7fb44139359b73a946e541))
* **Création de cantine:** correction bug d'affichage du sélecteur de la cantine centrale ([#5692](https://github.com/betagouv/ma-cantine/issues/5692)) ([ea2e8af](https://github.com/betagouv/ma-cantine/commit/ea2e8af0de1ed2eb69c877a4cda9c7821358c82f))


### Technique

* **API Stats:** calculer les statistiques sur le modèle Diagnostic au lieu de Teledeclaration [1TD1Site] ([#5643](https://github.com/betagouv/ma-cantine/issues/5643)) ([098439b](https://github.com/betagouv/ma-cantine/commit/098439b8d39ca6460eb74b37ac92e42ac83c5cc4))
* **Open Data:** extraire les données à partir de la table Diagnostic au lieu de Teledeclaration [1TD1Site] ([#5667](https://github.com/betagouv/ma-cantine/issues/5667)) ([47bb432](https://github.com/betagouv/ma-cantine/commit/47bb4321031bb3873ffbd9287597898278dcbc09))

## [2025.31.0](https://github.com/betagouv/ma-cantine/compare/v2025.30.0...v2025.31.0) (2025-09-11)


### Nouveautés

* **Création de cantine:** ajout du champ "nombre de repas par jour" pour les cuisines centrales ([#5662](https://github.com/betagouv/ma-cantine/issues/5662)) ([e835eda](https://github.com/betagouv/ma-cantine/commit/e835eda51c8e01cdcb997ae207ff29da4a580988))
* **Création de cantine:** ajoute une description dans le sélecteur de mode de production pour les cuisines centrales ([#5664](https://github.com/betagouv/ma-cantine/issues/5664)) ([621fc02](https://github.com/betagouv/ma-cantine/commit/621fc0218381bc99b6ce0dd8d3073a2e2811b27a))
* **Création de cantine:** ajoute une limite de 3 secteurs maximum ([#5668](https://github.com/betagouv/ma-cantine/issues/5668)) ([74cbb82](https://github.com/betagouv/ma-cantine/commit/74cbb82a48f62b099361205e03ed3a39b669c82f))
* **Création de cantine:** le champ SIRET du livreur devient un sélecteur ([#5650](https://github.com/betagouv/ma-cantine/issues/5650)) ([2af9ef5](https://github.com/betagouv/ma-cantine/commit/2af9ef5102c7d043500d0c586fdaa03924f4a501))
* **Open Data:** stocker les fichiers csv dans Github ([#5681](https://github.com/betagouv/ma-cantine/issues/5681)) ([64c2ce0](https://github.com/betagouv/ma-cantine/commit/64c2ce0ced6fe8f6d3fab439631f462494c63b16))
* **Télédéclaration:** autorise une cantine centrale à télédéclarer dès que une cantine SAT lui est rattaché ([#5666](https://github.com/betagouv/ma-cantine/issues/5666)) ([edc1b6d](https://github.com/betagouv/ma-cantine/commit/edc1b6dd8fde99ebccde43a43c98e9888ad8cb6e))
* **Télédéclaration:** bloque la télédéclaration pour les cantines sites ayant plus de 3 secteurs ([#5675](https://github.com/betagouv/ma-cantine/issues/5675)) ([8c288e0](https://github.com/betagouv/ma-cantine/commit/8c288e0e80a18d33cb49d2e6c97fea2c65f3d432))


### Améliorations

* **Admin:** Cantines & Achats: changer le comportement du bouton Supprimer (soft delete au lieu de hard delete) ([#5296](https://github.com/betagouv/ma-cantine/issues/5296)) ([d9341bb](https://github.com/betagouv/ma-cantine/commit/d9341bb1b8cfd1ba824b3b0d4d5d881b54b4cae1))
* **Admin:** Cantines: cacher le bouton Supprimer ([#5683](https://github.com/betagouv/ma-cantine/issues/5683)) ([9d3d311](https://github.com/betagouv/ma-cantine/commit/9d3d3115e5a91debb705d5c745fe33d6a5f3746f))
* **Diagnostic:** nouveau champ pour stocker la version au moment de la TD [1TD1site] ([#5672](https://github.com/betagouv/ma-cantine/issues/5672)) ([5d95bb0](https://github.com/betagouv/ma-cantine/commit/5d95bb010bfbd20ebb68bcc50d2ecb2c3e5b17e4))
* **Diagnostic:** nouveau champ pour stocker le déclarant au moment de la TD [1TD1site] ([#5670](https://github.com/betagouv/ma-cantine/issues/5670)) ([6c3f600](https://github.com/betagouv/ma-cantine/commit/6c3f600837e476cac0cb322489bbe6334e1f6d02))


### Corrections (bugs, typos...)

* **Diagnostic:** si une cantine est supprimée, ne plus supprimer ses bilans [1TD1Site] ([#5671](https://github.com/betagouv/ma-cantine/issues/5671)) ([03addc3](https://github.com/betagouv/ma-cantine/commit/03addc31f47a8616c2210e4b8d4cae4ec861d2e1))
* **Teledeclaration:** petit fix sur le filtre des valeurs aberrantes [1TD1Site] ([#5663](https://github.com/betagouv/ma-cantine/issues/5663)) ([121f65c](https://github.com/betagouv/ma-cantine/commit/121f65c02c6096151164974f3f9e83d660937bbf))


### Technique

* **deps:** corrige la différence de version de vite ([#5680](https://github.com/betagouv/ma-cantine/issues/5680)) ([18c1b04](https://github.com/betagouv/ma-cantine/commit/18c1b04c151c6d8c176e8b65327dc3a4f976ee73))
* **Diagnostic:** filtre cantine avec siret ou siren_unite_legale: utiliser canteen_snapshot [1TD1Site] ([#5669](https://github.com/betagouv/ma-cantine/issues/5669)) ([521d548](https://github.com/betagouv/ma-cantine/commit/521d54865a276b3b43a4a17fc47e44b95094ffd2))

## [2025.30.0](https://github.com/betagouv/ma-cantine/compare/v2025.29.0...v2025.30.0) (2025-09-04)


### Nouveautés

* **Observatoire:** ajout du lien pour comprendre le calcul des chiffres ([#5660](https://github.com/betagouv/ma-cantine/issues/5660)) ([76f6457](https://github.com/betagouv/ma-cantine/commit/76f64574b94bbd251f23e9211cda6abe6f067f07))


### Corrections (bugs, typos...)

* **API Stats:** Corrige les taux de viande egalim, viande france & aquaculture egalim (pour les diagnostics détaillés) ([#5658](https://github.com/betagouv/ma-cantine/issues/5658)) ([c6c1c89](https://github.com/betagouv/ma-cantine/commit/c6c1c89ce3ac9076d5a684125ff32c2cf01f25a5))


### Technique

* **Diagnostic:** clarifie le queryset valid_td_by_year ([#5656](https://github.com/betagouv/ma-cantine/issues/5656)) ([a54765a](https://github.com/betagouv/ma-cantine/commit/a54765a3ffa2db1bab0e51a4b1955682bc171ee6))
* **Django:** installe ipython + basculer le shell_plus dessus ([#5659](https://github.com/betagouv/ma-cantine/issues/5659)) ([7ce7432](https://github.com/betagouv/ma-cantine/commit/7ce7432ea0f7048c218098e263a1bb26efa38fe7))

## [2025.29.0](https://github.com/betagouv/ma-cantine/compare/v2025.28.1...v2025.29.0) (2025-09-02)


### Nouveautés

* **Création de cantine:** autorise la télédéclaration pour les cantines centrales sans secteur ([#5642](https://github.com/betagouv/ma-cantine/issues/5642)) ([8a7df34](https://github.com/betagouv/ma-cantine/commit/8a7df340d3d57f4c994fe0b6565c2a56ddbb2cae))
* **Creation de cantine:** les secteurs ne sont pas obligatoires pour les cuisines centrales ([#5638](https://github.com/betagouv/ma-cantine/issues/5638)) ([91904d2](https://github.com/betagouv/ma-cantine/commit/91904d27bcc922483893bad1fcc0fe3a75e27358))


### Corrections (bugs, typos...)

* **Creation de cantine:** changement url schemas imports ([#5639](https://github.com/betagouv/ma-cantine/issues/5639)) ([1623c7a](https://github.com/betagouv/ma-cantine/commit/1623c7a2345a10ad0832377fc1f0f1c161ab9474))
* **Observatoire:** corrige l'affichage des filtres sur mobile ([#5652](https://github.com/betagouv/ma-cantine/issues/5652)) ([6145e4b](https://github.com/betagouv/ma-cantine/commit/6145e4b928b7f4400bfb91ee79199f6d9bb024e6))
* **Open Data:** Répare le calcul de la colonne teledeclaration_ratio_egalim_hors_bio ([#5641](https://github.com/betagouv/ma-cantine/issues/5641)) ([2312480](https://github.com/betagouv/ma-cantine/commit/23124803977f8c4310b42a2f37938f38f6867f15))


### Technique

* **deps-dev:** bump eslint from 9.30.0 to 9.32.0 in /2024-frontend ([0b6e3ae](https://github.com/betagouv/ma-cantine/commit/0b6e3aea60820ec12f16bcb526180915589292fc))
* **deps-dev:** bump vite from 6.3.5 to 7.0.6 in /2024-frontend ([998ccd4](https://github.com/betagouv/ma-cantine/commit/998ccd45a31af7e658d8ce8e9bd68d6dabaed5b7))
* **deps:** bump @gouvminint/vue-dsfr in /2024-frontend ([2e60603](https://github.com/betagouv/ma-cantine/commit/2e60603e288d0d17615875328540bcb93bb5c075))
* **deps:** bump @intlify/core-base and vue-i18n in /2024-frontend ([4d850b6](https://github.com/betagouv/ma-cantine/commit/4d850b65ab72d20ae4751aa1d944ed3be87ec9c2))
* **deps:** bump @vueuse/core from 13.3.0 to 13.6.0 in /2024-frontend ([7aab924](https://github.com/betagouv/ma-cantine/commit/7aab92427f88c161cd26a3ee0c565e502720b4f5))
* **deps:** bump cssbeautifier from 1.15.1 to 1.15.4 ([8ca73a4](https://github.com/betagouv/ma-cantine/commit/8ca73a4c1c93b83ce25bc9ca4beff1e7c6d69fc2))
* **deps:** bump django from 5.1.0 to 5.1.10 ([05e790d](https://github.com/betagouv/ma-cantine/commit/05e790d4818f190fca45fd38d922256db8e51a3f))
* **deps:** bump pipdeptree from 2.26.1 to 2.28.0 ([#5566](https://github.com/betagouv/ma-cantine/issues/5566)) ([04edc91](https://github.com/betagouv/ma-cantine/commit/04edc91068651726fcb0a2a10b4ff734d8832595))
* **deps:** bump vue from 3.5.16 to 3.5.18 in /2024-frontend ([422055b](https://github.com/betagouv/ma-cantine/commit/422055b41cf6e20622a6eeb82b8532bc7299d436))
* **deps:** Retour en arrière version incompatible avec django-vite-plugin ([#5649](https://github.com/betagouv/ma-cantine/issues/5649)) ([12a0930](https://github.com/betagouv/ma-cantine/commit/12a093061dff59cc293b85f203074b4af9896ddb))

## [2025.28.1](https://github.com/betagouv/ma-cantine/compare/v2025.28.0...v2025.28.1) (2025-08-29)


### Améliorations

* **Diagnostic:** dans la méthode pour télédéclarer, ajouter le paramètre applicant [1TD1Site] ([#5644](https://github.com/betagouv/ma-cantine/issues/5644)) ([a70035f](https://github.com/betagouv/ma-cantine/commit/a70035f563e47d1f9f3de979aaaca80ab8df17e0))
* **Diagnostic:** dans la méthode pour télédéclarer, vérifier qu'on est en campagne [1TD1Site] ([#5630](https://github.com/betagouv/ma-cantine/issues/5630)) ([8da0c4c](https://github.com/betagouv/ma-cantine/commit/8da0c4ccfc5f01f6fa01601a0fdbb93ac380d77f))
* **Diagnostic:** nouveau champ pour stocker le mode de télédéclaration au moment de la TD [1TD1site] ([#5636](https://github.com/betagouv/ma-cantine/issues/5636)) ([eab404d](https://github.com/betagouv/ma-cantine/commit/eab404d30a64e4c70f4bfe695939dd2a3cf28f87))
* **Diagnostic:** nouveau champ pour stocker un snapshot des satellites au moment de la TD [1TD1site] ([#5623](https://github.com/betagouv/ma-cantine/issues/5623)) ([c4a8b27](https://github.com/betagouv/ma-cantine/commit/c4a8b27a66cf707fadd1b5b71494f412911e9729))
* **Diagnostic:** nouveaux champs pour stocker la valeurs annuelles totales (aggrégées si TD détaillée) [1TD1Site] ([#5625](https://github.com/betagouv/ma-cantine/issues/5625)) ([801f895](https://github.com/betagouv/ma-cantine/commit/801f8950d38ff19abbba05335bcc428ca7b99d52))
* **Diagnostic:** nouvelle méthode pour annuler une télédéclaration [1TD1Site] ([#5631](https://github.com/betagouv/ma-cantine/issues/5631)) ([3769602](https://github.com/betagouv/ma-cantine/commit/3769602897550d06c59e9c2391b094d3ed42c7a7))
* **Diagnostic:** nouvelle méthode pour télédéclarer (modifie le status, date, snapshots) [1TD1Site] ([#5618](https://github.com/betagouv/ma-cantine/issues/5618)) ([fadc8ce](https://github.com/betagouv/ma-cantine/commit/fadc8ce5a614fbbc5df867258b3bf3fa00a65792))


### Corrections (bugs, typos...)

* **Création cantine:** changement de wording ([#5632](https://github.com/betagouv/ma-cantine/issues/5632)) ([132358d](https://github.com/betagouv/ma-cantine/commit/132358da66edb72b0156f646cd80fa5f80964825))
* **Création de cantine:** clarifie le sélecteur multiple des secteurs ([#5624](https://github.com/betagouv/ma-cantine/issues/5624)) ([c982cfb](https://github.com/betagouv/ma-cantine/commit/c982cfbf4209c5918f0a5a0b86b53635ecfcbaed))
* **Création de cantine:** empêche un livreur de repas de s'enregistrer via SIREN ([#5628](https://github.com/betagouv/ma-cantine/issues/5628)) ([6b18cd8](https://github.com/betagouv/ma-cantine/commit/6b18cd890a7f0b997b86e313718495f844552bd2))
* **Création de cantine:** ré-organisation du formulaire ([#5626](https://github.com/betagouv/ma-cantine/issues/5626)) ([9de8751](https://github.com/betagouv/ma-cantine/commit/9de8751fce115822f29df99123ebe11ede8a377e))
* **Diagnostic:** autoriser seulement les bilans de l'année correspondant à la campagne de télédéclarer [1TD1site] ([#5637](https://github.com/betagouv/ma-cantine/issues/5637)) ([e00d719](https://github.com/betagouv/ma-cantine/commit/e00d71902d9f5d53ffe63f14e842b4b158a77dc3))
* **Diagnostic:** corrige la migration des valeurs des nouveaux champs qui stockent les valeurs annuelles totales ([#5640](https://github.com/betagouv/ma-cantine/issues/5640)) ([811fe11](https://github.com/betagouv/ma-cantine/commit/811fe1118b43d9740ee23bc94d185f59255135bf))
* **Diagnostic:** corrige une migration qui ajoutait l'historisation de satellites_snapshot (pas besoin) [1TD1Site] ([#5645](https://github.com/betagouv/ma-cantine/issues/5645)) ([6797ab0](https://github.com/betagouv/ma-cantine/commit/6797ab0eab246c3cfd7ccf7b1b0fc8a9bd517217))


### Technique

* **Canteen:** renommer le queryset is_filled en filled ([#5622](https://github.com/betagouv/ma-cantine/issues/5622)) ([74b422c](https://github.com/betagouv/ma-cantine/commit/74b422c3e4b0660817c1664da0e39b011aa2d38d))
* **Diagnostic:** dupliquer (et adapter) les queryset depuis Teledeclaration vers Diagnostic (2/3) [1TD1Site] ([#5617](https://github.com/betagouv/ma-cantine/issues/5617)) ([1773404](https://github.com/betagouv/ma-cantine/commit/177340495c887fad889fcf53e36adc167ba3c9ae))
* **Diagnostic:** dupliquer (et adapter) les queryset depuis Teledeclaration vers Diagnostic (3/4) [1TD1Site] ([#5629](https://github.com/betagouv/ma-cantine/issues/5629)) ([5217ee9](https://github.com/betagouv/ma-cantine/commit/5217ee94c87ef8551b2dc30aad75b8ec3f20ba23))
* **Diagnostic:** dupliquer (et adapter) les queryset depuis Teledeclaration vers Diagnostic (4/4) [1TD1Site] ([#5635](https://github.com/betagouv/ma-cantine/issues/5635)) ([db2d573](https://github.com/betagouv/ma-cantine/commit/db2d57331950873400b1211e4b1853cbe96bf37a))
* **Diagnostic:** renommer le queryset is_filled en filled ([#5621](https://github.com/betagouv/ma-cantine/issues/5621)) ([e984eaf](https://github.com/betagouv/ma-cantine/commit/e984eaf6e4dd77bc7723cb41919e02a30b27e663))
* enlève Quentin de la liste des auto-reviewers ([#5646](https://github.com/betagouv/ma-cantine/issues/5646)) ([78ee56f](https://github.com/betagouv/ma-cantine/commit/78ee56f5af918f8afcf88d7ccd9cfb19421933fa))

## [2025.28.0](https://github.com/betagouv/ma-cantine/compare/v2025.27.0...v2025.28.0) (2025-08-14)


### Nouveautés

* **Observatoire:** indique le chargement des données ([#5612](https://github.com/betagouv/ma-cantine/issues/5612)) ([29c4749](https://github.com/betagouv/ma-cantine/commit/29c4749b76e4d24542287eb2b8b3ee23f0903212))
* **Observatoire:** remplace l'ancienne url par la nouvelle ([#5619](https://github.com/betagouv/ma-cantine/issues/5619)) ([d33f018](https://github.com/betagouv/ma-cantine/commit/d33f018a331605d85bd3da33211d1279109af4cc))


### Améliorations

* **Diagnostic:** nouveau champ pour stocker la date au moment de la TD [1TD1site] ([#5601](https://github.com/betagouv/ma-cantine/issues/5601)) ([06035d9](https://github.com/betagouv/ma-cantine/commit/06035d990ab39531b0e17f678ed5e3589b9b54c0))
* **Diagnostic:** nouveau champ pour stocker un snapshot de la cantine au moment de la TD [1TD1site] ([#5599](https://github.com/betagouv/ma-cantine/issues/5599)) ([ccf04fb](https://github.com/betagouv/ma-cantine/commit/ccf04fb6fb887452223f9376acced6d8e383b7ed))
* **Diagnostic:** nouveau champ pour stocker un snapshot du demandeur au moment de la TD [1TD1site] ([#5600](https://github.com/betagouv/ma-cantine/issues/5600)) ([43ad4cc](https://github.com/betagouv/ma-cantine/commit/43ad4cc22353834df616e87576be61e69cbb0821))
* **Observatoire:** améliore l'affichage du bloc "Je donne mon avis" ([#5610](https://github.com/betagouv/ma-cantine/issues/5610)) ([f26be51](https://github.com/betagouv/ma-cantine/commit/f26be517146976900a6604685ea5d9df96c403a7))


### Corrections (bugs, typos...)

* **Observatoire:** change l'affichage de "Objectif EGalim" ([#5614](https://github.com/betagouv/ma-cantine/issues/5614)) ([e83499d](https://github.com/betagouv/ma-cantine/commit/e83499dcaeda25819464902c428958343b3277f6))
* **Observatoire:** change la tuile pour accéder aux rapports ([#5611](https://github.com/betagouv/ma-cantine/issues/5611)) ([7dde305](https://github.com/betagouv/ma-cantine/commit/7dde3056b3415fa0ca4e5750675cff50630a610d))
* **Observatoire:** corrections de wordings ([#5615](https://github.com/betagouv/ma-cantine/issues/5615)) ([5896c5b](https://github.com/betagouv/ma-cantine/commit/5896c5ba07502d987ab9cee61a7f0cd9df801bc6))
* **Observatoire:** divers correctifs ([#5608](https://github.com/betagouv/ma-cantine/issues/5608)) ([48b879d](https://github.com/betagouv/ma-cantine/commit/48b879d8df76ab02b34da93cd86c219ae1d60704))
* **Observatoire:** petites corrections de style ([#5616](https://github.com/betagouv/ma-cantine/issues/5616)) ([031be0f](https://github.com/betagouv/ma-cantine/commit/031be0f6cb49000c4ca6e13882d78e3076e8de71))


### Technique

* **Diagnostic:** dupliquer (et adapter) les queryset depuis Teledeclaration vers Diagnostic (1/3) ([#5613](https://github.com/betagouv/ma-cantine/issues/5613)) ([58abbd6](https://github.com/betagouv/ma-cantine/commit/58abbd6771d566a5dce25580499ddc5d964fcc46))
* **Diagnostic:** quelques petites améliorations admin (vitesse, nouveau champ status) ([#5603](https://github.com/betagouv/ma-cantine/issues/5603)) ([e3dcfe7](https://github.com/betagouv/ma-cantine/commit/e3dcfe76094294d6cb8c662158dbfe1c749d66b5))
* **Diagnostic:** ramener la liste des champs séralizés au niveau du modèle ([#5602](https://github.com/betagouv/ma-cantine/issues/5602)) ([83ba1ad](https://github.com/betagouv/ma-cantine/commit/83ba1ad8c27b041e395ff8cec44b066c86bdeb71))
* **Diagnostic:** se référer au status pour savoir si il a été télédéclaré ([#5609](https://github.com/betagouv/ma-cantine/issues/5609)) ([aa93f5d](https://github.com/betagouv/ma-cantine/commit/aa93f5d3e6e470a930ecd4acb0a5523a10d8f199))
* **ETL:** Open Data: filter les cantines armées dans la queryset au lieu de pandas ([#5606](https://github.com/betagouv/ma-cantine/issues/5606)) ([42b2d2f](https://github.com/betagouv/ma-cantine/commit/42b2d2f68a77db04ba5b3126688f4526541293c2))

## [2025.27.0](https://github.com/betagouv/ma-cantine/compare/v2025.26.0...v2025.27.0) (2025-08-11)


### Nouveautés

* **Observatoire:** affiche le graphique Mode de production ([#5591](https://github.com/betagouv/ma-cantine/issues/5591)) ([dc59097](https://github.com/betagouv/ma-cantine/commit/dc59097f486d5955044cad6d25992fed844acd37))
* **Observatoire:** ajout du bouton "Copier l'url" ([#5596](https://github.com/betagouv/ma-cantine/issues/5596)) ([dbbc2a4](https://github.com/betagouv/ma-cantine/commit/dbbc2a4f7c79f29d4e4a28f79f47b29246dc45f9))
* **Observatoire:** ajout du module "Je donne mon avis" ([#5597](https://github.com/betagouv/ma-cantine/issues/5597)) ([b0a60dd](https://github.com/betagouv/ma-cantine/commit/b0a60dd5f11b80935ffae947e49e3597e3c1718c))
* **Observatoire:** ajoute le graphique des secteurs ([#5593](https://github.com/betagouv/ma-cantine/issues/5593)) ([c4d19d5](https://github.com/betagouv/ma-cantine/commit/c4d19d569405533422136f32446b90985c556063))
* **Observatoire:** ajoute le graphique du nombre de télédéclarations qui ont réussi l'objectif EGalim ([#5585](https://github.com/betagouv/ma-cantine/issues/5585)) ([2a92602](https://github.com/betagouv/ma-cantine/commit/2a9260250c04691c0ab226f402e124376ef43de6))
* **Observatoire:** ajoute les graphiques "type d'établissement" et "mode de gestion" à la page ([#5592](https://github.com/betagouv/ma-cantine/issues/5592)) ([14d8e7d](https://github.com/betagouv/ma-cantine/commit/14d8e7d21ed6aa490e6a199bf0c6d5106a511b70))
* **Observatoire:** ajouter dans l'url les filtres sélectionnés ([#5595](https://github.com/betagouv/ma-cantine/issues/5595)) ([0bb1cc0](https://github.com/betagouv/ma-cantine/commit/0bb1cc0bb001483a58e2fbe3d85990adacefbe91))
* **Observatoire:** création du bloc pour afficher les graphiques des cantines ([#5587](https://github.com/betagouv/ma-cantine/issues/5587)) ([9e28b2c](https://github.com/betagouv/ma-cantine/commit/9e28b2ca2d90fb5fa90ba4e50a377528119340c3))


### Améliorations

* **Admin:** permet la suppression du cache depuis l'admin ([#5586](https://github.com/betagouv/ma-cantine/issues/5586)) ([8296442](https://github.com/betagouv/ma-cantine/commit/829644258c8f48aeda2d0e47f0ea47cc55c3628b))
* **API Stats:** renvoyer les objectifs EGalim DROM si une region correspond ([#5590](https://github.com/betagouv/ma-cantine/issues/5590)) ([e5bb9d4](https://github.com/betagouv/ma-cantine/commit/e5bb9d47796ed2eb4ae63cd93e7c93a531440cbc))


### Corrections (bugs, typos...)

* **CI:** répare la récuparation du language-pack-fr pour les tests ([#5584](https://github.com/betagouv/ma-cantine/issues/5584)) ([3935a1f](https://github.com/betagouv/ma-cantine/commit/3935a1f265a8a48f4161e398d336033a24293dfb))
* **Observatoire:** améliore l'affichage des graphiques des cantines ([#5594](https://github.com/betagouv/ma-cantine/issues/5594)) ([cd7ac50](https://github.com/betagouv/ma-cantine/commit/cd7ac50f982198e428dd1bac8dd3435a1d2a487f))
* **Observatoire:** mise à jour des jeux de données géographiques ([#5598](https://github.com/betagouv/ma-cantine/issues/5598)) ([f0f53c5](https://github.com/betagouv/ma-cantine/commit/f0f53c5d4558e6d53f1636bb26d168531b5c38e9))


### Technique

* **Objectifs EGalim:** enrichir l'objet EGALIM_OBJECTIVES avec les chiffres des DROM ([#5589](https://github.com/betagouv/ma-cantine/issues/5589)) ([7bbaf00](https://github.com/betagouv/ma-cantine/commit/7bbaf0051340be5563641f6e7c016c1e2bae06c8))
* **Télédéclaration:** déplacer le queryset pourcentage bio & egalim des achats dans le modèle + tests ([#5582](https://github.com/betagouv/ma-cantine/issues/5582)) ([d4a7579](https://github.com/betagouv/ma-cantine/commit/d4a7579379544cd4f6eb3b8e93f474d2b0ee9f5c))

## [2025.26.0](https://github.com/betagouv/ma-cantine/compare/v2025.25.0...v2025.26.0) (2025-08-05)


### Nouveautés

* **Observatoire:** affiche un message d'erreur si pas de filtres ([#5553](https://github.com/betagouv/ma-cantine/issues/5553)) ([1cbab5a](https://github.com/betagouv/ma-cantine/commit/1cbab5a38ee1f8adc587b079c24c53e687bad474))
* **Observatoire:** ajout d'une description au graphique produit de qualité dont bio ([#5573](https://github.com/betagouv/ma-cantine/issues/5573)) ([00dab60](https://github.com/betagouv/ma-cantine/commit/00dab60d44848232e6f4be7f162dda2dcb594fc5))
* **Observatoire:** ajout du graphique des viandes origine France ([#5578](https://github.com/betagouv/ma-cantine/issues/5578)) ([e992cc0](https://github.com/betagouv/ma-cantine/commit/e992cc034d63821773f1514b7957de35809fd28b))
* **Observatoire:** ajoute le graphique des viandes et poissons EGalim ([#5577](https://github.com/betagouv/ma-cantine/issues/5577)) ([b5e31f2](https://github.com/betagouv/ma-cantine/commit/b5e31f2f0c443308fe8164f3996d3af89e8024b3))
* **Observatoire:** création du bloc pour afficher les graphiques des produits durables et de qualité ([#5556](https://github.com/betagouv/ma-cantine/issues/5556)) ([2815c6b](https://github.com/betagouv/ma-cantine/commit/2815c6b1e8e079d33f996901e86a4795bcfad3f6))
* **Observatoire:** intégration et redesign du graphique "Produits durables et de qualité" en jauge ([#5570](https://github.com/betagouv/ma-cantine/issues/5570)) ([f397dde](https://github.com/betagouv/ma-cantine/commit/f397ddee4790a4cdd80dd90ca373ec35cf2de929))
* **Observatoire:** intègre les notes renvoyées par l'api ([#5581](https://github.com/betagouv/ma-cantine/issues/5581)) ([afac570](https://github.com/betagouv/ma-cantine/commit/afac570572af47f9cc8fed94837266639de6c92d))


### Améliorations

* **API Stats:** mettre de la documentation sous forme de notes dans la réponse API (cas des armée, canteen_count date) ([#5542](https://github.com/betagouv/ma-cantine/issues/5542)) ([500f731](https://github.com/betagouv/ma-cantine/commit/500f7314a488b782dd4ef1085c3535295bc1f251))
* **API Stats:** ne pas renvoyer les stats détaillées TD si le rapport pour l'année en cours n'a pas été publié ([#5580](https://github.com/betagouv/ma-cantine/issues/5580)) ([4383f41](https://github.com/betagouv/ma-cantine/commit/4383f410df5f06cb9c6af95cef563a870d339f81))
* **API Stats:** renvoyer les objectifs EGalim sous forme de notes ([#5572](https://github.com/betagouv/ma-cantine/issues/5572)) ([b16ae97](https://github.com/betagouv/ma-cantine/commit/b16ae9734a4502ca3b58ed825bcadd782b8d52d5))
* **Cantines:** nouveau queryset pour exclure facilement les livreurs de repas (avec ou sans convives) ([#5574](https://github.com/betagouv/ma-cantine/issues/5574)) ([fcc3103](https://github.com/betagouv/ma-cantine/commit/fcc3103d3f106e60ed2b88ce7b650041307ab85a))
* **Dates de campagne:** ajout du lien vers le rapport annuel ([#5552](https://github.com/betagouv/ma-cantine/issues/5552)) ([b829a43](https://github.com/betagouv/ma-cantine/commit/b829a43eadf1ac89af3b5b785b2b841001310d8a))
* **Diagnostic:** nouveau champ pour stocker le status [#1](https://github.com/betagouv/ma-cantine/issues/1)TD1site ([#5571](https://github.com/betagouv/ma-cantine/issues/5571)) ([3fa62e5](https://github.com/betagouv/ma-cantine/commit/3fa62e51f87df641d503a907d95287281ec1a708))
* **Metabase:** Ajouts des champs gaspis dans l'extraction des Teledeclarations ([#5547](https://github.com/betagouv/ma-cantine/issues/5547)) ([da36d1d](https://github.com/betagouv/ma-cantine/commit/da36d1df5147c01c391c41501ca405a7fdfc889e))


### Corrections (bugs, typos...)

* **ETL:** Gestions des valeurs None pour l'Analysis TD ([#5558](https://github.com/betagouv/ma-cantine/issues/5558)) ([1c34aca](https://github.com/betagouv/ma-cantine/commit/1c34acafd799f485227e62e3f1ec2afc6a7f27ed))
* **Observatoire:** améliorations diverses ([#5579](https://github.com/betagouv/ma-cantine/issues/5579)) ([2d41acb](https://github.com/betagouv/ma-cantine/commit/2d41acb282744e92a82a22dac763c8277fbb42a9))
* **Observatoire:** corrige l'affichage des 3 premiers blocs des résultats ([#5550](https://github.com/betagouv/ma-cantine/issues/5550)) ([a0e8eda](https://github.com/betagouv/ma-cantine/commit/a0e8eda2225f68119a04a977b246362670616c6e))
* **Observatoire:** le chiffre des pourcentages de produits de durables inclu le bio ([#5575](https://github.com/betagouv/ma-cantine/issues/5575)) ([ccd65a4](https://github.com/betagouv/ma-cantine/commit/ccd65a4424ece83842494f35546331e84fff19cd))


### Technique

* **Observatoire:** renomme les composants ([#5557](https://github.com/betagouv/ma-cantine/issues/5557)) ([65acb74](https://github.com/betagouv/ma-cantine/commit/65acb742c8b766de43cbcd5bcc1b0886503ed1cb))

## [2025.25.0](https://github.com/betagouv/ma-cantine/compare/v2025.24.2...v2025.25.0) (2025-07-30)


### Nouveautés

* **API Stats:** le nombre de cantines est maintenant filtré par leur année de création ([#5536](https://github.com/betagouv/ma-cantine/issues/5536)) ([4048df9](https://github.com/betagouv/ma-cantine/commit/4048df9b97c5d3ad6f0f10de2a8d15dd14309be1))
* **Bilans annuels:** héberge les bilans annuels sur l'application  ([#5549](https://github.com/betagouv/ma-cantine/issues/5549)) ([6e549fc](https://github.com/betagouv/ma-cantine/commit/6e549fc30c9b74f77a56d2509f0cdc486869c438))
* **Cantines:** nouveau queryset pour filtrer par année de création (à la date de fin de la campagne) ([#5535](https://github.com/betagouv/ma-cantine/issues/5535)) ([c355ee9](https://github.com/betagouv/ma-cantine/commit/c355ee97f643b94dd2082a469121273268aa42a6))
* **Observatoire:** affichage des filtres ([#5528](https://github.com/betagouv/ma-cantine/issues/5528)) ([9b9ab99](https://github.com/betagouv/ma-cantine/commit/9b9ab9989901a7f3fd2a98a6ff0c2ca17adc0df1))
* **Observatoire:** affiche le bandeau d'information des armées ([#5539](https://github.com/betagouv/ma-cantine/issues/5539)) ([db9ad5f](https://github.com/betagouv/ma-cantine/commit/db9ad5fd01c1af2dcbea6a0e3f5d7a45520666b0))
* **Observatoire:** affiche les filtres sélectionnés ([#5538](https://github.com/betagouv/ma-cantine/issues/5538)) ([7b5b682](https://github.com/betagouv/ma-cantine/commit/7b5b682efafc3368a73f952e29784bb0753beded))
* **Observatoire:** affiche nombre de cantines, nombre de télédéclarations et le lien pour retrouver les cantines ([#5546](https://github.com/betagouv/ma-cantine/issues/5546)) ([8133ced](https://github.com/betagouv/ma-cantine/commit/8133ced6eff20ee9c7067b2946de5d64fcffeff0))
* **Observatoire:** ajoute les contenus de l'en-tête de page ([#5530](https://github.com/betagouv/ma-cantine/issues/5530)) ([ca6a3e8](https://github.com/betagouv/ma-cantine/commit/ca6a3e8e31f875596fca5b325e0cd169f52148c8))
* **Observatoire:** connecte les filtres à l'API ([#5543](https://github.com/betagouv/ma-cantine/issues/5543)) ([57df665](https://github.com/betagouv/ma-cantine/commit/57df665fff6fb802a2f211c3c713dc87427c6417))


### Améliorations

* **Cantines:** Admin: utiliser declaration_donnees_YEAR pour la colonne 'Télédéclarée' ([#5524](https://github.com/betagouv/ma-cantine/issues/5524)) ([1b06b60](https://github.com/betagouv/ma-cantine/commit/1b06b604650a8fb6837533873116e93c3a94bb1b))
* **ETL:** Ajout des champs declaration_campagne_YEAR dans TD analysis ([#5529](https://github.com/betagouv/ma-cantine/issues/5529)) ([0d66ed8](https://github.com/betagouv/ma-cantine/commit/0d66ed8551ced1944b78f0525c55675cdb5f493c))
* **ETL:** Extraire les secteurs/categories depuis declared_data ([#5523](https://github.com/betagouv/ma-cantine/issues/5523)) ([cfdc8f2](https://github.com/betagouv/ma-cantine/commit/cfdc8f20f318fdcbfa9ccd323d4fd0c15362e65f))
* **ETL:** TD analysis: Ajout du champ creation_source (à partir du Diagnostic) ([#5540](https://github.com/betagouv/ma-cantine/issues/5540)) ([95f4526](https://github.com/betagouv/ma-cantine/commit/95f452613cf6b491286f360c4e1b080a4b623190))


### Corrections (bugs, typos...)

* **Cantines:** Admin: typo qui provoquait une erreur pour l'affichage de 'Télédéclarée' ([#5545](https://github.com/betagouv/ma-cantine/issues/5545)) ([30b8d5c](https://github.com/betagouv/ma-cantine/commit/30b8d5cc8d25382b1a9b93d110d019c3dc822ba5))
* **Cantines:** répare la commande qui remplit le champ declaration_donnees_YEAR (suite à la valeur par défaut à False) + ajout de tests ([#5526](https://github.com/betagouv/ma-cantine/issues/5526)) ([59ebf46](https://github.com/betagouv/ma-cantine/commit/59ebf4678249e69d08aba9bd4c0831bd6672a136))
* **ETL:** Enlever la TD d'un satellite en cas de doublon avec cuisine centrale ([#5533](https://github.com/betagouv/ma-cantine/issues/5533)) ([471d6eb](https://github.com/betagouv/ma-cantine/commit/471d6eb91fd9f3755226ecb9ad0662c095355bc0))
* **Observatoire:** différents correctifs et améliorations sur le comportement des filtres ([#5548](https://github.com/betagouv/ma-cantine/issues/5548)) ([bc52229](https://github.com/betagouv/ma-cantine/commit/bc522296cc6824411c9a73cbb1782c9de641ff22))
* **Observatoire:** petits correctifs sur l'affichage des filtres et refactoring du code ([#5541](https://github.com/betagouv/ma-cantine/issues/5541)) ([6565c2e](https://github.com/betagouv/ma-cantine/commit/6565c2ead2b6f119cc8c828af611ba9476dda0d3))
* **Utilisateur:** Admin: mettre le champ last_login en lecture-seule ([#5544](https://github.com/betagouv/ma-cantine/issues/5544)) ([38b8086](https://github.com/betagouv/ma-cantine/commit/38b8086e394b967e85512566f6206a11beae819f))


### Technique

* **API Stats:** Réorganise un peu les tests ([#5537](https://github.com/betagouv/ma-cantine/issues/5537)) ([99a9d53](https://github.com/betagouv/ma-cantine/commit/99a9d534b51b289db65cae3c83361d92b81af8c2))
* **Geo:** script pour générer la liste des régions, départements, pat, epci et communes en fichier JSON ([#5521](https://github.com/betagouv/ma-cantine/issues/5521)) ([9eb6a4a](https://github.com/betagouv/ma-cantine/commit/9eb6a4ab43cefb6b4d8ce4d8c50e055e895a845e))

## [2025.24.2](https://github.com/betagouv/ma-cantine/compare/v2025.24.1...v2025.24.2) (2025-07-11)


### Améliorations

* **API Stats:** TD: renvoyer le taux de viande egalim, viande france & aquaculture egalim ([#5506](https://github.com/betagouv/ma-cantine/issues/5506)) ([d806ecd](https://github.com/betagouv/ma-cantine/commit/d806ecdddb472ff7e9119417dd8500a2e11a8520))


### Corrections (bugs, typos...)

* **Cantines:** initialiser les nouveaux champs declaration_donnees_YEAR à False pour les nouvelles cantines ([#5519](https://github.com/betagouv/ma-cantine/issues/5519)) ([2242979](https://github.com/betagouv/ma-cantine/commit/2242979d06ee09c3d2a2452e8b0c43b002aedc9d))
* **Open Data:** TD: renomme declaration_donnees_2024_en_cours en declaration_donnees_2024 ([#5517](https://github.com/betagouv/ma-cantine/issues/5517)) ([c8fa897](https://github.com/betagouv/ma-cantine/commit/c8fa8971d658210680909a5989a49ab0972ff117))


### Technique

* **Cantines:** enlever le code obsolète lié à la logique "publication" (PUBLISH_BY_DEFAULT) ([#5502](https://github.com/betagouv/ma-cantine/issues/5502)) ([7df379e](https://github.com/betagouv/ma-cantine/commit/7df379e1148fd40abb665dd05d329e3cf0dcaada))
* **Cantines:** enlever le code obsolète lié à la logique publication (champ DB publication_status) ([#5507](https://github.com/betagouv/ma-cantine/issues/5507)) ([d7cd50f](https://github.com/betagouv/ma-cantine/commit/d7cd50f9ec06a06fb88fbb09e8618f1e87cbb55a))
* créer la table de cache avec une migration ([#5525](https://github.com/betagouv/ma-cantine/issues/5525)) ([5d98215](https://github.com/betagouv/ma-cantine/commit/5d98215fe431858f1bd43df628ce39b3ac4f7dbe))
* stocker le cache en DB au lieu de mémoire ([#5518](https://github.com/betagouv/ma-cantine/issues/5518)) ([1a5ef8e](https://github.com/betagouv/ma-cantine/commit/1a5ef8e54fa44682e9a64222a03cc37782e0ccd8))

## [2025.24.1](https://github.com/betagouv/ma-cantine/compare/v2025.24.0...v2025.24.1) (2025-07-09)


### Améliorations

* **Metabase:** ajoute le champ spe dans les exports TD ([#5426](https://github.com/betagouv/ma-cantine/issues/5426)) ([1b04bb9](https://github.com/betagouv/ma-cantine/commit/1b04bb9fe224d98758fa2bc7e45cd98c7e2cf246))


### Documentation

* mise à jour de la doc Vue3 et Makefile ([#5515](https://github.com/betagouv/ma-cantine/issues/5515)) ([3a772ea](https://github.com/betagouv/ma-cantine/commit/3a772ead81f0296bc77f93221eaea9fce1988cf3))


### Technique

* **API Stats:** mettre en place un cache pour accélérer le chargement de la page (sans filtre sélectionné) ([#5482](https://github.com/betagouv/ma-cantine/issues/5482)) ([30f5a15](https://github.com/betagouv/ma-cantine/commit/30f5a153fc5b2d32c1e748dcb6571546e018990d))
* **deps:** Maj Django 5.0.1 -&gt; Django 5.1.0 ([#5501](https://github.com/betagouv/ma-cantine/issues/5501)) ([c6ee0d3](https://github.com/betagouv/ma-cantine/commit/c6ee0d3b8b64f815b9ab18404ceaf26dfb2e52ba))
* **Vue 3:** renomme les pages ([#5508](https://github.com/betagouv/ma-cantine/issues/5508)) ([f9d1175](https://github.com/betagouv/ma-cantine/commit/f9d1175f143bb6f40168b074df0f6e73dd7293ce))

## [2025.24.0](https://github.com/betagouv/ma-cantine/compare/v2025.23.2...v2025.24.0) (2025-07-07)


### Nouveautés

* **Cantines:** nouveaux champs declaration_donnees_YEAR pour stocker l'info si la cantine a télédéclarée pour cette année là ([#5416](https://github.com/betagouv/ma-cantine/issues/5416)) ([a7b431f](https://github.com/betagouv/ma-cantine/commit/a7b431ffe58709399b6758d33f246c4acbe9e47d))


### Améliorations

* **API Stats:** TD: renvoyer le taux egalim des achats (somme de bio + durable) ([#5504](https://github.com/betagouv/ma-cantine/issues/5504)) ([d9b736c](https://github.com/betagouv/ma-cantine/commit/d9b736cf75c8cdfcfaf6e7a6f6077513583482b7))
* **Cantines:** Commande pour remplir le champ declaration_donnees_YEAR ([#5450](https://github.com/betagouv/ma-cantine/issues/5450)) ([976bd77](https://github.com/betagouv/ma-cantine/commit/976bd771482223b1290d65c9748ac671e032e593))
* **Django:** Préparer la migration vers Django 5.1 en corrigeant les éléments dépréciés ([#5485](https://github.com/betagouv/ma-cantine/issues/5485)) ([b9dc65a](https://github.com/betagouv/ma-cantine/commit/b9dc65aa43c089ed23c683c7e7000a910678e197))
* **Metabase:** Cantines: ajout des nouveaux champs declaration_donnees_YEAR dans l'export ([#5449](https://github.com/betagouv/ma-cantine/issues/5449)) ([bc0399b](https://github.com/betagouv/ma-cantine/commit/bc0399b58507a9aaaa37f5824174c5b0f08e01c5))
* **Open Data:** Cantines: maj des champs declaration_donnees_YEAR dans l'export ([#5460](https://github.com/betagouv/ma-cantine/issues/5460)) ([790d68e](https://github.com/betagouv/ma-cantine/commit/790d68e223362bc37259db100f55ec14de78f20d))


### Corrections (bugs, typos...)

* **ETL:** Maintenir les valeurs égales à 0 au lieu de les transformer en null ([#5484](https://github.com/betagouv/ma-cantine/issues/5484)) ([f2015c2](https://github.com/betagouv/ma-cantine/commit/f2015c24219e000a77e390da66abfc372fffc2fa))
* **ETL:** Ne plus ecraser les valeurs égales à 0 par None pour les champs issus du declared data ([#5511](https://github.com/betagouv/ma-cantine/issues/5511)) ([a685327](https://github.com/betagouv/ma-cantine/commit/a685327df7b6188d14ea98aebe2a1354860b827c))


### Technique

* **API Stats:** TD: petit ménage avant d'ajouter de nouvelles stats ([#5503](https://github.com/betagouv/ma-cantine/issues/5503)) ([235da94](https://github.com/betagouv/ma-cantine/commit/235da940d59dc49265c120dd077c9e0c991291ef))
* **deps-dev:** bump @vitejs/plugin-vue in /2024-frontend ([7503985](https://github.com/betagouv/ma-cantine/commit/75039852ca76340583db4b2f593241844e8ec98d))
* **deps-dev:** bump eslint from 9.28.0 to 9.30.0 in /2024-frontend ([aeaabc4](https://github.com/betagouv/ma-cantine/commit/aeaabc4b3945a9919731a722779024ce5ffb5b0a))
* **deps:** bump factory-boy from 3.3.1 to 3.3.3 ([#5487](https://github.com/betagouv/ma-cantine/issues/5487)) ([0ad0469](https://github.com/betagouv/ma-cantine/commit/0ad0469bdd6a4c214b1e9347ea46325f5adf47d2))
* **deps:** bump pinia from 3.0.2 to 3.0.3 in /2024-frontend ([7db4cd9](https://github.com/betagouv/ma-cantine/commit/7db4cd9c6eeb1def09f6bc2b51ff22354aa48b65))
* **deps:** bump pipdeptree from 2.23.4 to 2.26.1 ([#5492](https://github.com/betagouv/ma-cantine/issues/5492)) ([ba9a14a](https://github.com/betagouv/ma-cantine/commit/ba9a14ab476c8fa0f4c28ab3837133f2beadbad1))
* **deps:** bump six from 1.16.0 to 1.17.0 ([#5497](https://github.com/betagouv/ma-cantine/issues/5497)) ([fc641c8](https://github.com/betagouv/ma-cantine/commit/fc641c864434579cc3ce93e641f87071f8520260))
* **deps:** bump vue-i18n from 11.1.5 to 11.1.7 in /2024-frontend ([#5488](https://github.com/betagouv/ma-cantine/issues/5488)) ([d041d96](https://github.com/betagouv/ma-cantine/commit/d041d964e7f35c13411be309820f4420f4efee65))
* **deps:** bump wrapt from 1.17.0 to 1.17.2 ([#5491](https://github.com/betagouv/ma-cantine/issues/5491)) ([1889436](https://github.com/betagouv/ma-cantine/commit/188943670cf4e139a92f2b7ca0e75ff01b83f03f))
* **Storage:** ATTENTION CHANGEMENT VARENV CC Uniformiser la variable du storage backend S3 ([#5513](https://github.com/betagouv/ma-cantine/issues/5513)) ([ab9fcfe](https://github.com/betagouv/ma-cantine/commit/ab9fcfed48e7e02353c9d154696c2c70bac45365))
* **Tests:** enlever les warning '_date received a naive datetime' ([#5512](https://github.com/betagouv/ma-cantine/issues/5512)) ([c0c90a5](https://github.com/betagouv/ma-cantine/commit/c0c90a5eaf4387673304ee7a954ea26121096046))
* **Tests:** enlever les warning 'min_value should be a Decimal instance' ([#5514](https://github.com/betagouv/ma-cantine/issues/5514)) ([0e7cbfa](https://github.com/betagouv/ma-cantine/commit/0e7cbfa221d8ab6af8fd7243d058930c86a090d4))

## [2025.23.2](https://github.com/betagouv/ma-cantine/compare/v2025.23.1...v2025.23.2) (2025-06-30)


### Technique

* **uv:** ajoute uv comme gestionnaire de dépendances pour Python ([#5437](https://github.com/betagouv/ma-cantine/issues/5437)) ([696f02e](https://github.com/betagouv/ma-cantine/commit/696f02ea12e536e5ccf7a21fe6006ed52e0f2476))

## [2025.23.1](https://github.com/betagouv/ma-cantine/compare/v2025.23.0...v2025.23.1) (2025-06-27)


### Améliorations

* **Admin:** améliore la recherche dans la page des cantines ([#5479](https://github.com/betagouv/ma-cantine/issues/5479)) ([78eb4fb](https://github.com/betagouv/ma-cantine/commit/78eb4fb5495c647af14c97d66b755ece5db66bd2))
* **Admin:** facilite la suppression d'un lien cantine - gestionnaire ([#5477](https://github.com/betagouv/ma-cantine/issues/5477)) ([266eca6](https://github.com/betagouv/ma-cantine/commit/266eca68928b1666b36b87f416a5286d63468a79))


### Corrections (bugs, typos...)

* **Gaspillage alimentaire:** corrige l'affichage des vues graphiques ([#5480](https://github.com/betagouv/ma-cantine/issues/5480)) ([4504226](https://github.com/betagouv/ma-cantine/commit/4504226bf3af35bdd749f4941beda8cc960250a5))


### Technique

* **API Stats:** gros refactoring sur la view et le serializer ([#5478](https://github.com/betagouv/ma-cantine/issues/5478)) ([5069ea2](https://github.com/betagouv/ma-cantine/commit/5069ea21ba6a9b3e2d1640401667229a353e1378))

## [2025.23.0](https://github.com/betagouv/ma-cantine/compare/v2025.22.0...v2025.23.0) (2025-06-24)


### Nouveautés

* **API Stats:** nouveau filtre par commune(s) ([#5424](https://github.com/betagouv/ma-cantine/issues/5424)) ([d867f65](https://github.com/betagouv/ma-cantine/commit/d867f655f2d770234d80b12c0e4cba50f98104f9))
* **API Stats:** nouvelles stats avec la répartition du nombre de cantines par mode de gestion ([#5469](https://github.com/betagouv/ma-cantine/issues/5469)) ([1ccafb5](https://github.com/betagouv/ma-cantine/commit/1ccafb5a724811df414a27a22f58e6b9735aeddb))
* **API Stats:** nouvelles stats avec la répartition du nombre de cantines par mode de production ([#5472](https://github.com/betagouv/ma-cantine/issues/5472)) ([047d7be](https://github.com/betagouv/ma-cantine/commit/047d7befd2fd8f56082e3e1a68044fe0c313cf64))
* **API Stats:** nouvelles stats avec la répartition du nombre de cantines par secteur économique ([#5473](https://github.com/betagouv/ma-cantine/issues/5473)) ([4913509](https://github.com/betagouv/ma-cantine/commit/491350941d860f2a289fa83e6399a22b6704306d))


### Améliorations

* **Admin:** ajoute les liens des cantines satellites depuis la page de la cuisine centrale ([#5471](https://github.com/betagouv/ma-cantine/issues/5471)) ([cafaa57](https://github.com/betagouv/ma-cantine/commit/cafaa57d87c26cd116904ca62b3b142fb45902d8))
* **API Stats:** Filter les cantines rattachées au ministère de tutelle ARMEE ([#5468](https://github.com/betagouv/ma-cantine/issues/5468)) ([5f0ae80](https://github.com/betagouv/ma-cantine/commit/5f0ae80e4a8939f8a605f428b00f2746d07c51d3))
* **ETL:** Réconcilier les noms historiques et actuels des secteurs ([#5475](https://github.com/betagouv/ma-cantine/issues/5475)) ([c9ba00e](https://github.com/betagouv/ma-cantine/commit/c9ba00e0d451b5d5ba80216762a23ffba346148d))


### Corrections (bugs, typos...)

* **ETL:** Utiliser le yearly meal count de la cc ([#5470](https://github.com/betagouv/ma-cantine/issues/5470)) ([5881437](https://github.com/betagouv/ma-cantine/commit/58814377bdae3f7d23da089809dbd03a68e2570a))


### Documentation

* Ajoute 3 documents (Gitbook &gt; Guide d'aide) ([#5476](https://github.com/betagouv/ma-cantine/issues/5476)) ([89305ee](https://github.com/betagouv/ma-cantine/commit/89305ee12428fc72459bb76daed44144e6f6f376))
* **API:** Clarifier l'accessibilité des endpoint publics/privés ([#5465](https://github.com/betagouv/ma-cantine/issues/5465)) ([8a52ed2](https://github.com/betagouv/ma-cantine/commit/8a52ed2adf6d5e8061370ae4070a9aa7ce0777ca))


### Technique

* **deps:** bump requests from 2.32.3 to 2.32.4 ([#5438](https://github.com/betagouv/ma-cantine/issues/5438)) ([2a427dc](https://github.com/betagouv/ma-cantine/commit/2a427dcda865ea47786bb5e53601ca66511251b2))
* **Télédéclarations:** Nouveau queryset publicly_visible. Ajout de tests ([#5467](https://github.com/betagouv/ma-cantine/issues/5467)) ([887ba5b](https://github.com/betagouv/ma-cantine/commit/887ba5bf1e87fa59c25f8d5545021b2ac519a248))

## [2025.22.0](https://github.com/betagouv/ma-cantine/compare/v2025.21.1...v2025.22.0) (2025-06-23)


### Nouveautés

* **API Stats:** nouveau filtre par mode(s) de gestion ([#5463](https://github.com/betagouv/ma-cantine/issues/5463)) ([4309a8b](https://github.com/betagouv/ma-cantine/commit/4309a8b547d71b5952cedff8899a45cdcaa5bd1e))
* **API Stats:** nouveau filtre par mode(s) de production ([#5462](https://github.com/betagouv/ma-cantine/issues/5462)) ([c62612c](https://github.com/betagouv/ma-cantine/commit/c62612c0c132c52d219959586297815affe48129))
* **API Stats:** nouveau filtre par secteur(s) économique ([#5464](https://github.com/betagouv/ma-cantine/issues/5464)) ([838dfe2](https://github.com/betagouv/ma-cantine/commit/838dfe2c447dd8261e198300916eda7bc9de682a))
* **Statistiques des cantines:** création de la future page de statistiques en vue3 ([#5447](https://github.com/betagouv/ma-cantine/issues/5447)) ([b381a2e](https://github.com/betagouv/ma-cantine/commit/b381a2e5eda45026c95e3984151633cca1930402))


### Améliorations

* **Admin:** Pretty json pour le champ declared_data dans Teledeclaration 🔥 ([#5456](https://github.com/betagouv/ma-cantine/issues/5456)) ([7882cc2](https://github.com/betagouv/ma-cantine/commit/7882cc24c12009c41f2c25cdec3318bec02c0169))
* **API Stats:** optimise le calcul du nombre de cantines par catégorie de secteur ([#5448](https://github.com/betagouv/ma-cantine/issues/5448)) ([b5216b4](https://github.com/betagouv/ma-cantine/commit/b5216b4ed20215878fc0434294e6813b9b22266d))
* **ETL:** Convertir les valeurs numériques issues du champ declared_data en float ([#5455](https://github.com/betagouv/ma-cantine/issues/5455)) ([1d97c99](https://github.com/betagouv/ma-cantine/commit/1d97c993bf953d2e963533333d12a60232bddead))
* **ETL:** Remplir les champs vides de diagnostic_type par la valeur SIMPLE ([#5452](https://github.com/betagouv/ma-cantine/issues/5452)) ([e570cac](https://github.com/betagouv/ma-cantine/commit/e570cac0052e402394902d3ea76fdef8361f58a4))


### Corrections (bugs, typos...)

* **ETL:** Corriger col genere_par_cuisine_centrale ([#5451](https://github.com/betagouv/ma-cantine/issues/5451)) ([89ed13c](https://github.com/betagouv/ma-cantine/commit/89ed13ce831ae26d5d313012ea953fe39932bc28))
* **ETL:** Les valeurs yearly_meal_count vides des satelittes étaient remplacées par la valeur de la CC  ([#5461](https://github.com/betagouv/ma-cantine/issues/5461)) ([84f027e](https://github.com/betagouv/ma-cantine/commit/84f027ee4d4d83fafaf7fed94110292b7274bfc2))
* **ETL:** Suppression doublons TD CC & CSAT ([#5459](https://github.com/betagouv/ma-cantine/issues/5459)) ([2242bf3](https://github.com/betagouv/ma-cantine/commit/2242bf364231a65954c3c5ea8cc9335de3a6c424))
* **Statistiques des cantines:** corrige l'affichage du pictogramme dans la tuile téléchargement ([#5454](https://github.com/betagouv/ma-cantine/issues/5454)) ([0144d1a](https://github.com/betagouv/ma-cantine/commit/0144d1a9ebc49cc438ce437ffedce9477fecc551))


### Technique

* **API Stats:** réorganise un peu les tests ([#5446](https://github.com/betagouv/ma-cantine/issues/5446)) ([4c930ea](https://github.com/betagouv/ma-cantine/commit/4c930ea8477734725af0d96b4d7ba87d0a2770b6))

## [2025.21.1](https://github.com/betagouv/ma-cantine/compare/v2025.21.0...v2025.21.1) (2025-06-16)


### Améliorations

* **ETL:** Ajout colonne mode de télédéclaration dans Analysis TD ([#5445](https://github.com/betagouv/ma-cantine/issues/5445)) ([e4a4074](https://github.com/betagouv/ma-cantine/commit/e4a4074e9c7161bd82e0d8bab8da0f4b3df2abee))


### Corrections (bugs, typos...)

* **API Stats:** améliore la documentation du filtre PAT ([#5439](https://github.com/betagouv/ma-cantine/issues/5439)) ([99d650e](https://github.com/betagouv/ma-cantine/commit/99d650e37b503ca1144f841878ae46942a460d39))
* **ETL:** Corriger le champ diagnostic_type ([#5444](https://github.com/betagouv/ma-cantine/issues/5444)) ([bbd81fa](https://github.com/betagouv/ma-cantine/commit/bbd81fac9ba4fb402ee45d4c09e54b511d92249c))
* **ETL:** Ne pas filtrer les cantines sur le secteur armee/police/gendarmerie pour export open-data des cantines ([#5443](https://github.com/betagouv/ma-cantine/issues/5443)) ([b3f1ae6](https://github.com/betagouv/ma-cantine/commit/b3f1ae661bc38567dc715763ecd18a9587ec9b42))
* **ETL:** remet une ligne commentée qui empêchait l'export ([#5440](https://github.com/betagouv/ma-cantine/issues/5440)) ([79352e3](https://github.com/betagouv/ma-cantine/commit/79352e3bbcbeb66dfc8cd9e9d63b750111761807))
* **Foire aux questions:** corrige les accordéons qui ne s'ouvrent plus ([#5442](https://github.com/betagouv/ma-cantine/issues/5442)) ([84c9569](https://github.com/betagouv/ma-cantine/commit/84c9569e61e89816d05c87317f9bd7450412a751))
* **Imports:** Cantines: corrige le format SIRET du fichier d'exemple ([#5441](https://github.com/betagouv/ma-cantine/issues/5441)) ([a82275e](https://github.com/betagouv/ma-cantine/commit/a82275e8213e97a8a5aa91558f221aed593ca9db))
* **Tableau de bord:** corrige la recherche par nom de cantine ([#5430](https://github.com/betagouv/ma-cantine/issues/5430)) ([55f382b](https://github.com/betagouv/ma-cantine/commit/55f382bd06723a12ecda34729eca27b22e28e002))
* **Tableau de bord:** permet de rechercher une cantine par numéro siret ou siren uniquement en vue carte ([#5436](https://github.com/betagouv/ma-cantine/issues/5436)) ([4bd4a67](https://github.com/betagouv/ma-cantine/commit/4bd4a67b446d4bb7bb6d689917b6993167f191f1))
* **Trouver une cantine:** corrige le filtre par donnée d'approvisionnement ([#5434](https://github.com/betagouv/ma-cantine/issues/5434)) ([5aeb6e3](https://github.com/betagouv/ma-cantine/commit/5aeb6e335ecbd1ecc95ec6d751265f900522e47e))


### Technique

* **deps:** bump freezegun from 1.5.1 to 1.5.2 ([#5392](https://github.com/betagouv/ma-cantine/issues/5392)) ([d1d94c2](https://github.com/betagouv/ma-cantine/commit/d1d94c27328e51121e998f408f8b1e3b1964f03d))

## [2025.21.0](https://github.com/betagouv/ma-cantine/compare/v2025.20.0...v2025.21.0) (2025-06-05)


### Nouveautés

* **API Stats:** nouveau filtre par PAT(s) ([#5423](https://github.com/betagouv/ma-cantine/issues/5423)) ([cd3e523](https://github.com/betagouv/ma-cantine/commit/cd3e5232d94f7215eab6a77336607b181680751d))


### Améliorations

* **API Stats:** mieux documenter la possibilité de faire des filtres multiples ([#5419](https://github.com/betagouv/ma-cantine/issues/5419)) ([69190cd](https://github.com/betagouv/ma-cantine/commit/69190cd17f490b2bba1d1b69a13173bf2b41e609))
* **API Stats:** simplifier la façon de filter par EPCI(s) ([#5422](https://github.com/betagouv/ma-cantine/issues/5422)) ([1a8bbe7](https://github.com/betagouv/ma-cantine/commit/1a8bbe7e0ff60f9fbdea0f81299b539250d7bbdd))
* **ETL:** Ajout champ SIREN unite legale ([#5428](https://github.com/betagouv/ma-cantine/issues/5428)) ([2a772b1](https://github.com/betagouv/ma-cantine/commit/2a772b19fae5cbb7153acfd396c0778ca0a5218a))


### Corrections (bugs, typos...)

* **API Stats:** typo sur le nom des filtres dans la doc ([#5418](https://github.com/betagouv/ma-cantine/issues/5418)) ([9a6ba6d](https://github.com/betagouv/ma-cantine/commit/9a6ba6d0857cc3ba45da26f3cf0ee8d897824840))
* **Cantines:** basculer la notion de SPE sur les line_ministry au lieu des sectors ([#5346](https://github.com/betagouv/ma-cantine/issues/5346)) ([8285e4d](https://github.com/betagouv/ma-cantine/commit/8285e4da46277f14191de998a7c083639d8f5431))
* **ETL:** Changer en int le selector de l'argument dans la commande ([#5432](https://github.com/betagouv/ma-cantine/issues/5432)) ([932718a](https://github.com/betagouv/ma-cantine/commit/932718a44dd1e1ba6550376da4073004196d9b83))
* **Header:** corrige l'affichage étiré du logo dans le header sur safari ([#5431](https://github.com/betagouv/ma-cantine/issues/5431)) ([6deaac2](https://github.com/betagouv/ma-cantine/commit/6deaac220eca90521a2df02d0aaf8c8c77fd2ce5))
* **Metabase:** répare les tests suite aux modifs sur le calcul du champ SPE ([#5425](https://github.com/betagouv/ma-cantine/issues/5425)) ([59ad0a7](https://github.com/betagouv/ma-cantine/commit/59ad0a7b5ca05be40c635d6e4f39019ff1713906))


### Technique

* **API Stats:** réorganise un peu les tests ([#5427](https://github.com/betagouv/ma-cantine/issues/5427)) ([c648617](https://github.com/betagouv/ma-cantine/commit/c648617ed05977590a1edae0afee84e1a2904026))
* **Metabase:** homogénéise le nommage à Analysis ([#5429](https://github.com/betagouv/ma-cantine/issues/5429)) ([c6f681d](https://github.com/betagouv/ma-cantine/commit/c6f681d44b319ff25e40e27e9e1429beef6fac21))

## [2025.20.0](https://github.com/betagouv/ma-cantine/compare/v2025.19.0...v2025.20.0) (2025-06-04)


### Nouveautés

* **Geo Bot:** ajouter la liste des PAT aux cantines correspondantes ([#5409](https://github.com/betagouv/ma-cantine/issues/5409)) ([a0e0e9b](https://github.com/betagouv/ma-cantine/commit/a0e0e9bc57b1ecfa1ab3cb4cbadafb4dba90111f))


### Améliorations

* **ETL:** Ajout du champ service type ([#5415](https://github.com/betagouv/ma-cantine/issues/5415)) ([9715549](https://github.com/betagouv/ma-cantine/commit/97155497cc5b9066095fe1b06ff92b14f99a9086))
* **ETL:** Ajouts des lignes en base par chunks pour éviter les timeout ([#5417](https://github.com/betagouv/ma-cantine/issues/5417)) ([7e071d8](https://github.com/betagouv/ma-cantine/commit/7e071d8eda4a11021c70fc0fae639aa395ebd9b6))
* **Metabase:** Cantines: ajout des nouveaux champs pat_list & pat_lib_list dans l'export ([#5410](https://github.com/betagouv/ma-cantine/issues/5410)) ([d32a547](https://github.com/betagouv/ma-cantine/commit/d32a5474bb689e6a7cf674cbc7c1a2a086cc6ebd))
* **Open Data:** Cantines: ajout des nouveaux champs pat_list & pat_lib_list dans l'export ([#5411](https://github.com/betagouv/ma-cantine/issues/5411)) ([97b6a26](https://github.com/betagouv/ma-cantine/commit/97b6a26c4f62786e1ead8bd7cdee2b9cead128e2))


### Corrections (bugs, typos...)

* **ETL:** Corriger les valeurs alimentaires des satellites des cc central serving ([#5420](https://github.com/betagouv/ma-cantine/issues/5420)) ([57edf83](https://github.com/betagouv/ma-cantine/commit/57edf83f7a0ffd36b81d8612aa565ac9a7425bfd))
* **Télédéclaration:** répare la façon dont on va chercher certaines infos géographiques ([#5406](https://github.com/betagouv/ma-cantine/issues/5406)) ([891111b](https://github.com/betagouv/ma-cantine/commit/891111b2dc196ca5c1070b4dd60dfc65cbac6f09))


### Technique

* **ETL:** Concat toutes les lignes des satellites dans le dataframe en une fois ([#5412](https://github.com/betagouv/ma-cantine/issues/5412)) ([342d512](https://github.com/betagouv/ma-cantine/commit/342d512c82c09a0aa5d54462c44fd70d7f4e6d6f))
* **ETL:** Supprimer les colonnes campagnes_&lt;ANNEE&gt; ([#5413](https://github.com/betagouv/ma-cantine/issues/5413)) ([5760552](https://github.com/betagouv/ma-cantine/commit/5760552aecff30c88d1a382cbe8d688d0915244b))

## [2025.19.0](https://github.com/betagouv/ma-cantine/compare/v2025.18.1...v2025.19.0) (2025-06-03)


### Nouveautés

* **Cantines:** nouveaux champs pour stocker le nom et l'id des PAT ([#5362](https://github.com/betagouv/ma-cantine/issues/5362)) ([94c5e56](https://github.com/betagouv/ma-cantine/commit/94c5e563f01383c6a771279adfe9f10ed8b59e40))
* **DataGouv:** méthode pour récupérer les PAT depuis l'API ([#5365](https://github.com/betagouv/ma-cantine/issues/5365)) ([3a9b0dd](https://github.com/betagouv/ma-cantine/commit/3a9b0ddbb4657b7602f31b128fc60267b4440ac0))
* **Plan du site:** migration de la page vers vue3 ([#5389](https://github.com/betagouv/ma-cantine/issues/5389)) ([d7492c5](https://github.com/betagouv/ma-cantine/commit/d7492c5d032fd0c65e573f177d7de8c712c78a4c))
* **Télédéclaration:** 1 TD par cantine ([#5403](https://github.com/betagouv/ma-cantine/issues/5403)) ([f37b951](https://github.com/betagouv/ma-cantine/commit/f37b951d13099b74ca20d1217fbc7653f361a9dc))


### Améliorations

* **ETL:** Ajout prefetch sur le queryset ([#5401](https://github.com/betagouv/ma-cantine/issues/5401)) ([4a746f2](https://github.com/betagouv/ma-cantine/commit/4a746f23a9e8677ce39e63976b60134b7129475a))
* **Pages du footer:** homogénéise l'affichage entre les pages ([#5391](https://github.com/betagouv/ma-cantine/issues/5391)) ([bb6e3fa](https://github.com/betagouv/ma-cantine/commit/bb6e3fa732edb7a761550a71ecb27f7eabfac52b))
* **Télédéclaration:** pour 2021 et 2022, enrichir les cantines de leur département & région ([#5405](https://github.com/betagouv/ma-cantine/issues/5405)) ([08f81ec](https://github.com/betagouv/ma-cantine/commit/08f81ec287f88e2bcedbcc5243da4828d9c379a1))


### Corrections (bugs, typos...)

* **Gestion des cookies:** corrige les liens cassés ou non présents dans les footer ([#5388](https://github.com/betagouv/ma-cantine/issues/5388)) ([eddbc48](https://github.com/betagouv/ma-cantine/commit/eddbc48af0776c809032c78d4917abb3b9392d92))
* **Mesures de notre impact:** supprime la page obsolète ([#5390](https://github.com/betagouv/ma-cantine/issues/5390)) ([8ce35ec](https://github.com/betagouv/ma-cantine/commit/8ce35ec6fa1e09c892ce410a228e66b1ef8fb467))


### Technique

* **ETL:** Suite transfert de transform() pour TeledeclarationAnalysis ([#5384](https://github.com/betagouv/ma-cantine/issues/5384)) ([a336e33](https://github.com/betagouv/ma-cantine/commit/a336e3396fcac651dbfa79e168d69925c6d8b314))
* **Pre-commit:** mise à jour des plugins utilisés pour les vérifications ([#5400](https://github.com/betagouv/ma-cantine/issues/5400)) ([0bb8875](https://github.com/betagouv/ma-cantine/commit/0bb8875d67b40523afe9677dfdd3c4c2742dde05))
* **Vue3:** mise à jour des packages ([#5404](https://github.com/betagouv/ma-cantine/issues/5404)) ([bbcd5f1](https://github.com/betagouv/ma-cantine/commit/bbcd5f183c2e91611d104b48d85a45f8e7f21104))

## [2025.18.1](https://github.com/betagouv/ma-cantine/compare/v2025.18.0...v2025.18.1) (2025-05-28)


### Améliorations

* **ETL:** Affiner le scope des fonctions d'export ([#5374](https://github.com/betagouv/ma-cantine/issues/5374)) ([c366fcf](https://github.com/betagouv/ma-cantine/commit/c366fcf9b06d264caaa64616aa2f6d372d55f3fe))
* **Metabase:** Cantines: ne plus renvoyer 'inconnu' quand le champ est vide (modele eco, type gestion, type prod, min tutelle) ([#5345](https://github.com/betagouv/ma-cantine/issues/5345)) ([2965066](https://github.com/betagouv/ma-cantine/commit/2965066b1fbd1062024c9e2a9317fde6e2cd6858))


### Corrections (bugs, typos...)

* **ETL:** corrige une typo dans la tâche d'export quotidien ([#5382](https://github.com/betagouv/ma-cantine/issues/5382)) ([1c9ef28](https://github.com/betagouv/ma-cantine/commit/1c9ef2841d66ce67504176186cec4fedd63a6715))
* **ETL:** Vérifier existence colonne pour calcul cout denrees ([#5370](https://github.com/betagouv/ma-cantine/issues/5370)) ([3124ed1](https://github.com/betagouv/ma-cantine/commit/3124ed11f950296cf519db2ac04bc295b6f29807))
* **Gaspillage alimentaire:** corrige condition pour une valeur vide ([#5387](https://github.com/betagouv/ma-cantine/issues/5387)) ([7f4b09a](https://github.com/betagouv/ma-cantine/commit/7f4b09a2913b85b8b61bd538630fc6f0094b2b63))
* **Gaspillage alimentaire:** le graphique "part de comestible" ne s'affiche pas si un des totaux mesuré est égale à zéro ([#5385](https://github.com/betagouv/ma-cantine/issues/5385)) ([d7ba37c](https://github.com/betagouv/ma-cantine/commit/d7ba37cb0fa116180f5428ffea91105083cc309a))
* **Geo Bot:** rajoute les départements et régions d'outre-mer manquants ([#5369](https://github.com/betagouv/ma-cantine/issues/5369)) ([eca431a](https://github.com/betagouv/ma-cantine/commit/eca431adb6d63beb4919307d3016d27668873c93))
* **Synthèse approvisionnement:** la valeur bio est renseignée à vide au lieu de zéro ([#5386](https://github.com/betagouv/ma-cantine/issues/5386)) ([880455e](https://github.com/betagouv/ma-cantine/commit/880455eae2c24ac92447b9e6b7b0eb1cd2eafd39))


### Documentation

* **Geo Bot:** documenter comment nous gérons les données géographiques ([#5377](https://github.com/betagouv/ma-cantine/issues/5377)) ([21f3f7f](https://github.com/betagouv/ma-cantine/commit/21f3f7f33feb3a41abf6c5063cfea75a5e0ab27d))
* **Open Data:** corrige quelques typos dans la doc du schéma ([#5372](https://github.com/betagouv/ma-cantine/issues/5372)) ([2a58141](https://github.com/betagouv/ma-cantine/commit/2a5814167f31a4e07fd216f46fd8986fd767906f))


### Technique

* **DataGouv:** fichier dédié pour intéragir avec l'API ([#5363](https://github.com/betagouv/ma-cantine/issues/5363)) ([c26cee6](https://github.com/betagouv/ma-cantine/commit/c26cee67a7187d681de13e9ce6c940165e34767c))
* **ETL:** Factoriser la méthode extract_dataset()  ([#5376](https://github.com/betagouv/ma-cantine/issues/5376)) ([9c40c6e](https://github.com/betagouv/ma-cantine/commit/9c40c6ee9202bfdc3e786a6e879c09f2dcdeadc2))
* **ETL:** Remplacer l'extraction des requêtes TD par queryset/serializer au lieu de pandas ([#5378](https://github.com/betagouv/ma-cantine/issues/5378)) ([9bc7593](https://github.com/betagouv/ma-cantine/commit/9bc7593bfaea1200f789b257e2652eb2a709ef9f))
* **ETL:** Transférer la transformation des colonnes caractéristiques cantines dans le serializer AnalysisTeledeclaration ([#5383](https://github.com/betagouv/ma-cantine/issues/5383)) ([53dad12](https://github.com/betagouv/ma-cantine/commit/53dad12c22b5bacd6c4f813b433b289e8990f2cb))
* **ETL:** Utilisation d'un queryset à la place de pandas pour recuperer les TD historiques ([#5375](https://github.com/betagouv/ma-cantine/issues/5375)) ([6b6cfa2](https://github.com/betagouv/ma-cantine/commit/6b6cfa2e1013621432439161ee2e13789a421c19))
* **Geo Bot:** avoir les résultats des tâches dans l'admin ([#5381](https://github.com/betagouv/ma-cantine/issues/5381)) ([172851a](https://github.com/betagouv/ma-cantine/commit/172851a254c2887a5e2a693a08f6acb37a40c4ed))
* **Geo Bot:** bouger la logique dans une fonction dédiée pour pouvoir l'appeler d'ailleurs ([#5380](https://github.com/betagouv/ma-cantine/issues/5380)) ([82f024d](https://github.com/betagouv/ma-cantine/commit/82f024d9e56a8a8f8706273ce68a3a89350ff16c))
* **Geo Bot:** évite de sauvegarder la cantine si aucun changement n'a été effectué ([#5371](https://github.com/betagouv/ma-cantine/issues/5371)) ([b7acbe3](https://github.com/betagouv/ma-cantine/commit/b7acbe313e2dbfff1bd0006af4ead52044d4d998))
* **Geo Bot:** récupérer seulement le code Insee à partir du Siret ([#5379](https://github.com/betagouv/ma-cantine/issues/5379)) ([52a5934](https://github.com/betagouv/ma-cantine/commit/52a593490b6ffa49c6edae43d7682d3bda5f725c))

## [2025.18.0](https://github.com/betagouv/ma-cantine/compare/v2025.17.0...v2025.18.0) (2025-05-22)


### Nouveautés

* **ETL:** Commande de comparaison de deux versions d'un jeu de données ([#5367](https://github.com/betagouv/ma-cantine/issues/5367)) ([0fc255a](https://github.com/betagouv/ma-cantine/commit/0fc255a8e02e5b1eac90387fa0ec09d61a699720))


### Améliorations

* **ETL:** Versionner le jeu de données analysis des TD ([#5364](https://github.com/betagouv/ma-cantine/issues/5364)) ([c60afc2](https://github.com/betagouv/ma-cantine/commit/c60afc2810101b8bab2872f2c2f3342a376b5ee2))


### Corrections (bugs, typos...)

* **Geo Bot:** certains départements n'ont pas de régions (e.g. 988) ([#5366](https://github.com/betagouv/ma-cantine/issues/5366)) ([acf476f](https://github.com/betagouv/ma-cantine/commit/acf476f83b9ee3dfcd9a00d19b0558df3a47cdb9))

## [2025.17.0](https://github.com/betagouv/ma-cantine/compare/v2025.16.0...v2025.17.0) (2025-05-21)


### Nouveautés

* **Cantines:** nouveau champ epci_lib pour stocker le libellé de l'EPCI ([#5349](https://github.com/betagouv/ma-cantine/issues/5349)) ([afe6996](https://github.com/betagouv/ma-cantine/commit/afe6996b629c4cae0f792586eee8ffd3ae4bedb3))
* **Cantines:** nouveau champs department_lib & region_lib pour stocker le libellé des Départements & Régions ([#5351](https://github.com/betagouv/ma-cantine/issues/5351)) ([ad36314](https://github.com/betagouv/ma-cantine/commit/ad363148438b13d4315c113cbf4c951bea52d130))
* **Geo Bot:** Cantines: remplir les nouveaux champs grâce à l'API Découpage Administratif ([#5358](https://github.com/betagouv/ma-cantine/issues/5358)) ([7bf6716](https://github.com/betagouv/ma-cantine/commit/7bf67161552f1460fdb38239da50d51926630b68))


### Améliorations

* **Geo Bot:** Cantines: prendre seulement le code INSEE comme pivot (ignorer le code postal) ([#5354](https://github.com/betagouv/ma-cantine/issues/5354)) ([c558096](https://github.com/betagouv/ma-cantine/commit/c55809600b2768e1a2d00cc2a53a282e6390b57a))
* **Geo Bot:** Cantines: récupérer l'epci si il est manquant ([#5348](https://github.com/betagouv/ma-cantine/issues/5348)) ([05e8020](https://github.com/betagouv/ma-cantine/commit/05e8020c1aacdb6a16d4e2ed4311a1fdf0a1c236))


### Corrections (bugs, typos...)

* **Geo Bot:** change la requête pour inclure les codes INSEE des arrondissements des villes de Paris, Lyon & Marseille ([#5361](https://github.com/betagouv/ma-cantine/issues/5361)) ([a355c73](https://github.com/betagouv/ma-cantine/commit/a355c7344617eaabfeb774997def28fc5ff0ea06))


### Technique

* **API Decoupage Administratif:** bouger la logique de transformation vers un seul fichier ([#5357](https://github.com/betagouv/ma-cantine/issues/5357)) ([995e76a](https://github.com/betagouv/ma-cantine/commit/995e76a4d3e0b5cb875df2b278e8abf0d523d624))
* **Geo Bot:** Cantines: mieux filtrer sur les champs manquants à remplir ([#5355](https://github.com/betagouv/ma-cantine/issues/5355)) ([b3e3880](https://github.com/betagouv/ma-cantine/commit/b3e3880de8c179545fe9cd36b2140daf540e17d8))
* **Open Data:** utiliser les nouveaux champ Canteen epci & epci_lib au lieu de le récupérer via API ([#5347](https://github.com/betagouv/ma-cantine/issues/5347)) ([951338c](https://github.com/betagouv/ma-cantine/commit/951338cf17279e49a8c36ac7f3b724a59091852d))

## [2025.16.0](https://github.com/betagouv/ma-cantine/compare/v2025.15.0...v2025.16.0) (2025-05-14)


### Nouveautés

* **Données personnelles:** migration de la page en vue3 ([#5342](https://github.com/betagouv/ma-cantine/issues/5342)) ([717c06b](https://github.com/betagouv/ma-cantine/commit/717c06be2a60da6048b9b26ed1987c6505783f3f))


### Améliorations

* **Imports:** Cantines: utilise le libellé complet du ministère de tutelle (au lieu du nom interne) ([#5343](https://github.com/betagouv/ma-cantine/issues/5343)) ([778fabd](https://github.com/betagouv/ma-cantine/commit/778fabd3fef681c67767f6f4cbb1b99b2bb8da37))
* **Open Data:** afficher le libellé complet du ministère de tutelle des cantines (au lieu du nom interne) ([#5339](https://github.com/betagouv/ma-cantine/issues/5339)) ([51f9134](https://github.com/betagouv/ma-cantine/commit/51f9134c0ba275111476711793fddde57fb69206))


### Technique

* **Open Data:** ajout de tests dans l'ETL ([#5341](https://github.com/betagouv/ma-cantine/issues/5341)) ([2bff8b5](https://github.com/betagouv/ma-cantine/commit/2bff8b51cad9269ae2f89c95c838aa5022118d31))

## [2025.15.0](https://github.com/betagouv/ma-cantine/compare/v2025.14.8...v2025.15.0) (2025-05-13)


### Nouveautés

* **Cantines:** nouveau champ epci ([#5333](https://github.com/betagouv/ma-cantine/issues/5333)) ([175b2c0](https://github.com/betagouv/ma-cantine/commit/175b2c00dfd9896be78c76816089694223ad3929))


### Améliorations

* **Metabase:** ajout du nouveau champ Canteen.epci dans l'export ([#5337](https://github.com/betagouv/ma-cantine/issues/5337)) ([17f1945](https://github.com/betagouv/ma-cantine/commit/17f1945206a38100a18589cb49b82c01116ea239))
* **Metabase:** Cantines: afficher la valeur du ministère de tutelle (au lieu du champ en DB) ([#5329](https://github.com/betagouv/ma-cantine/issues/5329)) ([ba447c8](https://github.com/betagouv/ma-cantine/commit/ba447c8fa478e66087a2ab5df043af78c8fa3bcc))
* **Recherche:** réduit le temps de chargement de la page (30 -&gt; 15) et indique aux utilisateurs une temporalité ([#5340](https://github.com/betagouv/ma-cantine/issues/5340)) ([892d00a](https://github.com/betagouv/ma-cantine/commit/892d00a791beda6dad6280407efde4860e41511a))


### Corrections (bugs, typos...)

* **Metabase:** Corriger la colonne objectif_zone_geo ([#5332](https://github.com/betagouv/ma-cantine/issues/5332)) ([6a209e4](https://github.com/betagouv/ma-cantine/commit/6a209e46cf04785b3869216c8e28a21c94833679))
* **Recherche:** augmente le nombre de cantine renvoyées par page (3 -&gt; 30) ([#5338](https://github.com/betagouv/ma-cantine/issues/5338)) ([b7a770a](https://github.com/betagouv/ma-cantine/commit/b7a770ae71347bcc566adcf50c430f0c038886d6))


### Technique

* **API Adresse:** gérer tous les appels à l'API dans un même fichier ([#5335](https://github.com/betagouv/ma-cantine/issues/5335)) ([1202c41](https://github.com/betagouv/ma-cantine/commit/1202c412c76c62d3f69219084466f7bb2a4c6a26))
* **API Decoupage Administratif:** nouveau fichier pour centraliser les appels à cet API externe ([#5336](https://github.com/betagouv/ma-cantine/issues/5336)) ([8e246d5](https://github.com/betagouv/ma-cantine/commit/8e246d5de107d64944a1557ab55f8b8b1c13ad5e))
* **API Recherche Entreprise:** renvoyer aussi l'EPCI et la region ([#5334](https://github.com/betagouv/ma-cantine/issues/5334)) ([ccaed00](https://github.com/betagouv/ma-cantine/commit/ccaed001ba853f18f3579c154a201a4450e5c68d))
* **Secteurs:** bouge le filtrage SPE dans une queryset dédiée ([#5330](https://github.com/betagouv/ma-cantine/issues/5330)) ([5d8bded](https://github.com/betagouv/ma-cantine/commit/5d8bded322fd57ebd914b6bc53b5ef6f9e5f98ef))

## [2025.14.8](https://github.com/betagouv/ma-cantine/compare/v2025.14.7...v2025.14.8) (2025-05-07)


### Corrections (bugs, typos...)

* **Badges:** homogénisation de l'affichage des badges pour les CSAT avec des CC en déclaration complète ([#5302](https://github.com/betagouv/ma-cantine/issues/5302)) ([6a81163](https://github.com/betagouv/ma-cantine/commit/6a81163c409fe94234f2a3ba1acd0e65b559c7f2))
* **Cantines:** répare la migration qui remplit l'historique du creation_source. ref [#5325](https://github.com/betagouv/ma-cantine/issues/5325) ([c9a935b](https://github.com/betagouv/ma-cantine/commit/c9a935b52daaa070d8953956e831e007554986ed))
* **GeoBot:** Augmenter la valeur du Geolocation Bot Attempt ([#5324](https://github.com/betagouv/ma-cantine/issues/5324)) ([1762093](https://github.com/betagouv/ma-cantine/commit/17620939ea747dd8e7f4fd88d27337f9c543e1b8))
* **Télédéclaration:** simplifie la vérification des données d'approvisionnement en utilisant l'api ([#5303](https://github.com/betagouv/ma-cantine/issues/5303)) ([6cde131](https://github.com/betagouv/ma-cantine/commit/6cde1314c2606a771461ebee429a65ed91b8eb6d))
* **Tests:** fige les dates des tests dans une période où la télédéclaration est permise ([#5323](https://github.com/betagouv/ma-cantine/issues/5323)) ([d74121f](https://github.com/betagouv/ma-cantine/commit/d74121fac5e6880bd32cc77ef85e727f5186c6c8))


### Documentation

* **Open-Data:** Rectifier ressource -&gt; dataset ([#5295](https://github.com/betagouv/ma-cantine/issues/5295)) ([3f97334](https://github.com/betagouv/ma-cantine/commit/3f97334345124bf921b9af15d6b594f93eba6ece))


### Technique

* **Achats:** source de création: enlève une property obsolète ([#5322](https://github.com/betagouv/ma-cantine/issues/5322)) ([0d5a16e](https://github.com/betagouv/ma-cantine/commit/0d5a16e906f5524e46409640947aabe9424b0b66))
* **Achats:** source de création: script pour remplir (une partie de) l'historique ([#5321](https://github.com/betagouv/ma-cantine/issues/5321)) ([8ba9796](https://github.com/betagouv/ma-cantine/commit/8ba9796172b798608ca2a8abf6c4ebf48be3ac19))
* **Cantines:** source de création: script pour remplir (une partie de) l'historique ([#5325](https://github.com/betagouv/ma-cantine/issues/5325)) ([7226bc0](https://github.com/betagouv/ma-cantine/commit/7226bc0a74b54b013ff208bcc3bd30753c308a13))
* **deps:** bump django-extensions from 3.2.3 to 4.1 ([#5314](https://github.com/betagouv/ma-cantine/issues/5314)) ([11c72cb](https://github.com/betagouv/ma-cantine/commit/11c72cb6a60346bc80dff7b6c11202a719d0f6e4))
* **Diagnostics:** source de création: script pour remplir (une partie de) l'historique ([#5326](https://github.com/betagouv/ma-cantine/issues/5326)) ([5fd8ff2](https://github.com/betagouv/ma-cantine/commit/5fd8ff261f2a1dda822b6d72bb60b1d6604c773e))

## [2025.14.7](https://github.com/betagouv/ma-cantine/compare/v2025.14.6...v2025.14.7) (2025-04-29)


### Améliorations

* **Achats:** Renomme la famille Boulangerie/Pâtisserie (ajoute 'surgelées') ([#5294](https://github.com/betagouv/ma-cantine/issues/5294)) ([f532785](https://github.com/betagouv/ma-cantine/commit/f532785ae306a15ce28091189f65a1b53152ab17))
* **Cantines:** Admin: cacher la colonne 'Visible au public' dans la vue liste. L'afficher dans la vue détails. ([#5288](https://github.com/betagouv/ma-cantine/issues/5288)) ([989f207](https://github.com/betagouv/ma-cantine/commit/989f207e598309d3e7e1574c7b84cdf3ad6369e9))
* **Cantines:** Ministères de tutelle: supprimer l'option 'Outre-mer' ([#5298](https://github.com/betagouv/ma-cantine/issues/5298)) ([41b5e61](https://github.com/betagouv/ma-cantine/commit/41b5e6104a35a11f7f550178ed84cffd260ca3a9))


### Technique

* **Celery:** modifier la configuration pour avoir le nom de la tâche ([#5297](https://github.com/betagouv/ma-cantine/issues/5297)) ([4b7bf88](https://github.com/betagouv/ma-cantine/commit/4b7bf88440e0d116b9871f137bc4d5f7d48e85f7))
* **Source de création:** renommer la source TUNNEL en APP ([#5300](https://github.com/betagouv/ma-cantine/issues/5300)) ([dcc1ddd](https://github.com/betagouv/ma-cantine/commit/dcc1ddddde15b453a7b1fe52e9c5fead7d83a11d))

## [2025.14.6](https://github.com/betagouv/ma-cantine/compare/v2025.14.5...v2025.14.6) (2025-04-24)


### Améliorations

* **Cantines:** Admin: nouvelle colonne "Siret (ou Siren)" ([#5286](https://github.com/betagouv/ma-cantine/issues/5286)) ([5348b21](https://github.com/betagouv/ma-cantine/commit/5348b21415b05a12f5ed9b578a1dbb64b3c3ce0e))
* **Cantines:** Ministères de tutelle: supprimer l'option 'Autre' ([#5291](https://github.com/betagouv/ma-cantine/issues/5291)) ([d2e76a4](https://github.com/betagouv/ma-cantine/commit/d2e76a4949617e0fac46a9a2ad6fe5f93a28c870))


### Corrections (bugs, typos...)

* **Open-Data:** Corriger la mise à jour d'explore (NECESSITE MAJ ENV VAR) ([#5292](https://github.com/betagouv/ma-cantine/issues/5292)) ([002ffb0](https://github.com/betagouv/ma-cantine/commit/002ffb0998eaf6c24edea0b10547d2b3900074c2))


### Technique

* **Achats:** stocker la source de création (API, IMPORT, ADMIN, TUNNEL) ([#5293](https://github.com/betagouv/ma-cantine/issues/5293)) ([7fbbda2](https://github.com/betagouv/ma-cantine/commit/7fbbda2645f108d63dca4eeb4812a3ff94e43b5c))
* **Cantines:** Script pour supprimer une liste de cantines ([#5289](https://github.com/betagouv/ma-cantine/issues/5289)) ([513833a](https://github.com/betagouv/ma-cantine/commit/513833abfc8ad6aa6b332966dabc4c0bf2c9a500))
* **Cantines:** stocker la source de création (API, IMPORT, ADMIN, TUNNEL) ([#5290](https://github.com/betagouv/ma-cantine/issues/5290)) ([b0be3f4](https://github.com/betagouv/ma-cantine/commit/b0be3f438101724768ea27ab5d766e9888a562e4))
* **Diagnostic:** nouvelles sources de création (API, IMPORT, ADMIN) ([#5218](https://github.com/betagouv/ma-cantine/issues/5218)) ([dfe05ce](https://github.com/betagouv/ma-cantine/commit/dfe05cea79f1bcb147db726e4736825704941c3c))
* **Télédéclaration:** enlève le check doublonné sur l'unicité de la TD par cantine et par année ([#5285](https://github.com/betagouv/ma-cantine/issues/5285)) ([6183eb7](https://github.com/betagouv/ma-cantine/commit/6183eb79f6673fbccfad14ef3dc7c51044efc306))
* **Tests:** Ajouter explicitement le manager lors de l'appel à CanteenFactory ([#5267](https://github.com/betagouv/ma-cantine/issues/5267)) ([77834ab](https://github.com/betagouv/ma-cantine/commit/77834abec6e9a04e9796c77c45b586b2f7404698))

## [2025.14.5](https://github.com/betagouv/ma-cantine/compare/v2025.14.4...v2025.14.5) (2025-04-18)


### Corrections (bugs, typos...)

* **Badge:** ajoute le champ secteurs aux champs obligatoires pour télédéclarer ([#5279](https://github.com/betagouv/ma-cantine/issues/5279)) ([164227d](https://github.com/betagouv/ma-cantine/commit/164227d5d7c6efd2982b162d7be962044ce57007))
* **Cantines:** Actions: typo dans le nom d'une des actions ([#5283](https://github.com/betagouv/ma-cantine/issues/5283)) ([fcf478e](https://github.com/betagouv/ma-cantine/commit/fcf478e71e22eb14a7f0da24e82b640d344c30c1))
* **Teledeclaration:** Gérer le cas des TD sans appro pour le calcul du cout denrees ([#5282](https://github.com/betagouv/ma-cantine/issues/5282)) ([9a5c039](https://github.com/betagouv/ma-cantine/commit/9a5c03994d67b66ea7e7199b626d80dd428091d2))


### Technique

* **Diagnostic:** wording: corrige un 'complet' (remplacé par 'détaillé') oublié ([#5281](https://github.com/betagouv/ma-cantine/issues/5281)) ([eac7ab0](https://github.com/betagouv/ma-cantine/commit/eac7ab0ed5dda4ae6828307faaf58298ebe6b2b9))

## [2025.14.4](https://github.com/betagouv/ma-cantine/compare/v2025.14.3...v2025.14.4) (2025-04-17)


### Corrections (bugs, typos...)

* **Campagne de correction:** corrige le nombre de télédéclarations en masse disponibles ([#5278](https://github.com/betagouv/ma-cantine/issues/5278)) ([397244f](https://github.com/betagouv/ma-cantine/commit/397244f7583599382a5a9e4165ee24059fcc8e29))
* **Campagne de correction:** ne pas afficher les boutons "télédéclarer" si aucun bilan n'a été déclaré ([#5277](https://github.com/betagouv/ma-cantine/issues/5277)) ([554c14b](https://github.com/betagouv/ma-cantine/commit/554c14bcfdd7d159f57d21f0e0d576f3ed179a35))


### Technique

* **Campagne de correction:** Intégrer les TD crées lors de la campagne de correction dans le queryset données officielles ([#5269](https://github.com/betagouv/ma-cantine/issues/5269)) ([b03784b](https://github.com/betagouv/ma-cantine/commit/b03784b9721d04d4e73b3f4c9fb25f36c2190513))
* **Diagnostic:** homogénéiser le nommage de COMPLETE en 'détaillée' (au lieu de 'complète') ([#5259](https://github.com/betagouv/ma-cantine/issues/5259)) ([d63a92c](https://github.com/betagouv/ma-cantine/commit/d63a92c80bf4ac4b27e142d324dc2ed4b08a98cd))
* **Télédéclaration:** créer une méthode dédiée pour annuler une TD ([#5273](https://github.com/betagouv/ma-cantine/issues/5273)) ([70add4e](https://github.com/betagouv/ma-cantine/commit/70add4e397be86708093e7b728d3e4554a85ab8d))
* **Télédéclaration:** la méthode create_from_diagnostic ne doit servir qu'à submit ([#5275](https://github.com/betagouv/ma-cantine/issues/5275)) ([91eebd7](https://github.com/betagouv/ma-cantine/commit/91eebd72ee697768873cd4fed21b9c686cec04f5))
* **Télédéclaration:** Script pour re-TD une liste de cantines pour une année donnée ([#5276](https://github.com/betagouv/ma-cantine/issues/5276)) ([d10e4ca](https://github.com/betagouv/ma-cantine/commit/d10e4cab5688efe80f305e3bcedcff5cfa84b795))

## [2025.14.3](https://github.com/betagouv/ma-cantine/compare/v2025.14.2...v2025.14.3) (2025-04-14)


### Corrections (bugs, typos...)

* **Badge:** Corrige les erreurs d'affichage du badge NEUTRAL ([#5271](https://github.com/betagouv/ma-cantine/issues/5271)) ([1750780](https://github.com/betagouv/ma-cantine/commit/1750780bf4de202bdd82e66a7a7899400efeebc3))
* **Campagne de correction:** autoriser les cantines qui ont fait une correction à re-télédéclarer ([#5270](https://github.com/betagouv/ma-cantine/issues/5270)) ([ee175c0](https://github.com/betagouv/ma-cantine/commit/ee175c04a811e01be020652fea4843fe876506a6))


### Technique

* **Cantines:** action: mieux gérer le cas des cantines qui ont une TD avant la campagne de correction ([#5268](https://github.com/betagouv/ma-cantine/issues/5268)) ([439f56d](https://github.com/betagouv/ma-cantine/commit/439f56db1e205c24414bd22d0a394826893d6833))

## [2025.14.2](https://github.com/betagouv/ma-cantine/compare/v2025.14.1...v2025.14.2) (2025-04-11)


### Corrections (bugs, typos...)

* **Sur Mon Territoire:** Renommer diagnostics count en teledeleclaration count ([#5265](https://github.com/betagouv/ma-cantine/issues/5265)) ([21c9e7c](https://github.com/betagouv/ma-cantine/commit/21c9e7c3da4d250705b45a1b2b09ed1badbc7852))

## [2025.14.1](https://github.com/betagouv/ma-cantine/compare/v2025.14.0...v2025.14.1) (2025-04-11)


### Corrections (bugs, typos...)

* **Statistiques:** Filter les TD dont les valeurs totales d achats sont arrondies à 0 ([#5262](https://github.com/betagouv/ma-cantine/issues/5262)) ([f8fb98f](https://github.com/betagouv/ma-cantine/commit/f8fb98f183feee63445009640985ac984c41fdf5))


### Documentation

* **README:** mise à jour des liens. Ajout de la migration vue3 ([#5260](https://github.com/betagouv/ma-cantine/issues/5260)) ([38aa025](https://github.com/betagouv/ma-cantine/commit/38aa0256f2c52f2cca537078431dc47797050550))


### Technique

* **Dates de campagnes:** renommer les variables d'env avec OVERRIDE pour être d'avantage explicite ([#5261](https://github.com/betagouv/ma-cantine/issues/5261)) ([ceabca4](https://github.com/betagouv/ma-cantine/commit/ceabca491abe2346357970b2e50a4867f740d3bd))
* **Tests:** Rendre déterministe des test liés à la cantines ([#5264](https://github.com/betagouv/ma-cantine/issues/5264)) ([21767dd](https://github.com/betagouv/ma-cantine/commit/21767dd09f2217efb298c280588da688b280c36f))

## [2025.14.0](https://github.com/betagouv/ma-cantine/compare/v2025.13.0...v2025.14.0) (2025-04-11)


### Nouveautés

* **Tableau de bord:** affiche dans la vue liste des cantines un message pour modifier son bilan ([#5247](https://github.com/betagouv/ma-cantine/issues/5247)) ([8267983](https://github.com/betagouv/ma-cantine/commit/82679833a519a05116bf78fc8e23ca9f7eff85d1))
* **Tableau de bord:** affiche les badges dans le tableau de actions ([#5245](https://github.com/betagouv/ma-cantine/issues/5245)) ([b854532](https://github.com/betagouv/ma-cantine/commit/b854532f1f9bd0c4c3045376f97ef64a4cd72812))


### Améliorations

* **Bandeau de communication:** mise à jour du texte pour informer sur la campagne de correction ([#5258](https://github.com/betagouv/ma-cantine/issues/5258)) ([ab53493](https://github.com/betagouv/ma-cantine/commit/ab53493608b85809487401e545c08d84786a7f50))
* **Télédéclaration:** autoriser la TD pendant la campagne de correction (seulement si une TD a été créé pendant la campagne de TD) ([#5256](https://github.com/betagouv/ma-cantine/issues/5256)) ([3d8fb4e](https://github.com/betagouv/ma-cantine/commit/3d8fb4eb543e1dd4b0366596eb4a6646c0121f13))
* **Télédéclaration:** utiliser les Dates de campagnes pour autoriser la création et l'annulation ([#5253](https://github.com/betagouv/ma-cantine/issues/5253)) ([59f06bc](https://github.com/betagouv/ma-cantine/commit/59f06bcba5964f8f8bb3f6db8999285f18d0e42b))


### Corrections (bugs, typos...)

* **Badge:** change la couleur du badge "Bilan non télédéclaré" de rouge à gris ([#5250](https://github.com/betagouv/ma-cantine/issues/5250)) ([ff94770](https://github.com/betagouv/ma-cantine/commit/ff9477077edea1d2d0a0bb9227d7e668e5212f13))
* **Tableau de bord:** homogénéise le badge affiché de la cantine en vue liste ou carte ([#5248](https://github.com/betagouv/ma-cantine/issues/5248)) ([e3a6510](https://github.com/betagouv/ma-cantine/commit/e3a6510efaf55ce8daffd13869c333a64a477103))
* **Teledeclaration:** Se baser sur les Teledeclaration et plus les Diagnostics afin d'extraire les données officielles ([#5246](https://github.com/betagouv/ma-cantine/issues/5246)) ([d96a0df](https://github.com/betagouv/ma-cantine/commit/d96a0dffbb05f045ba15e4321be8fa0504779e10))


### Technique

* **Cantines:** rajouter des champs dans CanteenActionsSerializer ([#5252](https://github.com/betagouv/ma-cantine/issues/5252)) ([281f93f](https://github.com/betagouv/ma-cantine/commit/281f93fe68efc42357b759c344b491aa51fcd489))
* **Cantines:** supprime le composant CentralKitchenCard qui faisait doublon ([#5251](https://github.com/betagouv/ma-cantine/issues/5251)) ([a0bf24d](https://github.com/betagouv/ma-cantine/commit/a0bf24de73dac465db0bdf7a31f3e83b770b6369))
* **Dates de campagnes:** Pas besoin de fournir l'année. Ajout de tests. ([#5254](https://github.com/betagouv/ma-cantine/issues/5254)) ([81b77b7](https://github.com/betagouv/ma-cantine/commit/81b77b7ba5d6ad5b86f47309f2bbf0bae78804f8))
* **Statistics:** enlever certaines stats non utilisées (et fausses) ([#5257](https://github.com/betagouv/ma-cantine/issues/5257)) ([eb08548](https://github.com/betagouv/ma-cantine/commit/eb085481fe56bd3410451610495087b72939a065))
* **Télédéclaration:** réorganise les tests (1 class par endpoint) ([#5255](https://github.com/betagouv/ma-cantine/issues/5255)) ([d30fd8c](https://github.com/betagouv/ma-cantine/commit/d30fd8cee6f844893a86ebb46cdc97a609bcf1e8))

## [2025.13.0](https://github.com/betagouv/ma-cantine/compare/v2025.12.1...v2025.13.0) (2025-04-08)


### Nouveautés

* **Bandeau de communication:** mise à jour du texte pour informer sur la campagne de correction ([#5244](https://github.com/betagouv/ma-cantine/issues/5244)) ([a3d314c](https://github.com/betagouv/ma-cantine/commit/a3d314c3d1a17d3cd5d7fa52bbce4420d066db8c))
* **Campagne de correction:** affiche le bouton de modification si la campagne de correction est ouverte ([#5243](https://github.com/betagouv/ma-cantine/issues/5243)) ([ff76a56](https://github.com/betagouv/ma-cantine/commit/ff76a56b91d9efa7052046a68f8da696374f0366))
* **Campagne de correction:** création d'un bandeau dédié pour les campagnes de télédéclaration et de correction ([#5237](https://github.com/betagouv/ma-cantine/issues/5237)) ([0d684c0](https://github.com/betagouv/ma-cantine/commit/0d684c0bd3cd7fe969c17979bff3cbc2490b3164))
* **Dates de campagnes:** API: nouvel endpoint pour récupérer les dates d'une campagne par son année ([#5238](https://github.com/betagouv/ma-cantine/issues/5238)) ([5c48e73](https://github.com/betagouv/ma-cantine/commit/5c48e73adb328c327f519da350d11d63dd43db05))


### Améliorations

* **Cantines:** nouveau badge 'Bilan non télédéclaré' pour indiquer que la cantine n'a pas TD (si en dehors des dates de campagne) ([#5242](https://github.com/betagouv/ma-cantine/issues/5242)) ([3dc356b](https://github.com/betagouv/ma-cantine/commit/3dc356b9cca8f50dffc47a858af072cb5d2bf426))

## [2025.12.1](https://github.com/betagouv/ma-cantine/compare/v2025.12.0...v2025.12.1) (2025-04-07)


### Corrections (bugs, typos...)

* **Teledeclaration:** Ajout somme integer et null sur ligne manquante ([#5239](https://github.com/betagouv/ma-cantine/issues/5239)) ([fad0204](https://github.com/betagouv/ma-cantine/commit/fad0204bf12960c254200485b99a4541c4ee0752))

## [2025.12.0](https://github.com/betagouv/ma-cantine/compare/v2025.11.10...v2025.12.0) (2025-04-07)


### Nouveautés

* **Dates de campaignes:** API: nouvel endpoint pour récupérer toutes les campagnes ([#5234](https://github.com/betagouv/ma-cantine/issues/5234)) ([b123a1e](https://github.com/betagouv/ma-cantine/commit/b123a1ed6d76286ebccd1d62bc9c9b821fe069ec))
* **Foire aux questions:** mise à jour de la page et migration vers vue3 ([#5228](https://github.com/betagouv/ma-cantine/issues/5228)) ([68ff740](https://github.com/betagouv/ma-cantine/commit/68ff740a93611e8e32439a62337a2c68645f82f4))


### Corrections (bugs, typos...)

* **Dates de campagnes:** répare les quelques tests qui cassent suite à la fin de la campagne ([#5230](https://github.com/betagouv/ma-cantine/issues/5230)) ([6149e4f](https://github.com/betagouv/ma-cantine/commit/6149e4f441f81052dde0572d34717b6909b434fb))
* **Foire aux questions:** corrige erreur lors du build dû à l'asset introuvable par vite ([#5232](https://github.com/betagouv/ma-cantine/issues/5232)) ([62b77b8](https://github.com/betagouv/ma-cantine/commit/62b77b8986b8bd6655a9948eea9db4ca104f8722))
* **Teledeclaration:** Une somme de valeurs nulles est égale à null et non pas à 0 ([#5236](https://github.com/betagouv/ma-cantine/issues/5236)) ([d003d04](https://github.com/betagouv/ma-cantine/commit/d003d04484f3665b999d9f59b473875c4ebfa23a))
* **Télédéclaration:** utilise la même fonction pour le calcul du badge "complété" des approvisionnements et le bouton "Télédéclarer" ([#5226](https://github.com/betagouv/ma-cantine/issues/5226)) ([f2944b7](https://github.com/betagouv/ma-cantine/commit/f2944b7ecac2620022627916fc12aa1588f337db))


### Documentation

* **Onboarding:** Ajout de NODE_OPTIONS pour lancer le front ([#5225](https://github.com/betagouv/ma-cantine/issues/5225)) ([4bc0422](https://github.com/betagouv/ma-cantine/commit/4bc042230f5d5232cd4f6d564e814e6cfd98098e))


### Technique

* **Dates de campagnes:** ajout des dates de correction pour la campagne de 2024 ([#5229](https://github.com/betagouv/ma-cantine/issues/5229)) ([0e16dd7](https://github.com/betagouv/ma-cantine/commit/0e16dd7a1c6dd37da3896cea142b4deed1d71cb6))
* **Dates de campagnes:** basculer les end dates sur 23:59 du jour d'avant ([#5235](https://github.com/betagouv/ma-cantine/issues/5235)) ([db819a6](https://github.com/betagouv/ma-cantine/commit/db819a699b10749bbeb43d4ce7a6d351f1ab5f5f))
* **Dates de campagnes:** enlève la variable d'env TELEDECLARATION_CORRECTION_CAMPAIGN (pas utilisée) ([#5233](https://github.com/betagouv/ma-cantine/issues/5233)) ([eab055b](https://github.com/betagouv/ma-cantine/commit/eab055bdd34676ae3a62af3ffe7406ee507f7499))
* **Dates de campagnes:** nouvelles variables d'env pour permettre de les overrider ([#5231](https://github.com/betagouv/ma-cantine/issues/5231)) ([e226d65](https://github.com/betagouv/ma-cantine/commit/e226d6570da40a207197dc4504457f33bd7108f1))

## [2025.11.10](https://github.com/betagouv/ma-cantine/compare/v2025.11.9...v2025.11.10) (2025-04-03)


### Corrections (bugs, typos...)

* **Teledeclaration:** Exclure les TD sans diag de la migration ([#5223](https://github.com/betagouv/ma-cantine/issues/5223)) ([3f65253](https://github.com/betagouv/ma-cantine/commit/3f65253b8eebfd510071c65893aa6b7304fa5200))


### Technique

* **Geobot:** CRON pour le lancer toutes les heures (pour corriger les cantines sans code INSEE) ([#5221](https://github.com/betagouv/ma-cantine/issues/5221)) ([2a70831](https://github.com/betagouv/ma-cantine/commit/2a70831a07f68872ad9087f4256a5bd8930007a1))

## [2025.11.9](https://github.com/betagouv/ma-cantine/compare/v2025.11.8...v2025.11.9) (2025-04-03)


### Améliorations

* **Fixtures:** Ajout de donnés initiales pour déploiements en local ([#5182](https://github.com/betagouv/ma-cantine/issues/5182)) ([fd9cadf](https://github.com/betagouv/ma-cantine/commit/fd9cadf0d35d8c5b287ee97b97161d462a9221de))
* **Télédéclaration:** améliore les messages pour les cuisines satellites ([#5220](https://github.com/betagouv/ma-cantine/issues/5220)) ([3c5b129](https://github.com/betagouv/ma-cantine/commit/3c5b129560deff63a4f4e42b95b602abf75f05fb))
* **Télédéclaration:** Améliorer encore le wording du badge indiquant que la cantine satellite n'a rien à faire ([#5211](https://github.com/betagouv/ma-cantine/issues/5211)) ([2c6d7e7](https://github.com/betagouv/ma-cantine/commit/2c6d7e7cc90ae81b569736c10969cdb89e9c1d32))


### Corrections (bugs, typos...)

* **Tableau de bord:** Vue actions: répare l'occurence de doublons ([#5214](https://github.com/betagouv/ma-cantine/issues/5214)) ([e8c5a06](https://github.com/betagouv/ma-cantine/commit/e8c5a068e2300e6ff1eb98f11aa09da08ebe9be0))
* **Teledeclaration:** Nouvelle migration de données ([#5212](https://github.com/betagouv/ma-cantine/issues/5212)) ([8653102](https://github.com/betagouv/ma-cantine/commit/8653102c9932e1222b29af0621e952a33be78dd5))


### Technique

* **Cantines:** bouger le queryset 'annotate actions' dans le modèle ([#5215](https://github.com/betagouv/ma-cantine/issues/5215)) ([76fd144](https://github.com/betagouv/ma-cantine/commit/76fd144aeb2bc6604c6d951089e7bf537c5b3a65))
* **Cantines:** renommer 'complete' en 'filled' pour clarifier ([#5217](https://github.com/betagouv/ma-cantine/issues/5217)) ([797e3c3](https://github.com/betagouv/ma-cantine/commit/797e3c3733ac74311c2ee7841488979b8c001b3f))
* **Diagnostic:** continuer à renommer completed en filled ([#5219](https://github.com/betagouv/ma-cantine/issues/5219)) ([313f2a1](https://github.com/betagouv/ma-cantine/commit/313f2a102b0a097291bf66f8c6883d2f23ce75dc))
* **Diagnostic:** Nouveau queryset is_filled. Renommer 'completed' par 'filled' pour clarifier ([#5216](https://github.com/betagouv/ma-cantine/issues/5216)) ([0791fa8](https://github.com/betagouv/ma-cantine/commit/0791fa83f4a031b8da66b0d4193652f1875e4eb9))

## [2025.11.8](https://github.com/betagouv/ma-cantine/compare/v2025.11.7...v2025.11.8) (2025-04-01)


### Améliorations

* **Télédéclaration:** Améliorer le wording du badge indiquant que la cantine satellite n'a rien à faire ([#5210](https://github.com/betagouv/ma-cantine/issues/5210)) ([2ae45fd](https://github.com/betagouv/ma-cantine/commit/2ae45fddcf24940ab2f279f719549a7b44527986))
* **Télédéclaration:** Nouveau badge pour indiquer que la cantine satellite n'a rien à faire ([#5191](https://github.com/betagouv/ma-cantine/issues/5191)) ([0d8ca74](https://github.com/betagouv/ma-cantine/commit/0d8ca74ca1c46c8983d940b7808dd19ab246d09c))
* **Tunnel:** Gaspillage: ajustement de wordings (déchets alimentaires issues de la préparation) ([#5176](https://github.com/betagouv/ma-cantine/issues/5176)) ([5360ee4](https://github.com/betagouv/ma-cantine/commit/5360ee43270f6cbec364ae45b1085e1cc28dc3a2))


### Corrections (bugs, typos...)

* **Télédéclaration:** corrige les badges de progression de la télédéclaration ([#5186](https://github.com/betagouv/ma-cantine/issues/5186)) ([e593611](https://github.com/betagouv/ma-cantine/commit/e593611419047bbb92a6be42e2a946c77f7f5b84))
* **Teledeclaration:** Corriger les valeurs aggrégées pour les TD simples ([#5202](https://github.com/betagouv/ma-cantine/issues/5202)) ([5b3c09c](https://github.com/betagouv/ma-cantine/commit/5b3c09cf9eb872cb5dc0e7cba3b10218f43d6a3e))
* **Télédéclaration:** homogénéise les badges utilisés dans la page progression et la télédéclaration ([#5189](https://github.com/betagouv/ma-cantine/issues/5189)) ([1016c27](https://github.com/betagouv/ma-cantine/commit/1016c27610111d7bb001636c330417bbd53d187a))


### Technique

* **Admin:** Filtrer par diagnostic type les objets diagnostics ([#5194](https://github.com/betagouv/ma-cantine/issues/5194)) ([963a129](https://github.com/betagouv/ma-cantine/commit/963a129871e1e15f4a29b7941ecfc32d1a9b8f5f))
* **Django:** Ajout du package django extensions ([#5192](https://github.com/betagouv/ma-cantine/issues/5192)) ([19602dc](https://github.com/betagouv/ma-cantine/commit/19602dc4451a932ccccd2117d4a11261137c3061))
* **Tableau de bord:** récupérer le badge à l'aide de l'API actionableCanteens (au lieu de le recalculer dans le frontend) ([#5185](https://github.com/betagouv/ma-cantine/issues/5185)) ([2724c15](https://github.com/betagouv/ma-cantine/commit/2724c15aa09402a6144fbc681fe7cc5acdcd9e6a))
* **Télédéclaration:** récupérer le badge à l'aide de l'API actionableCanteens (au lieu de le recalculer dans le frontend) ([#5190](https://github.com/betagouv/ma-cantine/issues/5190)) ([d3a0d90](https://github.com/betagouv/ma-cantine/commit/d3a0d905f2ead8a7cb96d7254a0a322586555339))

## [2025.11.7](https://github.com/betagouv/ma-cantine/compare/v2025.11.6...v2025.11.7) (2025-03-31)


### Améliorations

* **Cantines:** gérer le nouveau champ siren_unite_legale dans les TD (stats) ([#5125](https://github.com/betagouv/ma-cantine/issues/5125)) ([352c49d](https://github.com/betagouv/ma-cantine/commit/352c49de8790235360bcf8db23b272667d12ab21))
* **Télédéclaration:** mise à jour du texte du bandeau informatif ([#5184](https://github.com/betagouv/ma-cantine/issues/5184)) ([394ee36](https://github.com/betagouv/ma-cantine/commit/394ee36317127e49b0ce2518dcfce2d050a5d242))


### Corrections (bugs, typos...)

* **Metabase:** Supprimer les nouvelles colonnes _agg lors de l'export pour ne pas créer une double aggrégation ([#5180](https://github.com/betagouv/ma-cantine/issues/5180)) ([8c1c74b](https://github.com/betagouv/ma-cantine/commit/8c1c74b0479053c486a4860e4924290facedd948))


### Technique

* **Cantines:** Nouvelle querysets pour mieux documenter les règles concernant les cantines centrales & satellites ([#5179](https://github.com/betagouv/ma-cantine/issues/5179)) ([9d45e4f](https://github.com/betagouv/ma-cantine/commit/9d45e4f1bfd99d60eefd6ee2d05451bb750f78a3))
* **Télédéclaration:** ne plus utiliser la factory lors de la création à partir du Diagnostic ([#5183](https://github.com/betagouv/ma-cantine/issues/5183)) ([b6acf8e](https://github.com/betagouv/ma-cantine/commit/b6acf8ef95187b14d8209628e8e49d8d56dd2d80))

## [2025.11.6](https://github.com/betagouv/ma-cantine/compare/v2025.11.5...v2025.11.6) (2025-03-28)


### Documentation

* **Celery:** Lancer une tâche manuellement ([#5175](https://github.com/betagouv/ma-cantine/issues/5175)) ([329ef4b](https://github.com/betagouv/ma-cantine/commit/329ef4b93f8a5b2107e12740c7e8994a5c56eb72))

## [2025.11.5](https://github.com/betagouv/ma-cantine/compare/v2025.11.4...v2025.11.5) (2025-03-27)


### Améliorations

* **Geobot:** Ajout de logs ([#5173](https://github.com/betagouv/ma-cantine/issues/5173)) ([aa94cc1](https://github.com/betagouv/ma-cantine/commit/aa94cc11e75c29a923fa1db94c5e3146273e9d23))
* **Geobot:** inclut les code insee vides en plus des null pour la recherche par SIRET ([#5169](https://github.com/betagouv/ma-cantine/issues/5169)) ([153ec07](https://github.com/betagouv/ma-cantine/commit/153ec0744ba67ec395b2089994a5037daaf51f6b))
* **Geobot:** Sleep d'une minute tous les 200 appels a l'API recherche entreprises ([#5172](https://github.com/betagouv/ma-cantine/issues/5172)) ([0c59ea3](https://github.com/betagouv/ma-cantine/commit/0c59ea36537f5b7dcc1151d8bd55b78b3378e157))


### Technique

* **Cantines:** Actions: gère les cantines sans siret (v2) ([#5171](https://github.com/betagouv/ma-cantine/issues/5171)) ([1aa25f8](https://github.com/betagouv/ma-cantine/commit/1aa25f865028915d8ab4de350627f0aaa64f045e))

## [2025.11.4](https://github.com/betagouv/ma-cantine/compare/v2025.11.3...v2025.11.4) (2025-03-27)


### Corrections (bugs, typos...)

* **Teledeclaration:** Remove problematic and uselesss cout denrees ([#5167](https://github.com/betagouv/ma-cantine/issues/5167)) ([32b0b79](https://github.com/betagouv/ma-cantine/commit/32b0b794edf470e98ac90b1eb79c7fbabc3c283c))

## [2025.11.3](https://github.com/betagouv/ma-cantine/compare/v2025.11.2...v2025.11.3) (2025-03-27)


### Améliorations

* **Modifier mon établissement:** ajoute un lien pour accéder à la page de suppression de l'établissement ([#5164](https://github.com/betagouv/ma-cantine/issues/5164)) ([67541ef](https://github.com/betagouv/ma-cantine/commit/67541efb2eed0bc94343b17fcc4375d17ec96c3e))
* **Statistiques:** Renommer la stats 'Cantines qui ont télédéclaré' en 'Bilans télédéclarés' ([#5166](https://github.com/betagouv/ma-cantine/issues/5166)) ([e233419](https://github.com/betagouv/ma-cantine/commit/e233419b1ef2271d35be62803c3c668d0e03c827))
* **Teledeclaration:** Ajout de champs exploitables pour les données alimentaires les plus importante ([#5159](https://github.com/betagouv/ma-cantine/issues/5159)) ([5659bbf](https://github.com/betagouv/ma-cantine/commit/5659bbff8882f57474fee3114c2f4ec0b6f03780))
* **Télédéclaration:** prolonge la campagne de télédéclaration jusqu'au 6 avril ([#5162](https://github.com/betagouv/ma-cantine/issues/5162)) ([d4c68a7](https://github.com/betagouv/ma-cantine/commit/d4c68a773cc3fb0c2d0b5d99f93c5bbc0246c623))


### Corrections (bugs, typos...)

* **Badge menus végétariens:** modification du calcul d'obtention du badge ([#5156](https://github.com/betagouv/ma-cantine/issues/5156)) ([049e4d6](https://github.com/betagouv/ma-cantine/commit/049e4d6dd195da9d83d4363866a4204d5ef75bdf))


### Technique

* **Cantines:** Actions: gère les cantines sans siret ([#5163](https://github.com/betagouv/ma-cantine/issues/5163)) ([03da60c](https://github.com/betagouv/ma-cantine/commit/03da60c372b5a737f4f84dd13aa276a027f459a3))
* **Cantines:** Actions: pour les cantines satellites, regarder si la CC n'a pas déjà un bilan complet ([#5160](https://github.com/betagouv/ma-cantine/issues/5160)) ([9a12368](https://github.com/betagouv/ma-cantine/commit/9a12368b794dfbcc439d67f2ebe72ee3298bd26b))

## [2025.11.2](https://github.com/betagouv/ma-cantine/compare/v2025.11.1...v2025.11.2) (2025-03-25)


### Corrections (bugs, typos...)

* **Ajouter et modifier une cantine:** corrige la valeur minimale attendue pour être supérieure à zéro ([#5152](https://github.com/betagouv/ma-cantine/issues/5152)) ([4beedf5](https://github.com/betagouv/ma-cantine/commit/4beedf560d58b180821e02f2084284b48704876e))
* **Cantine:** affiche toutes années dans le comparateur "qualité des produits" ([#5153](https://github.com/betagouv/ma-cantine/issues/5153)) ([2918ea7](https://github.com/betagouv/ma-cantine/commit/2918ea775bbbab0dc47ed8d6690fb5dfe20db96a))
* **Cantines:** le champ line_ministry n'est pas obligatoire pour les établissements privés ([#5158](https://github.com/betagouv/ma-cantine/issues/5158)) ([7879f84](https://github.com/betagouv/ma-cantine/commit/7879f847364a310f00e834292c609ff219e1128d))
* **ETL:** Gérer le cas où la cantine d un diagnostic à renseignée un yearly_meal_count à 0 ([#5157](https://github.com/betagouv/ma-cantine/issues/5157)) ([1795728](https://github.com/betagouv/ma-cantine/commit/1795728f19773342cdf196d7d72eb5c2ec956d14))


### Technique

* **Cantines:** le champ daily_meal_count n'est pas obligatoire pour les cantines centrales sans lieu de consommation ([#5150](https://github.com/betagouv/ma-cantine/issues/5150)) ([9ceb864](https://github.com/betagouv/ma-cantine/commit/9ceb8649832af642d09238191832ef63fec74f1d))
* **Cantines:** nouveau queryset pour savoir si il manque des infos ([#5155](https://github.com/betagouv/ma-cantine/issues/5155)) ([cc3dde7](https://github.com/betagouv/ma-cantine/commit/cc3dde7654131f59a93b107f933884f55ea52966))
* **Cantines:** nouvelle property pour savoir si il manque des infos ([#5148](https://github.com/betagouv/ma-cantine/issues/5148)) ([240ce8b](https://github.com/betagouv/ma-cantine/commit/240ce8b171d5c68874db94c1e88538fa5b57f3b3))

## [2025.11.1](https://github.com/betagouv/ma-cantine/compare/v2025.11.0...v2025.11.1) (2025-03-25)


### Technique

* **Sentry:** ajout de config pour monitorer la performance ([#5149](https://github.com/betagouv/ma-cantine/issues/5149)) ([438d342](https://github.com/betagouv/ma-cantine/commit/438d342b1e16a72c2962a165fb1bd9a449cc4acd))

## [2025.11.0](https://github.com/betagouv/ma-cantine/compare/v2025.10.0...v2025.11.0) (2025-03-21)


### Nouveautés

* **Modifier une cantine:** redesign et migration de la page en vue3 ([#5145](https://github.com/betagouv/ma-cantine/issues/5145)) ([1846e86](https://github.com/betagouv/ma-cantine/commit/1846e8624a57d06e7edc95a1117aa954cc6e3f10))


### Corrections (bugs, typos...)

* **Ajouter une cantine:** corrige le département manquant dans la réponse api de la recherche d'un l'établissement via SIRET ou SIREN ([#5146](https://github.com/betagouv/ma-cantine/issues/5146)) ([3d98886](https://github.com/betagouv/ma-cantine/commit/3d988865e97f30a5574c072c1f2dafd1fe2db23b))
* **Imports Cantines:** Corriger l'apostrophe de la regex pour le secteur RIA ([#5136](https://github.com/betagouv/ma-cantine/issues/5136)) ([a9d49aa](https://github.com/betagouv/ma-cantine/commit/a9d49aac1470bd0ed94279c33cb5f4847af1f105))

## [2025.10.0](https://github.com/betagouv/ma-cantine/compare/v2025.9.0...v2025.10.0) (2025-03-17)


### Nouveautés

* **Ajouter une cantine:** ajout de la fonctionnalité de recherche et de rattachement à une unité légale ([#5127](https://github.com/betagouv/ma-cantine/issues/5127)) ([a3bd143](https://github.com/betagouv/ma-cantine/commit/a3bd1436cc7e6d895641276d443885a5b53cebb5))
* **Ajouter une cantine:** remplace l'ancienne url par la nouvelle dans l'application ([#5129](https://github.com/betagouv/ma-cantine/issues/5129)) ([67308c8](https://github.com/betagouv/ma-cantine/commit/67308c8c48e89ddfd6911ae6a4d57c803f674281))


### Améliorations

* **Ajouter une cantine:** divers correctifs et améliorations de wordings ([#5128](https://github.com/betagouv/ma-cantine/issues/5128)) ([cfd95d7](https://github.com/betagouv/ma-cantine/commit/cfd95d70e30e51ae7b75495d1e6f980c1d04a427))
* **Cantines:** afficher l'info du SIREN de l'unité légale dans l'application ([#5123](https://github.com/betagouv/ma-cantine/issues/5123)) ([6a04707](https://github.com/betagouv/ma-cantine/commit/6a04707106fbcad41ccc9b0d3111c1e7d3bdadc9))
* **Cantines:** gérer le nouveau champ siren_unite_legale dans les TD (juste le nouveau champ) ([#5082](https://github.com/betagouv/ma-cantine/issues/5082)) ([905d992](https://github.com/betagouv/ma-cantine/commit/905d992f3d40eee7b528a5288625deb19c6ed503))
* **Cantines:** permettre aux cantines sans SIRET (mais avec un siren_unite_legale) de TD ([#5122](https://github.com/betagouv/ma-cantine/issues/5122)) ([fd17a05](https://github.com/betagouv/ma-cantine/commit/fd17a05930a64c992062b1fabf049b67b02fa207))


### Corrections (bugs, typos...)

* **Ajouter une cantine:** corrige le comportement des secteurs en ayant un seul sélecteur ([#5121](https://github.com/betagouv/ma-cantine/issues/5121)) ([633613a](https://github.com/betagouv/ma-cantine/commit/633613ae6a422c3d11cae455d3840335aa851aeb))
* **Ajouter une cantine:** l'affichage du ministère de tutelle était calculé sur tous les secteurs et non juste ceux sélectionnés ([#5126](https://github.com/betagouv/ma-cantine/issues/5126)) ([e6ba6d9](https://github.com/betagouv/ma-cantine/commit/e6ba6d9ba08beb9db408b172f27b09526b370c02))

## [2025.9.0](https://github.com/betagouv/ma-cantine/compare/v2025.8.1...v2025.9.0) (2025-03-13)


### Nouveautés

* **Cantines:** nouvel endpoint API pour récupérer les status des cantines par siren (utile pour l'ajout sans SIRET) ([#5108](https://github.com/betagouv/ma-cantine/issues/5108)) ([8f0fb19](https://github.com/betagouv/ma-cantine/commit/8f0fb192257a2d91b0bb3aa60f7fd144de1cda78))


### Améliorations

* **Cantines:** affiche le nouveau champ siren_unite_legale dans l'admin ([#5119](https://github.com/betagouv/ma-cantine/issues/5119)) ([aa452de](https://github.com/betagouv/ma-cantine/commit/aa452def3965a81e8e1a2994222c25f1a94a3906))
* **Cantines:** gérer le nouveau champ siren_unite_legale dans les exports Metabase ([#5083](https://github.com/betagouv/ma-cantine/issues/5083)) ([f1bd2ea](https://github.com/betagouv/ma-cantine/commit/f1bd2eac695a19fab4e78de3029c5596c3de78e7))


### Corrections (bugs, typos...)

* **Ajouter une cantine:** corrige le ministère de tutelle qui ne s'enregistrait pas et homogénéise les variables en lien avec ce champ ([#5113](https://github.com/betagouv/ma-cantine/issues/5113)) ([ed7c285](https://github.com/betagouv/ma-cantine/commit/ed7c285434f93c121412e15fcb109a47f8cd453c))
* **Ajouter une cantine:** début de la gestion des cantines sans SIRET (formulaire de création personnalisé) ([#5117](https://github.com/betagouv/ma-cantine/issues/5117)) ([dc6fb50](https://github.com/betagouv/ma-cantine/commit/dc6fb50834b7317a3814f355a0ba7b071119ddf2))
* **Imports:** Sépare les catégories IME & ESAT (typo) ([#5118](https://github.com/betagouv/ma-cantine/issues/5118)) ([9030138](https://github.com/betagouv/ma-cantine/commit/9030138a56453a6af869ca0dca7b5ca4af1cff3d))

## [2025.8.1](https://github.com/betagouv/ma-cantine/compare/v2025.8.0...v2025.8.1) (2025-03-12)


### Corrections (bugs, typos...)

* **Cantines:** Répare les règles concernant le champ 'Administration de tutelle' au moment de la TD ([#5112](https://github.com/betagouv/ma-cantine/issues/5112)) ([8eab91a](https://github.com/betagouv/ma-cantine/commit/8eab91a3ab453db3a472861e4253471839bb69b8))

## [2025.8.0](https://github.com/betagouv/ma-cantine/compare/v2025.7.1...v2025.8.0) (2025-03-11)


### Nouveautés

* **Cantines:** nouveau champ siren_unite_legale pour commencer à gérer les cantines sans SIRET propre ([#5081](https://github.com/betagouv/ma-cantine/issues/5081)) ([b5c04b4](https://github.com/betagouv/ma-cantine/commit/b5c04b44ee5d6e8d04591a9b3dabb2f755d397df))


### Améliorations

* **Ajouter une cantine:** ajoute des cases à cocher pour confirmer certaines valeurs renseignées ([#5096](https://github.com/betagouv/ma-cantine/issues/5096)) ([331f55a](https://github.com/betagouv/ma-cantine/commit/331f55a956209152822f92a2e78b36bf6ea443a0))
* **Ajouter une cantine:** améliore l'accessibilité, le responsive et quelques correctifs de stylisation ([#5097](https://github.com/betagouv/ma-cantine/issues/5097)) ([d1e98e8](https://github.com/betagouv/ma-cantine/commit/d1e98e8253a9c33b4b11d9fce6bf09d72e4c327f))
* **Ajouter une cantine:** rechercher un SIRET ([#5094](https://github.com/betagouv/ma-cantine/issues/5094)) ([d7e807e](https://github.com/betagouv/ma-cantine/commit/d7e807ead1622cb71c757ee49bba96fb587ab5a8))


### Corrections (bugs, typos...)

* **Ajouter une cantine:** le message d'erreur du SIRET manquant ne s'affichait pas ([#5105](https://github.com/betagouv/ma-cantine/issues/5105)) ([599bbb1](https://github.com/betagouv/ma-cantine/commit/599bbb1704d52eb76176782f91f9cff93e435f21))
* **Ajouter une cantine:** multiples correctifs suite aux tests manuels de la fonctionnalité ([#5102](https://github.com/betagouv/ma-cantine/issues/5102)) ([3a04877](https://github.com/betagouv/ma-cantine/commit/3a04877acc10c09c224e97d602ec24ab4c8323d2))
* **Imports:** Deuxième partie de correction des regex pour rendre les apostrophes plus permissives ([#5103](https://github.com/betagouv/ma-cantine/issues/5103)) ([e9b2d20](https://github.com/betagouv/ma-cantine/commit/e9b2d206be578b8fb584641c4087d15f9bb307e1))
* **Imports:** Rendre la regex plus permissive pour accepter tous les secteurs avec les apostrophes ([#5100](https://github.com/betagouv/ma-cantine/issues/5100)) ([9dcdd97](https://github.com/betagouv/ma-cantine/commit/9dcdd97f007362f2cb2985a0ea2f3514aaa9a31d))
* **Imports:** Troisième partie de correction des regex pour rendre les apostrophes plus permissives ([#5104](https://github.com/betagouv/ma-cantine/issues/5104)) ([6f790b3](https://github.com/betagouv/ma-cantine/commit/6f790b3a73fa59247caa2034f10032b1e4381be0))


### Technique

* **deps:** bump django from 5.0.11 to 5.0.13 ([#5098](https://github.com/betagouv/ma-cantine/issues/5098)) ([352d78c](https://github.com/betagouv/ma-cantine/commit/352d78c4d6e9fcfbab7b61ba295151917629a7b2))
* **Import:** Vérifier que les imports uniformisent les apostrophes ([#5106](https://github.com/betagouv/ma-cantine/issues/5106)) ([31c04b4](https://github.com/betagouv/ma-cantine/commit/31c04b471b3cbc2bd60f52263ccf53b0a9ea200e))
* **Page Développeur:** Migration de la page en Vue 3 ([#5101](https://github.com/betagouv/ma-cantine/issues/5101)) ([a6485e2](https://github.com/betagouv/ma-cantine/commit/a6485e2dc5517b242262549f6ffff86ff6f1b314))
* **TD:** bouger les queryset de stats dans les modèles ([#5095](https://github.com/betagouv/ma-cantine/issues/5095)) ([127867c](https://github.com/betagouv/ma-cantine/commit/127867c9a331ab93023243010692b47c26f7a2b0))

## [2025.7.1](https://github.com/betagouv/ma-cantine/compare/v2025.7.0...v2025.7.1) (2025-03-05)


### Améliorations

* **Ajouter un cantine:** enregistrement de la nouvelle cantine ([#5090](https://github.com/betagouv/ma-cantine/issues/5090)) ([04ed0c2](https://github.com/betagouv/ma-cantine/commit/04ed0c2c927b6c1a14bbb030c1163e3214a12b6e))
* **Ajouter une cantine:** création de la nouvelle page en vue3 ([#5085](https://github.com/betagouv/ma-cantine/issues/5085)) ([1a5afa7](https://github.com/betagouv/ma-cantine/commit/1a5afa774fc569679590529d1427980045ab33c3))
* **Ajouter une cantine:** vérification des champs avant l'envoi du formulaire de création [#5086](https://github.com/betagouv/ma-cantine/issues/5086)  ([#5087](https://github.com/betagouv/ma-cantine/issues/5087)) ([523e104](https://github.com/betagouv/ma-cantine/commit/523e1049b06a6bccf79c3f0eb09bd784bf66f935))
* **Imports:** Cantines: mieux documenter les champs admin (les lister dans le tableau) ([#5064](https://github.com/betagouv/ma-cantine/issues/5064)) ([efec9bb](https://github.com/betagouv/ma-cantine/commit/efec9bba26440d7378c7d81c44b4dfa08313ff0b))


### Corrections (bugs, typos...)

* **Cantines données géo:** Ajout condition supplémentaire en cas d enseignes vides ([#5066](https://github.com/betagouv/ma-cantine/issues/5066)) ([ff052d9](https://github.com/betagouv/ma-cantine/commit/ff052d9d6626970b023cca5f43613939bbc73561))


### Documentation

* **API Stats:** Ajout des filtres dans la documentation ([#5091](https://github.com/betagouv/ma-cantine/issues/5091)) ([bc95447](https://github.com/betagouv/ma-cantine/commit/bc95447cb6d1889d4390bb9837829786636c3478))


### Technique

* **API Stats:** Créer une classe serializer pour l'API stats ([#5084](https://github.com/betagouv/ma-cantine/issues/5084)) ([110a2ad](https://github.com/betagouv/ma-cantine/commit/110a2adf132219cedf7c2120d44d5aad0c4dee25))
* **Cantines:** meilleure gestion des SIRET ([#5080](https://github.com/betagouv/ma-cantine/issues/5080)) ([1fe5fc2](https://github.com/betagouv/ma-cantine/commit/1fe5fc2bb80d2e677bba70f7e720a15b334bbd54))
* **deps-dev:** bump @rushstack/eslint-patch from 1.10.4 to 1.10.5 in /2024-frontend ([#4990](https://github.com/betagouv/ma-cantine/issues/4990)) ([f8c4e19](https://github.com/betagouv/ma-cantine/commit/f8c4e19ba3d8fccb1080dc7066850446776f3b87))
* **deps-dev:** bump eslint from 9.17.0 to 9.21.0 in /2024-frontend ([7f01840](https://github.com/betagouv/ma-cantine/commit/7f018402c88876a79cc3e16cc9c41045f5614f7a))
* **deps:** bump @vueuse/core from 12.0.0 to 12.7.0 in /2024-frontend ([b3928ac](https://github.com/betagouv/ma-cantine/commit/b3928accb472a8078b9cb0757aee720d79c83d78))

## [2025.7.0](https://github.com/betagouv/ma-cantine/compare/v2025.6.2...v2025.7.0) (2025-02-27)


### Nouveautés

* **Cantine données géo:** Remplacer API Insee vers Recherche Entreprises  ([#5048](https://github.com/betagouv/ma-cantine/issues/5048)) ([b59303e](https://github.com/betagouv/ma-cantine/commit/b59303e5de31c0822a2a1c1d9c3e79f0f9038045))

## [2025.6.2](https://github.com/betagouv/ma-cantine/compare/v2025.6.1...v2025.6.2) (2025-02-27)


### Améliorations

* **Affiche en ligne:** affiche par défaut les % des viandes et produits de la mer ([#5056](https://github.com/betagouv/ma-cantine/issues/5056)) ([b6066f8](https://github.com/betagouv/ma-cantine/commit/b6066f8522cd7ede45bf465a0e58d103b43863b6))
* **Badge qualité des produits:** supprime l'objectif sur les viandes et volailles de France qui ne fait pas parti de loi ([#5053](https://github.com/betagouv/ma-cantine/issues/5053)) ([44b0958](https://github.com/betagouv/ma-cantine/commit/44b0958bbe6bb3026cf5e392d395463dafb89af3))
* **Cantines:** Imports: autoriser les admin à modifier des cantines dont ils ne sont pas gestionnaires ([#5052](https://github.com/betagouv/ma-cantine/issues/5052)) ([75aea3e](https://github.com/betagouv/ma-cantine/commit/75aea3e9a6f440dcc6492d6e1545d2179b5ded78))
* **Import de masse:** affiche en rouge les cellules ordre et colonne au clic "voir le format attendu" ([#5061](https://github.com/betagouv/ma-cantine/issues/5061)) ([c2805c2](https://github.com/betagouv/ma-cantine/commit/c2805c22dffcca1c288dbcdc915d9b7827e557d6))
* **Import de masse:** précise le message d'erreur de l'en-tête non conforme ([#5060](https://github.com/betagouv/ma-cantine/issues/5060)) ([63182ff](https://github.com/betagouv/ma-cantine/commit/63182ffe75af8a692ffa90505bfa986d4217ab35))
* **Imports:** Cantines: ajout du champ ministère_tutelle (seulement pour les admins) ([#5050](https://github.com/betagouv/ma-cantine/issues/5050)) ([f3dac84](https://github.com/betagouv/ma-cantine/commit/f3dac849270b6f7bfbb67b610bc01b1d1a5a2336))
* **Imports:** Cantines: mieux gérer les imports admin (schéma dédié, erreurs, tests) ([#5049](https://github.com/betagouv/ma-cantine/issues/5049)) ([6a2dd2d](https://github.com/betagouv/ma-cantine/commit/6a2dd2d064145328c2143d529d64afe7c49a87ca))
* **Imports:** Cantines: suite de l'ajout du champ admin_ministère_tutelle (affichage dans l'interface) ([#5059](https://github.com/betagouv/ma-cantine/issues/5059)) ([1a70140](https://github.com/betagouv/ma-cantine/commit/1a70140651df7fcdd26a9b640fa0398df9b75ee1))


### Corrections (bugs, typos...)

* **Imports:** Cantines: répare le fichier d'exemple admin ([#5062](https://github.com/betagouv/ma-cantine/issues/5062)) ([70ecb5a](https://github.com/betagouv/ma-cantine/commit/70ecb5a77f508f547f31881a08347a6e21acdfad))
* **Tableau de bord:** renomme la section "Ma progression" pour "Mon bilan annuel" ([#5051](https://github.com/betagouv/ma-cantine/issues/5051)) ([bfe4f2f](https://github.com/betagouv/ma-cantine/commit/bfe4f2fab924851514b3d5b6f9a95b8c7ea04376))


### Technique

* **Imports:** simplifier un peu le code de récupération des headers à partir des schémas (achats, cantines, bilans) ([#5054](https://github.com/betagouv/ma-cantine/issues/5054)) ([e25a7fb](https://github.com/betagouv/ma-cantine/commit/e25a7fb05a50509cade7a0ea59defec754881e25))
* **Review apps:** Les désactiver en attendant qu'on prenne le temps de les faire fonctionner ([#5057](https://github.com/betagouv/ma-cantine/issues/5057)) ([b09965d](https://github.com/betagouv/ma-cantine/commit/b09965d3158cfd892b4e76463cdbab0ae2db996d))

## [2025.6.1](https://github.com/betagouv/ma-cantine/compare/v2025.6.0...v2025.6.1) (2025-02-25)


### Améliorations

* **Imports:** Cantines: rajoute une contrainte d'unicité sur le champ SIRET ([#5039](https://github.com/betagouv/ma-cantine/issues/5039)) ([0cc9efd](https://github.com/betagouv/ma-cantine/commit/0cc9efd564c63aea3dae9685de1320cdbb05ed96))
* **Validata:** Change l'url pour celle de prod ([#5036](https://github.com/betagouv/ma-cantine/issues/5036)) ([697eda9](https://github.com/betagouv/ma-cantine/commit/697eda93c0188ec97be7b57f69908d19654b6dbb))
* **Validata:** Message d'erreur spécifique pour indiquer que le fichier contient des lignes vides ([#5042](https://github.com/betagouv/ma-cantine/issues/5042)) ([5083b6c](https://github.com/betagouv/ma-cantine/commit/5083b6cdb723a3e9cb8c1533bef7aa3b61d631ea))


### Corrections (bugs, typos...)

* **Imports:** Cantines: corrige le lien vers le schéma ([#5043](https://github.com/betagouv/ma-cantine/issues/5043)) ([98ee42e](https://github.com/betagouv/ma-cantine/commit/98ee42e6621f25822ac38e8c1029e7e41137b894))
* **Imports:** Cantines: quelques corrections sur l'encart admin ([#5045](https://github.com/betagouv/ma-cantine/issues/5045)) ([f62dc68](https://github.com/betagouv/ma-cantine/commit/f62dc684b936b67cd1825132c88d84c3bc019bbe))
* **Imports:** Cantines: répare les tests suite à la correction du lien vers le schéma ([#5044](https://github.com/betagouv/ma-cantine/issues/5044)) ([18689c1](https://github.com/betagouv/ma-cantine/commit/18689c15e2c17b1560f430a3e77097795acb0b12))


### Technique

* **Imports:** Achats: améliore les tests ([#5037](https://github.com/betagouv/ma-cantine/issues/5037)) ([fbfd3c1](https://github.com/betagouv/ma-cantine/commit/fbfd3c1dc023171e9675e6adc2b9bd484bfe52ad))
* **Imports:** Cantines: améliorer les tests ([#5038](https://github.com/betagouv/ma-cantine/issues/5038)) ([fe15321](https://github.com/betagouv/ma-cantine/commit/fe15321b35c4d633d386493565ab1fcdc475ed57))
* **Imports:** Regroupe tous les tests dans les mêmes fichiers ([#5046](https://github.com/betagouv/ma-cantine/issues/5046)) ([604a890](https://github.com/betagouv/ma-cantine/commit/604a8901bbbaf41e7449abbc392ebd77f9b3f28c))

## [2025.6.0](https://github.com/betagouv/ma-cantine/compare/v2025.5.0...v2025.6.0) (2025-02-17)


### Nouveautés

* **Import de masse:** Cantines: remplace l'ancienne page pour la nouvelle ([#5028](https://github.com/betagouv/ma-cantine/issues/5028)) ([ef1eef8](https://github.com/betagouv/ma-cantine/commit/ef1eef87ddb488b19cbc03b9dbe1436f24f3b508))
* **Imports:** Cantines: ajout d'appels à Validata et renvoyer les erreurs ([#5034](https://github.com/betagouv/ma-cantine/issues/5034)) ([e4d70cf](https://github.com/betagouv/ma-cantine/commit/e4d70cf6b6356f25e662f1bb5837fa0b36152f5f))
* **Tableau de bord:** Rend le numéro SIRET de la cantine plus visible  ([#5032](https://github.com/betagouv/ma-cantine/issues/5032)) ([5fa7574](https://github.com/betagouv/ma-cantine/commit/5fa7574ec862219420713a40727b9902dd5d82c9))
* **Validata:** Cantines : Rendre le schéma de données compatible TableSchema ([#5016](https://github.com/betagouv/ma-cantine/issues/5016)) ([d54ea41](https://github.com/betagouv/ma-cantine/commit/d54ea4164224888dee73b363ea362e37670d334c))


### Améliorations

* **Imports:** Cantines: remonte le check du header plus haut (comme les achats) ([#5033](https://github.com/betagouv/ma-cantine/issues/5033)) ([5555010](https://github.com/betagouv/ma-cantine/commit/555501069d88912bf3a4fd3260e7ded765753958))
* **Imports:** Cantines: séparer dans le backend les imports cantines des imports diagnostics ([#5031](https://github.com/betagouv/ma-cantine/issues/5031)) ([7b463c6](https://github.com/betagouv/ma-cantine/commit/7b463c65f336f75cd654e2cfc9248e6e1f3e3b89))
* **Validata:** Montée de version de l'API v0.12. Correction des changements cassant. ([#5035](https://github.com/betagouv/ma-cantine/issues/5035)) ([2b0ba9f](https://github.com/betagouv/ma-cantine/commit/2b0ba9f2b78052dff3c95c72a9ca3b5adc26a0b8))


### Corrections (bugs, typos...)

* **Imports:** Changement de l'url du schema import cantine ([#5030](https://github.com/betagouv/ma-cantine/issues/5030)) ([982e3d2](https://github.com/betagouv/ma-cantine/commit/982e3d26611b284f484d50f5a00bf660d2510519))

## [2025.5.0](https://github.com/betagouv/ma-cantine/compare/v2025.4.1...v2025.5.0) (2025-02-12)


### Nouveautés

* **Validata:** Import achats: ajout d'appels à Validata et renvoyer les erreurs ([#4949](https://github.com/betagouv/ma-cantine/issues/4949)) ([2c58007](https://github.com/betagouv/ma-cantine/commit/2c5800782f7eb47e4c25f2ac4c239755aa4817ed))


### Améliorations

* **Imports:** Ajoute une colonne Ordre (A, B...) dans la doc du schéma ([#5025](https://github.com/betagouv/ma-cantine/issues/5025)) ([0b25f03](https://github.com/betagouv/ma-cantine/commit/0b25f037d2b0b4146b46b9ae9db38ded5806a94e))


### Technique

* **Imports achats:** ajouter un lien vers la doc au-dessus ([#5021](https://github.com/betagouv/ma-cantine/issues/5021)) ([b52d79a](https://github.com/betagouv/ma-cantine/commit/b52d79ad6502221aedda3027933bbaf46a45d9ba))
* **Imports achats:** regrouper les erreurs par colonne ([#5020](https://github.com/betagouv/ma-cantine/issues/5020)) ([c10930b](https://github.com/betagouv/ma-cantine/commit/c10930be5d4aa9c3b782b6059a468cd2d7caf1a5))
* **Imports de masse:** Achats: renvoyer toutes les erreurs (c'était limité au 30 premières) ([#5018](https://github.com/betagouv/ma-cantine/issues/5018)) ([3051548](https://github.com/betagouv/ma-cantine/commit/30515482793f74f01b21bbc99d6fe61ebe1a8f37))
* **Imports:** clarifie le message d'erreur venant du header ([#5024](https://github.com/betagouv/ma-cantine/issues/5024)) ([c67888f](https://github.com/betagouv/ma-cantine/commit/c67888fae5f879999d402ff6dc5561084d1b9b5c))
* **Pre commit:** mise à jour de la version utilisée par flake8 et correction de quelques fichiers ([#5022](https://github.com/betagouv/ma-cantine/issues/5022)) ([3623fd9](https://github.com/betagouv/ma-cantine/commit/3623fd9422994179e0ee3b138bfe16e8cfcd20db))
* **Validata:** Imports achats: petits ajustements pour commencer à afficher les erreurs renvoyées par Validata ([#5009](https://github.com/betagouv/ma-cantine/issues/5009)) ([a15fe17](https://github.com/betagouv/ma-cantine/commit/a15fe17a6a4ebc6e236efd87932a2d90358fb8a1))

## [2025.4.1](https://github.com/betagouv/ma-cantine/compare/v2025.4.0...v2025.4.1) (2025-02-11)


### Corrections (bugs, typos...)

* **Import de masse:** autorise le format de fichier utilisé par window pour les fichier csv ([#5012](https://github.com/betagouv/ma-cantine/issues/5012)) ([d75e6bc](https://github.com/betagouv/ma-cantine/commit/d75e6bc0b704ce4ceb5e476e7d91dc807734cd2d))
* **Import de masse:** restreint l'import aux fichiers .csv et .tsv uniquement ([#5011](https://github.com/betagouv/ma-cantine/issues/5011)) ([fd616e2](https://github.com/betagouv/ma-cantine/commit/fd616e20a221fa81aa12c7a363e0fdf04adefa85))
* **Télédéclaration:** afficher le bouton de remplissage rapide de l'approvisionnement seulement si le total des achats est supérieur à zéro ([#5008](https://github.com/betagouv/ma-cantine/issues/5008)) ([c8be596](https://github.com/betagouv/ma-cantine/commit/c8be59644bbae6f1eb2aaa87525a7b75f2150e64))


### Technique

* **Open data:** lancer les exports plus tôt (à 3AM au lieu de 10AM) ([#5014](https://github.com/betagouv/ma-cantine/issues/5014)) ([53b285b](https://github.com/betagouv/ma-cantine/commit/53b285b0a79240cb0bd0c8769c23a779cfcd80e3))

## [2025.4.0](https://github.com/betagouv/ma-cantine/compare/v2025.3.2...v2025.4.0) (2025-02-10)


### Nouveautés

* **Import de masse:** Cantines: Migration vue3 et redesign de la page ([#4975](https://github.com/betagouv/ma-cantine/issues/4975)) ([91d6110](https://github.com/betagouv/ma-cantine/commit/91d61102b1ecd17956f7d60d8fe01e04b937bc5c))
* **Open-Data:** Ajout colonne participation campagne TD 2024 en cours sur le registre des cantines ([#5006](https://github.com/betagouv/ma-cantine/issues/5006)) ([da4ac60](https://github.com/betagouv/ma-cantine/commit/da4ac601f184fc5face58abda0b6130ff5a0f4cd))


### Améliorations

* **Import de masse:** Cantines: Renomme les fichiers d'exemple ([#5007](https://github.com/betagouv/ma-cantine/issues/5007)) ([52565b6](https://github.com/betagouv/ma-cantine/commit/52565b6f43f5fa9d958026e6cda26b212d8d37b0))


### Corrections (bugs, typos...)

* **Import de masse:** les schémas ne s'affichent pas ([#5005](https://github.com/betagouv/ma-cantine/issues/5005)) ([3f3c463](https://github.com/betagouv/ma-cantine/commit/3f3c46370b468f6ccf38d7d8b07fd4b94e652a01))
* **Imports:** Remplacer ancien secteur "Secondaire lycée agricole" par "Etablissements d’enseignement agricole" ([#4999](https://github.com/betagouv/ma-cantine/issues/4999)) ([37c4a0c](https://github.com/betagouv/ma-cantine/commit/37c4a0c7f6c0932552bbc71a5e108a62e87a6ffc))
* **Tunnel gaspillage:** Les erreurs ne s'effaçaient pas ([#4998](https://github.com/betagouv/ma-cantine/issues/4998)) ([5c6e8c3](https://github.com/betagouv/ma-cantine/commit/5c6e8c315d7c5985e58b8bb612107fe031d47950))


### Documentation

* **Celery:** Documenter séparation celery et app web ([#4993](https://github.com/betagouv/ma-cantine/issues/4993)) ([0225e7e](https://github.com/betagouv/ma-cantine/commit/0225e7e9add7c7c136672b90e6559e851b58a3ff))


### Technique

* **API:** Imports: Achats: séparer le check sur la présence du header ([#4997](https://github.com/betagouv/ma-cantine/issues/4997)) ([a782b1a](https://github.com/betagouv/ma-cantine/commit/a782b1a8ac915983ff5caf161e746df0512130cb))
* **CleverCloud:** ajoute le mode verbose pour debugger ([#5002](https://github.com/betagouv/ma-cantine/issues/5002)) ([957ba8f](https://github.com/betagouv/ma-cantine/commit/957ba8fa17f319812d19218497c8e8fd0aeb6577))
* **CleverCloud:** Efface fichier le déploiement pour le remplacer par des variables d'env ([#4978](https://github.com/betagouv/ma-cantine/issues/4978)) ([782bebf](https://github.com/betagouv/ma-cantine/commit/782bebf8062284e87fab2f4d8afa711a711d8358))
* **deps:** bump jsonschema-specifications from 2023.12.1 to 2024.10.1 ([#4984](https://github.com/betagouv/ma-cantine/issues/4984)) ([4cc007f](https://github.com/betagouv/ma-cantine/commit/4cc007fa218c3be51435fcc96a1d97144c46b40f))
* **Validata:** Achats: Modifie le schéma pour accepter des decimal avec virgule ([#5001](https://github.com/betagouv/ma-cantine/issues/5001)) ([db77dc9](https://github.com/betagouv/ma-cantine/commit/db77dc95ed987aaf1bd51d1f267dd247085ac2b6))
* **Validata:** Achats: Modifie le schéma pour accepter des espaces dans les champs enum ([#4973](https://github.com/betagouv/ma-cantine/issues/4973)) ([5ac8e3c](https://github.com/betagouv/ma-cantine/commit/5ac8e3c39aad64bab63b408211e263bd626c37c3))
* **Validata:** Achats: Re-modifie le schéma pour accepter des decimal avec virgule (et sans limites de chiffres après la virgule) ([#5004](https://github.com/betagouv/ma-cantine/issues/5004)) ([b83e207](https://github.com/betagouv/ma-cantine/commit/b83e2070f1bd5c10d37b5a8fbdab8411cda4bd61))
* **Vue3:** Change l'organisation du code des views et du router ([#5003](https://github.com/betagouv/ma-cantine/issues/5003)) ([ecf1eb5](https://github.com/betagouv/ma-cantine/commit/ecf1eb5b73bdfdf2405823d41c53a5a34916be52))

## [2025.3.2](https://github.com/betagouv/ma-cantine/compare/v2025.3.1...v2025.3.2) (2025-01-29)


### Améliorations

* **Statistiques territoire:** Indiquer l'année de télédéclaration ([#4966](https://github.com/betagouv/ma-cantine/issues/4966)) ([436b7ba](https://github.com/betagouv/ma-cantine/commit/436b7bab36bc6c8b4af91b4a5e24643a4c8677ca))
* **Statistiques territoire:** Mettre un message pour l'année en cours (2024) et cacher certains chiffres ([#4968](https://github.com/betagouv/ma-cantine/issues/4968)) ([8b172e0](https://github.com/betagouv/ma-cantine/commit/8b172e0bf61f3a897487b99c5737769d13ba5ab6))


### Corrections (bugs, typos...)

* **Télédéclaration:** Gaspillage alimentaire: affiche les mesures du nouveau tunnel dans la télédéclaration ([#4965](https://github.com/betagouv/ma-cantine/issues/4965)) ([0097bd4](https://github.com/betagouv/ma-cantine/commit/0097bd4e2b5ce2a54908fc103a2d5c9b49914145))
* **Télédéclaration:** Gaspillage alimentaire: désactive temporairement le remplissage automatique ([#4967](https://github.com/betagouv/ma-cantine/issues/4967)) ([de15b94](https://github.com/betagouv/ma-cantine/commit/de15b942bcac2161ed96b66814ece9e286813f9e))


### Technique

* **API:** Imports: nouvelle librairie de gestion des imports (qui check le format, la taille max, et si déjà uploadé) ([#4936](https://github.com/betagouv/ma-cantine/issues/4936)) ([7fa3b00](https://github.com/betagouv/ma-cantine/commit/7fa3b00d75c4877a2b98dbdb58704974fc9caad9))
* **common:** centraliser la logique API Adresse dans un nouveau fichier api/adresse.py ([#4963](https://github.com/betagouv/ma-cantine/issues/4963)) ([dc04f52](https://github.com/betagouv/ma-cantine/commit/dc04f5272579d8c82b5574a943f61a045788e9af))
* **common:** centraliser la logique API Insee dans un nouveau fichier api/insee.py ([#4962](https://github.com/betagouv/ma-cantine/issues/4962)) ([aab167f](https://github.com/betagouv/ma-cantine/commit/aab167f3043221fd425115305276aa69ec75e291))
* **common:** nouveau fichier utils/siret.py ([#4961](https://github.com/betagouv/ma-cantine/issues/4961)) ([387a8cc](https://github.com/betagouv/ma-cantine/commit/387a8cc68a65274f9324cec53c4faf54a6cbe6d8))
* **deps-dev:** bump vite from 5.4.11 to 5.4.14 in /2024-frontend ([#4938](https://github.com/betagouv/ma-cantine/issues/4938)) ([c4af8cc](https://github.com/betagouv/ma-cantine/commit/c4af8cc4bcf73801dac46ca890a52b232905d3fe))

## [2025.3.1](https://github.com/betagouv/ma-cantine/compare/v2025.3.0...v2025.3.1) (2025-01-28)


### Améliorations

* **Statistiques territoire:** cacher les chiffres en bas en attendant d'améliorer les requêtes backend ([#4957](https://github.com/betagouv/ma-cantine/issues/4957)) ([40f9f5d](https://github.com/betagouv/ma-cantine/commit/40f9f5d5beb4c129e928c0fe17e2d200e496c73e))
* **Statistiques territoire:** étoffer les stats dans la section EGalim. clean du CSS ([#4958](https://github.com/betagouv/ma-cantine/issues/4958)) ([ff0e298](https://github.com/betagouv/ma-cantine/commit/ff0e298bf0f2b9a0cc32345e74df9ce5658cabec))
* **Statistiques territoire:** modification du titre de la page et du breadcrumb ([#4954](https://github.com/betagouv/ma-cantine/issues/4954)) ([d56c319](https://github.com/betagouv/ma-cantine/commit/d56c319bd8f8fdde0990d1943dada9e135855735))
* **Statistiques territoire:** réorganisation du contenu (renommage de sous-titre, nouvelle card, clarifications) ([#4955](https://github.com/betagouv/ma-cantine/issues/4955)) ([1cc0e3f](https://github.com/betagouv/ma-cantine/commit/1cc0e3fb4b612024cb39a98dd92b3863997f6d99))


### Corrections (bugs, typos...)

* **Imports de masse:** Renomme un secteur ([#4951](https://github.com/betagouv/ma-cantine/issues/4951)) ([d96408e](https://github.com/betagouv/ma-cantine/commit/d96408e0b31075df09e61fd9caa61fc78c18f4ea))
* **Télédéclaration:** supprime la pré-sélection du mode de saisie de la télédéclaration qui ne s'enregistrait pas ([#4952](https://github.com/betagouv/ma-cantine/issues/4952)) ([a8d8a08](https://github.com/betagouv/ma-cantine/commit/a8d8a08d50339e3964ca9f7de8f8e2c3de339f1f))


### Technique

* **API:** Filters: basculer dans un fichier utils.py dédié ([#4934](https://github.com/betagouv/ma-cantine/issues/4934)) ([3cc558e](https://github.com/betagouv/ma-cantine/commit/3cc558e245e0e64e7b3d97e6f861d90bad09192f))
* **deps:** bump @gouvfr/dsfr from 1.12.1 to 1.13.0 in /2024-frontend ([#4821](https://github.com/betagouv/ma-cantine/issues/4821)) ([d94c498](https://github.com/betagouv/ma-cantine/commit/d94c49825e2c7342c0a79b569e1ceb0a0282dbdb))
* **deps:** bump @gouvminint/vue-dsfr from 7.1.0 to 7.2.0 in /2024-frontend ([#4820](https://github.com/betagouv/ma-cantine/issues/4820)) ([92947ae](https://github.com/betagouv/ma-cantine/commit/92947aed3b3956c2dd7279a28c644d54bde0e88a))
* **deps:** bump nanoid from 3.3.7 to 3.3.8 in /frontend ([#4920](https://github.com/betagouv/ma-cantine/issues/4920)) ([92bb06d](https://github.com/betagouv/ma-cantine/commit/92bb06d06f42fd84db31d4d756d17c7f1a551b78))
* **deps:** bump vue-i18n from 10.0.5 to 11.0.1 in /2024-frontend ([#4822](https://github.com/betagouv/ma-cantine/issues/4822)) ([30b1879](https://github.com/betagouv/ma-cantine/commit/30b187940d8e540932c9a858f3135060591a4a09))

## [2025.3.0](https://github.com/betagouv/ma-cantine/compare/v2025.2.0...v2025.3.0) (2025-01-24)


### Nouveautés

* **Import de masse:** Achats: Migration vue3 et redesign de la page ([#4923](https://github.com/betagouv/ma-cantine/issues/4923)) ([cfaaa71](https://github.com/betagouv/ma-cantine/commit/cfaaa71e5fee5eb72779f9504e94a2ce56017f91))
* **Imports de masse:** Achats: remplace l'ancienne page pour la nouvelle ([#4946](https://github.com/betagouv/ma-cantine/issues/4946)) ([d088735](https://github.com/betagouv/ma-cantine/commit/d08873570f36d4fded815fc8d5a7d8abaa8cdfdb))
* **Validata:** Achats: Rendre le schéma de données compatible TableSchema ([#4889](https://github.com/betagouv/ma-cantine/issues/4889)) ([5a8a134](https://github.com/betagouv/ma-cantine/commit/5a8a1347634ac057ce9d22beac1a5bc7e2cb4a2f))


### Améliorations

* **Imports de masse:** Achats: utiliser le nouveau schema amélioré pour l'affichage de la doc aux utilisateurs ([#4926](https://github.com/betagouv/ma-cantine/issues/4926)) ([4ea7b28](https://github.com/betagouv/ma-cantine/commit/4ea7b2811c9b462671304ae1f26101b487526deb))


### Corrections (bugs, typos...)

* **ETL:** Corriger l'appel à la tâche Celery d'export + modifie la fréquence à journalier (sauf weekend) ([#4929](https://github.com/betagouv/ma-cantine/issues/4929)) ([3b01a3f](https://github.com/betagouv/ma-cantine/commit/3b01a3fa932f92f2fa58a62c703cb7d93791b823))
* **ETL:** Les départements et régions vides sont mal gérés ([#4935](https://github.com/betagouv/ma-cantine/issues/4935)) ([fe3793c](https://github.com/betagouv/ma-cantine/commit/fe3793cc61adb9fe78d2a342570d6a0224e6b31c))
* **Import de Masse:** Achats: différents correctifs suite au test de la nouvelle page ([#4942](https://github.com/betagouv/ma-cantine/issues/4942)) ([69b3ced](https://github.com/betagouv/ma-cantine/commit/69b3ced007350c1964f8abf410fe73b9a319dfc2))
* **Imports de masse:** Achats: enlève temporairement le picto svg (souci de build vue 3) ([#4930](https://github.com/betagouv/ma-cantine/issues/4930)) ([4002a33](https://github.com/betagouv/ma-cantine/commit/4002a33d9675ac39cf0163ec963c94242ab14776))


### Technique

* **deps:** bump virtualenv from 20.26.5 to 20.26.6 ([#4919](https://github.com/betagouv/ma-cantine/issues/4919)) ([2279c43](https://github.com/betagouv/ma-cantine/commit/2279c436fbef423f969792253d6a67d6f9679090))
* **ETL:** Précharger les champs Many To Many [#4931](https://github.com/betagouv/ma-cantine/issues/4931) ([#4932](https://github.com/betagouv/ma-cantine/issues/4932)) ([eec3c62](https://github.com/betagouv/ma-cantine/commit/eec3c6283d8aab9ebae98ff1d122e3eb0e8bc064))
* **Review apps:** création d'un hook dédié pour le prebuild ([#4945](https://github.com/betagouv/ma-cantine/issues/4945)) ([45b2c5d](https://github.com/betagouv/ma-cantine/commit/45b2c5dd49059df5b43f6320a768edaf4d4cc9ce))
* **Review apps:** spécifie la version de python ([#4950](https://github.com/betagouv/ma-cantine/issues/4950)) ([526be60](https://github.com/betagouv/ma-cantine/commit/526be60f9faefb3829ab0c4df428c98ae4ceb19b))
* **Tunnel gaspillage:** Simplification et homogénéisation des règles sur le début et la fin ([#4941](https://github.com/betagouv/ma-cantine/issues/4941)) ([9da5256](https://github.com/betagouv/ma-cantine/commit/9da52562c4456ccb4aa92b9e740dc452e80ab3e4))

## [2025.2.0](https://github.com/betagouv/ma-cantine/compare/v2025.1.0...v2025.2.0) (2025-01-17)


### Nouveautés

* **Metabase:** Ajout champ email ([#4925](https://github.com/betagouv/ma-cantine/issues/4925)) ([36ba9f7](https://github.com/betagouv/ma-cantine/commit/36ba9f7792fd3feae7752ba1b9597170eae44b55))
* **Metabase:** Ajout du champ code commune INSEE dans le modèle TD ([#4880](https://github.com/betagouv/ma-cantine/issues/4880)) ([4469e74](https://github.com/betagouv/ma-cantine/commit/4469e7438d853cbbbae0780e6b81bca01657f4fc))


### Améliorations

* **Cantines:** Card : afficher le badge 'Non-télédéclarée' en rouge ([#4902](https://github.com/betagouv/ma-cantine/issues/4902)) ([ee09a82](https://github.com/betagouv/ma-cantine/commit/ee09a82063552280051c0d8b29232924a01e6ca6))
* **Cantines:** Card : cacher le badge 'Publiée' ([#4901](https://github.com/betagouv/ma-cantine/issues/4901)) ([7c75af9](https://github.com/betagouv/ma-cantine/commit/7c75af92c57bf8e721eb81dd03807bd44171bed0))


### Documentation

* **Docker:** Création d'une doc dédiée ([#4922](https://github.com/betagouv/ma-cantine/issues/4922)) ([8c02d0d](https://github.com/betagouv/ma-cantine/commit/8c02d0dd9264762ad9e71fb2f8775879647a58e3))


### Technique

* **Cantines:** Serializer : remplace PublicationStatusMixin par une property sur le modèle ([#4900](https://github.com/betagouv/ma-cantine/issues/4900)) ([3050dcf](https://github.com/betagouv/ma-cantine/commit/3050dcf24e96f7e711c7bc5487ebfda87c10c1d1))
* **deps:** bump django from 5.0.8 to 5.0.11 ([#4904](https://github.com/betagouv/ma-cantine/issues/4904)) ([98cc4d8](https://github.com/betagouv/ma-cantine/commit/98cc4d8e39d98ddf6a781fca92c3b20a33cd0eda))
* **ETL:** Déplacer et renommer les schémas pour les exports ([#4913](https://github.com/betagouv/ma-cantine/issues/4913)) ([7436ee5](https://github.com/betagouv/ma-cantine/commit/7436ee54b02e684df29304d52e43790e200bbed8))
* **ETL:** Utilser QuerySet et Serializer pour publier les cantines dans Metabase ([#4884](https://github.com/betagouv/ma-cantine/issues/4884)) ([fe674ff](https://github.com/betagouv/ma-cantine/commit/fe674ff8df71992a619a020c7e34e28757a398d8))
* **Imports de masse:** Achats: renomme les fichiers de tests ([#4914](https://github.com/betagouv/ma-cantine/issues/4914)) ([3e42f1e](https://github.com/betagouv/ma-cantine/commit/3e42f1e986d3db9f06a18d69b316328b08d34397))
* **Imports de masse:** Cantines: renomme les fichiers de tests ([#4918](https://github.com/betagouv/ma-cantine/issues/4918)) ([bcab6d3](https://github.com/betagouv/ma-cantine/commit/bcab6d37ac59f46e0b54d3ae2e0b8f3c2c66f94e))
* **Imports de masse:** Diagnostics: renomme les fichiers de tests ([#4916](https://github.com/betagouv/ma-cantine/issues/4916)) ([4ab3cff](https://github.com/betagouv/ma-cantine/commit/4ab3cff30681095218ce0a0ea9c178340bee4929))

## [2025.1.0](https://github.com/betagouv/ma-cantine/compare/v2025.0.3...v2025.1.0) (2025-01-14)


### Nouveautés

* définition et séparation du worker dans Docker ([#4774](https://github.com/betagouv/ma-cantine/issues/4774)) ([48c555b](https://github.com/betagouv/ma-cantine/commit/48c555bc8539460e962bdcd98ea0cdd0efa30120))


### Améliorations

* **Imports achats:** supprimer les fichiers d'exemples excel & odf ([#4894](https://github.com/betagouv/ma-cantine/issues/4894)) ([086cea0](https://github.com/betagouv/ma-cantine/commit/086cea00fa46ffd52e7fce9b7ebe5a425817b980))
* **Imports cantines/diagnostics:** supprimer les fichiers d'exemples excel & odf ([#4892](https://github.com/betagouv/ma-cantine/issues/4892)) ([6269098](https://github.com/betagouv/ma-cantine/commit/6269098a94d6bef4939933b6620254fcab3ed763))


### Corrections (bugs, typos...)

* **Télédéclarations:** fix de l'année de fin (typo 2024 au lieu de 2025) ([#4890](https://github.com/betagouv/ma-cantine/issues/4890)) ([474d641](https://github.com/betagouv/ma-cantine/commit/474d6418382316e61f11b83823d5f8593a8bde6b))


### Documentation

* **Onboarding:** mise à jour de la doc de déploiement suite à la mise en place de release-please ([#4873](https://github.com/betagouv/ma-cantine/issues/4873)) ([4b7735d](https://github.com/betagouv/ma-cantine/commit/4b7735db630c06c787f5880405d72361bb087a3f))


### Technique

* écrire EGalim partout (au lieu d'EGAlim ou Egalim ou EGALIM) ([#4883](https://github.com/betagouv/ma-cantine/issues/4883)) ([4d0b877](https://github.com/betagouv/ma-cantine/commit/4d0b877a90b03d140dab8027399c79b2d9dca652))
* **Télédéclaration:** Nouvelles versions disponibles pour les documents d'aide ([#4885](https://github.com/betagouv/ma-cantine/issues/4885)) ([196bb10](https://github.com/betagouv/ma-cantine/commit/196bb1064660b2ee653dfc7448bba5cc8ffdba09))

## [2025.0.3](https://github.com/betagouv/ma-cantine/compare/v2025.0.2...v2025.0.3) (2025-01-10)


### Corrections (bugs, typos...)

* **Imports de masse:** Cantines : ajoute les accents à modèle_économique. ref [#4856](https://github.com/betagouv/ma-cantine/issues/4856) ([1f39743](https://github.com/betagouv/ma-cantine/commit/1f397434e65587b6e944b37add4d0edcd9367570))

## [2025.0.2](https://github.com/betagouv/ma-cantine/compare/v2025.0.1...v2025.0.2) (2025-01-10)


### Améliorations

* **Import fichiers:** Ajout d'une modale pour informer l'utilisateur sur la validation de son import et qu'il lui reste à le télédéclarer ([#4860](https://github.com/betagouv/ma-cantine/issues/4860)) ([9648800](https://github.com/betagouv/ma-cantine/commit/964880080d592c0c88c8ad57aade9701f9b065b6))
* **Imports de masse:** utiliser le schema JSON des cantines & diagnostics pour l'affichage aux utilisateurs ([#4856](https://github.com/betagouv/ma-cantine/issues/4856)) ([e0a5ea3](https://github.com/betagouv/ma-cantine/commit/e0a5ea329279af236a288f2048d98bd3b1a163c8))


### Corrections (bugs, typos...)

* **Imports de masse:** fix des URL qui pointent vers les schemas cantines & diagnostics. ref [#4856](https://github.com/betagouv/ma-cantine/issues/4856) ([6d4b93b](https://github.com/betagouv/ma-cantine/commit/6d4b93bb867b30ab7c459ca5829c5ab9da7a71e6))


### Documentation

* **Imports de masse:** ajout d'une section dans le README listant les schémas ([#4865](https://github.com/betagouv/ma-cantine/issues/4865)) ([ebb2aa6](https://github.com/betagouv/ma-cantine/commit/ebb2aa6bc10c8243d8430edc3e47a7ecdd7f1631))


### Technique

* enlève Helen de la liste des auto-reviewers ([#4872](https://github.com/betagouv/ma-cantine/issues/4872)) ([3247cd0](https://github.com/betagouv/ma-cantine/commit/3247cd0294078ba7dee1d9bcf5393152ba9275f4))
* **Vue-cli:** Cache les logs de build du frontend (webpack) ([#4876](https://github.com/betagouv/ma-cantine/issues/4876)) ([a96c0f2](https://github.com/betagouv/ma-cantine/commit/a96c0f24b28b589241a467361f3c44aa250e1cb3))

## [2025.0.1](https://github.com/betagouv/ma-cantine/compare/v2025.0.0...v2025.0.1) (2025-01-09)


### Améliorations

* **Imports de masse:** Indiquer que le header est obligatoire & expliciter le nom des colonnes ([#4858](https://github.com/betagouv/ma-cantine/issues/4858)) ([765cf61](https://github.com/betagouv/ma-cantine/commit/765cf61f5c78a7a3764a083a99f7b8577a2d39de))


### Corrections (bugs, typos...)

* **Imports de masse:** Cantines : enlève annee_bilan du schema ([#4868](https://github.com/betagouv/ma-cantine/issues/4868)) ([e5e0eaf](https://github.com/betagouv/ma-cantine/commit/e5e0eaf7caf1246837fb71237901fb930862069f))
* **Imports de masse:** Diagnostics : corrige les position des champs siret & nom ([#4869](https://github.com/betagouv/ma-cantine/issues/4869)) ([5cabc7c](https://github.com/betagouv/ma-cantine/commit/5cabc7cd80fc0bb46a1d253f43ed56dac1734ca8))
* **Imports de masse:** Diagnostics : corrige une typo (boulangzrie) ([#4863](https://github.com/betagouv/ma-cantine/issues/4863)) ([4ffa49d](https://github.com/betagouv/ma-cantine/commit/4ffa49d80d3e8149f59fec383261faca22996311))
* **Imports de masse:** Diagnostics : généralise le nommage du champ nombre_satellites ([#4870](https://github.com/betagouv/ma-cantine/issues/4870)) ([95a1dd4](https://github.com/betagouv/ma-cantine/commit/95a1dd448c8ba444e5dae5483b19894205a7f9ff))
* **Imports de masse:** Diagnostics : généralise le nommage du champ siret_livreur_repas ([#4871](https://github.com/betagouv/ma-cantine/issues/4871)) ([07cecad](https://github.com/betagouv/ma-cantine/commit/07cecad6616bb962408365ad697f76829474e9bf))
* **Imports de masse:** ré-ajoute la ligne indiquant aux utilisateurs que l'ordre des champs est important. ref [#4804](https://github.com/betagouv/ma-cantine/issues/4804) ([81f3413](https://github.com/betagouv/ma-cantine/commit/81f3413e5e2d1a9d3645591ee933b2e51f00e459))
* **Logo:** Changement de Marianne ([#4866](https://github.com/betagouv/ma-cantine/issues/4866)) ([9eddea7](https://github.com/betagouv/ma-cantine/commit/9eddea7ee914f7bad2b8b4da0e90a9be9fdb2bad))


### Technique

* **Import de masse:** basculer la logique de documentation (schema -&gt; table) dans un composant dédié ([#4854](https://github.com/betagouv/ma-cantine/issues/4854)) ([7f65351](https://github.com/betagouv/ma-cantine/commit/7f65351b6085fccacd428d4b5ff7a6c2fea633a6))

## [2025.0.0](https://github.com/betagouv/ma-cantine/compare/v2024.14.0...v2025.0.0) (2025-01-07)


### Améliorations

* **Footer et Header:** Changement du nom du ministère ([#4849](https://github.com/betagouv/ma-cantine/issues/4849)) ([3543871](https://github.com/betagouv/ma-cantine/commit/3543871cb78feecb909b3188ef31ec82862591e4))
* **Import de masse:** utiliser le schema JSON des achats pour l'affichage du tableau aux utilisateurs ([#4832](https://github.com/betagouv/ma-cantine/issues/4832)) ([bfffc29](https://github.com/betagouv/ma-cantine/commit/bfffc2982984f9b9675911efa84151299a312de6))
* **Imports de masse:** Mise à jour des fichiers templates ([#4845](https://github.com/betagouv/ma-cantine/issues/4845)) ([faadb5a](https://github.com/betagouv/ma-cantine/commit/faadb5a13c713fefa5725bf2d5a066d1a3edb7fb))
* **Télédéclaration:** Amélioration des messages de modification d'une télédéclaration ([#4850](https://github.com/betagouv/ma-cantine/issues/4850)) ([9547a68](https://github.com/betagouv/ma-cantine/commit/9547a6843f8153df11f09523e372109391d13cac))


### Corrections (bugs, typos...)

* **Import de masse:** fix de l'URL qui pointe vers le schema. ref [#4832](https://github.com/betagouv/ma-cantine/issues/4832) ([ef262b0](https://github.com/betagouv/ma-cantine/commit/ef262b06e3d817963b480fe4a5f7b562f655f38e))
* **Nom du ministère:** Changement de nom ([#4852](https://github.com/betagouv/ma-cantine/issues/4852)) ([4d6689a](https://github.com/betagouv/ma-cantine/commit/4d6689a04b226225417fab6c442c83fc8222825c))


### Technique

* **deps:** bump django-modelcluster from 6.3 to 6.4 ([#4815](https://github.com/betagouv/ma-cantine/issues/4815)) ([422d3c4](https://github.com/betagouv/ma-cantine/commit/422d3c403bb249a68988196245ab87a1b8ca9822))
* **deps:** bump pypdf from 4.2.0 to 5.1.0 ([#4816](https://github.com/betagouv/ma-cantine/issues/4816)) ([2d1f02c](https://github.com/betagouv/ma-cantine/commit/2d1f02c5967e9df82ff01fa58e537ef1af8112bd))
* **deps:** bump sqlparse from 0.5.1 to 0.5.3 ([#4818](https://github.com/betagouv/ma-cantine/issues/4818)) ([0264871](https://github.com/betagouv/ma-cantine/commit/02648712a7a0a0cd165b7162d499f150a813330f))
* release 2025.0.0 ([e284e52](https://github.com/betagouv/ma-cantine/commit/e284e527f007d99154455d8f309ae6a998511d47))

## [2024.14.0](https://github.com/betagouv/ma-cantine/compare/v2024.13.1...v2024.14.0) (2025-01-06)


### Nouveautés

* **open-data:** Publication jeu données résultat de la campagne 2023 ([#4814](https://github.com/betagouv/ma-cantine/issues/4814)) ([eb53535](https://github.com/betagouv/ma-cantine/commit/eb5353588fb9ffa66b784065e76f2ccfa413a555))


### Améliorations

* **Imports de masse:** Rendre le header obligatoire pour les achats ([#4794](https://github.com/betagouv/ma-cantine/issues/4794)) ([cdc88ef](https://github.com/betagouv/ma-cantine/commit/cdc88ef18155a55b5296a33758ebd48d68a26507))
* **Imports de masse:** Rendre le header obligatoire pour les cantines/diagnostics ([#4804](https://github.com/betagouv/ma-cantine/issues/4804)) ([853da75](https://github.com/betagouv/ma-cantine/commit/853da7554f670c3251635314ccabac65ca2f4ddd))
* **Tableau de bord:** L'affichage du bandeau de communication est conditionné avec une variable d'env dédiée ([#4801](https://github.com/betagouv/ma-cantine/issues/4801)) ([7f7964c](https://github.com/betagouv/ma-cantine/commit/7f7964c9ac10dbc7830f5d0ca2a62a51d5a70487))
* **Teledeclaration:** Améliore la visibilité du statut et de la progression de la télédéclaration ([#4803](https://github.com/betagouv/ma-cantine/issues/4803)) ([a5b12de](https://github.com/betagouv/ma-cantine/commit/a5b12de6d4a72622d74f71203fee9c2ace8642db))


### Corrections (bugs, typos...)

* ajout des dates de la campagne de télédéclaration pour 2024 ([#4824](https://github.com/betagouv/ma-cantine/issues/4824)) ([3d083ae](https://github.com/betagouv/ma-cantine/commit/3d083ae787dbf220004bb08967d38380a3d33cb2))
* **Mentions légales:** renommer Clevercloud en Clever Cloud. ref [#4725](https://github.com/betagouv/ma-cantine/issues/4725) ([1283870](https://github.com/betagouv/ma-cantine/commit/1283870f7e50ab813e537d8e6a9db53ad09e1b96))
* **Page Contactez-nous:** Le style doit être contraint à la page uniquement ([#4826](https://github.com/betagouv/ma-cantine/issues/4826)) ([7b1ec18](https://github.com/betagouv/ma-cantine/commit/7b1ec18ba832a7b9a2cf0e34ceaa5214c84cf515))


### Documentation

* **Backup:** Comment restaurer un backup en locale et comment recuperer les IDs d'objets supprimées ([#4771](https://github.com/betagouv/ma-cantine/issues/4771)) ([73de9ba](https://github.com/betagouv/ma-cantine/commit/73de9ba1b6c6b9fe843a267053b2ca3f6f9a6090))


### Technique

* **CGU:** Migration de la page sur vue 3 ([#4828](https://github.com/betagouv/ma-cantine/issues/4828)) ([192e10f](https://github.com/betagouv/ma-cantine/commit/192e10f12fa53f1214eebc9b5e47959d8b290fb9))
* **Déclaration d'accessibilité:** Migration de la page sur vue 3 ([#4830](https://github.com/betagouv/ma-cantine/issues/4830)) ([71fbbd9](https://github.com/betagouv/ma-cantine/commit/71fbbd9c90cfd57a5e5541f64874c26f843dd8b8))
* **Dependabot:** change la fréquence de weekly à monthly 🤖 ([#4806](https://github.com/betagouv/ma-cantine/issues/4806)) ([9031773](https://github.com/betagouv/ma-cantine/commit/9031773fb4de132880f089d916dfee834cf49942))
* **deps-dev:** bump eslint from 9.15.0 to 9.17.0 in /2024-frontend ([12b334b](https://github.com/betagouv/ma-cantine/commit/12b334b478f82edfb22f05d964851227f912a277))
* **deps-dev:** bump prettier from 3.3.3 to 3.4.2 in /2024-frontend ([#4731](https://github.com/betagouv/ma-cantine/issues/4731)) ([85fa2da](https://github.com/betagouv/ma-cantine/commit/85fa2da97bc58b855aebd2b4cb00da94eb8a9317))
* **deps-dev:** bump sass from 1.81.0 to 1.83.0 in /frontend ([db60342](https://github.com/betagouv/ma-cantine/commit/db603426f7ed19c33df34ab10cbcee47efde5c9e))
* **deps-dev:** bump vite-plugin-vue-devtools in /2024-frontend ([5fda145](https://github.com/betagouv/ma-cantine/commit/5fda1459b2c8ce209d033f5f35742296d8a58ff0))
* **deps:** bump @vueuse/core from 11.3.0 to 12.0.0 in /2024-frontend ([a7bd3b6](https://github.com/betagouv/ma-cantine/commit/a7bd3b6a93a7dfe7cce23b51d726dac35fa88ea6))
* **deps:** bump astroid from 3.3.5 to 3.3.6 ([#4737](https://github.com/betagouv/ma-cantine/issues/4737)) ([140aabd](https://github.com/betagouv/ma-cantine/commit/140aabd3cd61c6c7d4decf782aba2ac71b4b81d8))
* **deps:** bump djlint from 1.34.1 to 1.36.3 ([#4740](https://github.com/betagouv/ma-cantine/issues/4740)) ([f8da40e](https://github.com/betagouv/ma-cantine/commit/f8da40e510a908d40bf0b26890db343fd78f56f5))
* **deps:** bump nanoid from 3.3.7 to 3.3.8 in /2024-frontend ([#4761](https://github.com/betagouv/ma-cantine/issues/4761)) ([58070ec](https://github.com/betagouv/ma-cantine/commit/58070ece1d1ef2adc18291ea0010425ffc92bf64))
* **deps:** bump pinia from 2.2.6 to 2.3.0 in /2024-frontend ([5faf279](https://github.com/betagouv/ma-cantine/commit/5faf2791899eaa02994e120fc85f0291ee586040))
* **deps:** bump tomli from 2.0.1 to 2.2.1 ([#4738](https://github.com/betagouv/ma-cantine/issues/4738)) ([4bc620e](https://github.com/betagouv/ma-cantine/commit/4bc620e5e7eb0a6478b1eb2467c36ee3d3019143))
* **deps:** bump vue-router from 4.4.5 to 4.5.0 in /2024-frontend ([49f576b](https://github.com/betagouv/ma-cantine/commit/49f576b271b3cf5a0c57aaa2a86a37ade167efcc))
* **deps:** bump wrapt from 1.16.0 to 1.17.0 ([#4736](https://github.com/betagouv/ma-cantine/issues/4736)) ([3bd2c93](https://github.com/betagouv/ma-cantine/commit/3bd2c934b807d808fbb3744d9e7f8627f89e4125))
* **Mentions légales:** enlève des classes inutiles ou inutilisées ([#4829](https://github.com/betagouv/ma-cantine/issues/4829)) ([9d88459](https://github.com/betagouv/ma-cantine/commit/9d88459c6d249becf347f2258f98e8f7849e0bcf))
* **Review apps:** ajout du lien vers l'environment github 'review-apps'. ref [#4825](https://github.com/betagouv/ma-cantine/issues/4825) ([11d23f2](https://github.com/betagouv/ma-cantine/commit/11d23f2060c8361180a8b9973926eea906e9cc83))
* **Review apps:** première configuration des review apps avec Clever Cloud ([#4825](https://github.com/betagouv/ma-cantine/issues/4825)) ([28b0d61](https://github.com/betagouv/ma-cantine/commit/28b0d61205b151f1e4f15403404db8423e027d66))
* **Review apps:** remplace la version par v1.1.1. ref [#4825](https://github.com/betagouv/ma-cantine/issues/4825) ([712aafc](https://github.com/betagouv/ma-cantine/commit/712aafcb533f3a55e2aec58b5a5d2f2ecdbdd163))

## [2024.13.1](https://github.com/betagouv/ma-cantine/compare/v2024.13.0...v2024.13.1) (2024-12-18)


### Améliorations

* **Achats:** Admin: Quelques améliorations dans la vue list (lien vers la cantine, colonne Suppr, date de création) ([#4791](https://github.com/betagouv/ma-cantine/issues/4791)) ([b406645](https://github.com/betagouv/ma-cantine/commit/b406645f3ca0afa63df69bc29885fbd81000a00b))
* **Cantine synthèse:** réorganise les champs suite aux modifications dans le formulaire ([#4793](https://github.com/betagouv/ma-cantine/issues/4793)) ([62611c0](https://github.com/betagouv/ma-cantine/commit/62611c073ef08602e640b4db080f446606a3e64a))
* **Contactez-Nous:** Migration de la page sur vue3 ([#4773](https://github.com/betagouv/ma-cantine/issues/4773)) ([f34f533](https://github.com/betagouv/ma-cantine/commit/f34f53386c21b1d7b23fe2305ff65f1db0d8bbec))
* **Diagnostique Approvisionnement:** Rendre l'antisèche des achats plus visible ([#4779](https://github.com/betagouv/ma-cantine/issues/4779)) ([998676d](https://github.com/betagouv/ma-cantine/commit/998676d0ac35558e559b700bf8532535b1eb4d58))
* **Formulaire cantine:** Affiche le champ 'Administration de tutelle' seulement pour les cantines publiques ([#4788](https://github.com/betagouv/ma-cantine/issues/4788)) ([b374d29](https://github.com/betagouv/ma-cantine/commit/b374d2923cb19aec2352d41a978aeae46595a41c))
* **Matomo:** Ajout du tracking sur notre frontend vue3 ([#4796](https://github.com/betagouv/ma-cantine/issues/4796)) ([c02b89a](https://github.com/betagouv/ma-cantine/commit/c02b89abc8f7224117a6ff304f86ac6301a25ce4))
* **Secteurs:** Admin: afficher la colonne "Ministère de tutelle" ([#4785](https://github.com/betagouv/ma-cantine/issues/4785)) ([e0222a0](https://github.com/betagouv/ma-cantine/commit/e0222a0b5ff75d636e43f567b4bd35ac45b00ac4))


### Corrections (bugs, typos...)

* **Contact Page:** l'image empêchait de build le frontend vu3 ([#4800](https://github.com/betagouv/ma-cantine/issues/4800)) ([cf6ed12](https://github.com/betagouv/ma-cantine/commit/cf6ed12dfe1c2b0f4c58330c061bfa5b36323dc1))
* **Tableau de bord:** Pour l'année en cours, afficher la graphe appro des achats si l'outil suivi achats est utilisé ([#4762](https://github.com/betagouv/ma-cantine/issues/4762)) ([f963e11](https://github.com/betagouv/ma-cantine/commit/f963e11fe785765af4af6c57f9adca5a7a14f805))


### Documentation

* **Onboarding:** Ajout section magic token ([#4776](https://github.com/betagouv/ma-cantine/issues/4776)) ([09f242a](https://github.com/betagouv/ma-cantine/commit/09f242add240b1c3951c055bae78fd6cfee608b4))


### Technique

* Ajoute une nouvelle section 'Documentation' dans nos release ([#4792](https://github.com/betagouv/ma-cantine/issues/4792)) ([5b5b19b](https://github.com/betagouv/ma-cantine/commit/5b5b19bc7f4232e2fd55aa3f9c0be5a6aa5d21fe))
* **deps-dev:** Bump numpy from 2.0.0 to 2.2.0 ([#4739](https://github.com/betagouv/ma-cantine/issues/4739)) ([e5eae34](https://github.com/betagouv/ma-cantine/commit/e5eae3482150095c660a19060cbd54fca412ac90))

## [2024.13.0](https://github.com/betagouv/ma-cantine/compare/v2024.12.0...v2024.13.0) (2024-12-12)


### Nouveautés

* **Diagnostique:** nouveau champ service_type pour stocker le type de service proposé par la cantine ([#4720](https://github.com/betagouv/ma-cantine/issues/4720)) ([0e57f40](https://github.com/betagouv/ma-cantine/commit/0e57f40248ab42eab95d05440e77fd078664a5fb))
* **Tunnel diagnostique:** Menu végé : nouvelle étape "options proposées aux convives" ([#4727](https://github.com/betagouv/ma-cantine/issues/4727)) ([c57a5cc](https://github.com/betagouv/ma-cantine/commit/c57a5cc02beabd085fde2915744e04562023e7f6))


### Améliorations

* **Formulaire cantine:** ajout de titre de sections, remonte 2 champs ([#4759](https://github.com/betagouv/ma-cantine/issues/4759)) ([fd8144d](https://github.com/betagouv/ma-cantine/commit/fd8144d78d2b700bf531d3bdc61b97370fcb9d0d))
* **Teledeclaration:** Changement des dates et des liens pour l'ouverture de campagne 2025 ([#4765](https://github.com/betagouv/ma-cantine/issues/4765)) ([11f7b15](https://github.com/betagouv/ma-cantine/commit/11f7b150cf9dd1f6e5b77b8ace723c9c2026a9fe))


### Corrections (bugs, typos...)

* **Diagnostic:** N'accepte pas les valeurs moins de 0 ([#4766](https://github.com/betagouv/ma-cantine/issues/4766)) ([8fc78ec](https://github.com/betagouv/ma-cantine/commit/8fc78ecaf9514017d16dbe39964b60ce2b183b00))
* **Import achats:** Améliorer le message d'erreur pour un fichier du mauvais format ([#4767](https://github.com/betagouv/ma-cantine/issues/4767)) ([3b6bdda](https://github.com/betagouv/ma-cantine/commit/3b6bdda193cbf158004517fd975d09eb7d84326b))
* **Import cantines:** reparer le cas où on veut ajouter des gestionnaires mais on n'a pas des colonnes vides en plus ([#4754](https://github.com/betagouv/ma-cantine/issues/4754)) ([9d25df1](https://github.com/betagouv/ma-cantine/commit/9d25df1e4e0c7a64898ad5014969807ec0e2fffc))


### Technique

* **api:** Suppression de la création d'une télédéclaration depuis l'API par une tierce application ([#4723](https://github.com/betagouv/ma-cantine/issues/4723)) ([eaeaa91](https://github.com/betagouv/ma-cantine/commit/eaeaa91bd1eaf20a1e6c0584040514fedf1159ee))

## 2024.12.0 (2024-12-11)


### Nouveautés

* **Accueil gestionnaire:** rendre le tableau actions plus trouvable (affichage liste) ([#4746](https://github.com/betagouv/ma-cantine/issues/4746)) ([164c074](https://github.com/betagouv/ma-cantine/commit/164c0748808bef25cd48a8f4791b32efd20eb821))
* **Cantines:** Renommage du label "Ministère de tutelle" ([#4719](https://github.com/betagouv/ma-cantine/issues/4719)) ([9ac31f2](https://github.com/betagouv/ma-cantine/commit/9ac31f2dd0200a5e54c3ee03279e679f36da0b3d))


### Améliorations

* **Mentions légales:** Migration de la page sur vue 3 ([#4725](https://github.com/betagouv/ma-cantine/issues/4725)) ([74ad0c2](https://github.com/betagouv/ma-cantine/commit/74ad0c2203b8575be8efa0547e9bc3e77aba290a))


### Technique

* Ajoute un nouveau type 'improve' dans la config release-please ([#4758](https://github.com/betagouv/ma-cantine/issues/4758)) ([db97d73](https://github.com/betagouv/ma-cantine/commit/db97d73118315feca91e88fdab83da56dcdb6692))
* **Diagnostique:** renomme les enum végé (MenuType & MenuFrequency) pour clarifier ([#4717](https://github.com/betagouv/ma-cantine/issues/4717)) ([b64642c](https://github.com/betagouv/ma-cantine/commit/b64642c53f3700770d213def830bd6dd382b6ef5))
* Github Action pour checker que le nom des PR respecte le format Conventional Commits ([#4700](https://github.com/betagouv/ma-cantine/issues/4700)) ([adbec3c](https://github.com/betagouv/ma-cantine/commit/adbec3cae0518426c853730148a27446b4108bd8))
* Github Action pour lancer release-please ([#4701](https://github.com/betagouv/ma-cantine/issues/4701)) ([2ab220b](https://github.com/betagouv/ma-cantine/commit/2ab220b5d01440f33d815396239de08565d754b6))
* Création d'un script pour corriger l'erreur Webpack ERR_OSSL_EVP_UNSUPPORTED au lancement de l'app en local


## [2024-12-09](https://github.com/betagouv/ma-cantine/compare/2024-11-29...2024-12-09)

### Outil suivi déchets alimentaires

- Tunnel gaspillage alimentaire : ajouter plus de contexte dans la synthèse évaluation déchets

### Tunnel bilan/TD

- Menu végé : changements cosmétiques sur l'étape 1, renommer le champ de l'étape 2
- Option pour ajouter des évaluations déchets alimentaires depuis le tunnel bilan gaspillage

- refactor(Page Ma Collectivité) : Maj des filtres des diagnostics afin d'avoir les mêmes données que le rapport

### Bug fix

- fix(Tunnel Diagnostique): Gaspillage: répare la fermeture de la modale XP réservation

### Téchnique

- CI : Homogénéisation des versions utilisées par pre-commit pour vue3
- MAJ dépendences

## New Contributors

- @Charline-L made their first contribution in https://github.com/betagouv/ma-cantine/pull/4728

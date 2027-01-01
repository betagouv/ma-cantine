-- Pilotage de la campagne de télédéclaration pour les RSPE (tableau de bord Metabase).
-- Une ligne par restaurant du périmètre État et par année de données, Armées incluses
-- (est_armees sépare le tableau commun du tableau Armées). n-1 = la ligne de l'année précédente.
-- Restaurant, tutelle et gestionnaires : état du jour (mart_cantines), pas celui figé dans la TD.
-- Les chiffres diffèrent donc du bilan SPE (mart_spe_bilan, figé au 29/04 n+1).
-- Indicateurs de la mesure 10 : repris de mart_teledeclarations, vides sans TD retenue.
-- Cibles absentes : les questions Metabase les lisent dans la table téléversée par la DGAL
-- (modèle 3737), pour qu'une correction apparaisse tout de suite. Le calendrier téléversé
-- (modèle 3738) sert au jour de campagne.
-- Adresses des gestionnaires : sans les comptes de l'équipe ma cantine (is_staff ou is_dev).
-- Origine France des viandes et volailles : les deux valeurs seulement quand la TD renseigne
-- l'origine France (champ facultatif), pour une part somme / somme non sous-estimée.
-- Source de saisie : celle du bilan retenu (pour un satellite généré, celle du bilan du groupe).
-- date_mise_a_jour : heure du run dbt (Paris), pour la carte « données à jour au ».

with perimetre as (
    select * from {{ ref('int_spe_perimetre') }}
),

cantines as (
    select * from {{ ref('mart_cantines') }}
),

statuts as (
    select * from {{ ref('int_campagne_statut') }}
),

teledeclarations as (
    select * from {{ ref('mart_teledeclarations') }}
),

-- source de saisie des TD ; (canteen_id, teledeclaration_id) est unique hors bilans orphelins
sources_saisie as (
    select
        canteen_id,
        teledeclaration_id,
        creation_source
    from {{ ref('stg_teledeclarations') }}
    where canteen_id is not null
),

-- Gestionnaires par cantine, sans les comptes de l'équipe ma cantine : rattachés à de
-- nombreux restaurants pour l'accompagnement, ils ne sont pas à relancer
gestionnaires as (
    select
        m.canteen_id,
        string_agg(u.email, ', ' order by u.email)         as adresses
    from {{ ref('stg_canteen_managers') }} as m
    inner join {{ ref('stg_users') }} as u on m.user_id = u.user_id
    where
        not coalesce(u.is_staff, false)
        and not coalesce(u.is_dev, false)
    group by m.canteen_id
),

campagnes as (
    select * from {{ ref('stg_spe_campagnes') }}
),

-- date et heure du run de nuit, à l'heure de Paris
aujourdhui as (
    select
        (now() at time zone 'Europe/Paris')::date                       as jour,
        date_trunc('minute', now() at time zone 'Europe/Paris')         as maintenant
)

select
    -- restaurant
    c.id                                                        as canteen_id,
    c.siret,
    -- renseigné par l'application pour les cantines sans SIRET (satellites de groupe surtout)
    c.siren_unite_legale,
    c.nom,
    c.groupe_id,
    g.nom                                                       as groupe_nom,
    c.type_production,
    c.type_gestion,
    {{ libelle_type_production('c.type_production') }}          as type_production_lib,
    {{ libelle_type_gestion('c.type_gestion') }}                as type_gestion_lib,
    c.nbre_repas_jour,
    c.nbre_repas_an,
    c.date_creation::date                                       as date_inscription,  -- UTC
    c.date_modification                                         as date_modification_inscription,  -- UTC

    -- périmètre
    p.perimetre_key,
    p.perimetre_lib,
    p.pole_ministeriel,
    p.ordre_affichage,
    p.est_armees,
    -- direction : préfixe du nom, avant le premier « - » entouré d'espaces. Préfixes arrêtés par les
    -- ministères et la DGAL (21/12/2026) ; tout autre nom de la Justice et du MEF : « Sans préfixe »
    case
        when p.perimetre_key not in ('justice_hors_pjj', 'justice_pjj', 'economie') then null
        when
            p.perimetre_key in ('justice_hors_pjj', 'justice_pjj')
            and split_part(c.nom, ' - ', 1) in ('RA', 'DGAP_RD', 'DGAP_RM', 'DPJJ')
            then split_part(c.nom, ' - ', 1)
        when
            p.perimetre_key = 'economie'
            and split_part(c.nom, ' - ', 1) in ('DGFiP', 'ASFR', 'Insee', 'DGDDI')
            then split_part(c.nom, ' - ', 1)
        else 'Sans préfixe'
    end                                                         as direction,

    -- secteur : les libellés ne contiennent pas de virgule (macro libelles_secteurs)
    c.secteurs,
    case when c.secteurs like '%,%' then 'Secteurs multiples' else c.secteurs end
                                                                as secteur,

    -- géographie
    c.code_insee_commune,
    c.libelle_commune,
    c.departement,
    c.departement_lib,
    c.region,
    c.region_lib,

    -- gestionnaires hors équipe ma cantine ; relance d'un satellite : les gestionnaires de son
    -- groupe, sinon les siens
    gc.adresses                                                 as adresses_gestionnaires,
    coalesce(gg.adresses, gc.adresses)                          as adresses_relance,

    -- statut de l'année
    s.annee,
    s.statut_td,
    -- les deux publics de relance (décision DGAL du 15/12/2026) ; une TD déposée mais non retenue
    -- est à corriger, donc du côté « saisie commencée »
    case
        when s.statut_td = 'Télédéclaré'                            then 'Télédéclaré'
        when s.statut_td = 'En cours' or s.td_deposee_non_retenue   then 'Saisie commencée, non télédéclarée'
        else                                                             'Aucune saisie'
    end                                                         as statut_relance,
    s.teledeclaration_id,
    s.date_teledeclaration,
    s.date_debut_saisie,
    s.date_modification_saisie,
    s.date_modification_bilan,
    s.td_complete,
    s.td_generee_par_groupe,
    s.en_cours_via_groupe,
    s.td_deposee_non_retenue,

    -- source de saisie de la TD retenue
    case
        when t.teledeclaration_id is null           then null
        when ss.creation_source = 'APP'             then 'Application ma cantine'
        when ss.creation_source = 'IMPORT'          then 'Import de fichier'
        when ss.creation_source = 'API'             then 'Logiciel via l''API'
        when ss.creation_source = 'ADMIN'           then 'Équipe ma cantine'
        else                                             'Non renseignée'
    end                                                         as source_saisie,

    -- jour de campagne : 1 = jour d'ouverture (calendrier de la DGAL) ; vide sans calendrier
    s.date_teledeclaration - cal.date_ouverture + 1             as jour_campagne_teledeclaration,
    (select jour from aujourdhui) - cal.date_ouverture + 1      as jour_campagne_aujourdhui,
    -- le restaurant avait-il télédéclaré l'année précédente à ce même jour de campagne ?
    case
        when cal.date_ouverture is null or cal_n1.date_ouverture is null then null
        else coalesce(
            s1.date_teledeclaration - cal_n1.date_ouverture + 1
            <= (select jour from aujourdhui) - cal.date_ouverture + 1,
            false
        )
    end                                                         as teledeclare_n1_au_meme_jour,

    -- mesure 10 : valeurs à réagréger (somme / somme dans Metabase)
    t.valeur_totale,
    t.valeur_bio_agg,
    t.valeur_egalim_agg,
    t.valeur_viandes_et_poissons,
    t.valeur_viandes_et_poissons_egalim,
    -- total sans condition : dénominateur de la part d'origine France du bilan SPE, où l'origine
    -- non renseignée compte pour zéro
    t.valeur_viandes_volailles,
    -- origine France des viandes et volailles, seulement si la TD renseigne les deux valeurs
    case
        when t.valeur_viandes_volailles_france is not null then t.valeur_viandes_volailles
    end                                                         as valeur_viandes_volailles_avec_france,
    case
        when t.valeur_viandes_volailles is not null then t.valeur_viandes_volailles_france
    end                                                         as valeur_viandes_volailles_france,

    -- objectifs, seuils selon l'année et le territoire (macro seuil_egalim, même règle que les
    -- atteint_* de mart_teledeclarations)
    t.atteint_bio,
    t.atteint_egalim,
    t.atteint_viandes_et_poissons_egalim,
    -- pour tous les restaurants : département figé dans la TD s'il y en a une, sinon département actuel
    {{ seuil_egalim(
        'libelle',
        's.annee',
        'case when t.teledeclaration_id is not null then t.cantine_departement else c.departement end'
    ) }}                                                        as seuil_applicable,

    -- végétarien, diversification
    t.choix_multiple,
    t.atteint_vege_quotidien,
    t.td_volet_diversification_complet,

    -- gaspillage, volet déclaratif de la TD
    t.diag_gaspi                                                as diagnostic_gaspillage,
    t.plan_action_gaspi                                         as plan_action_gaspillage,

    -- gaspillage, mesures (filtre 10 à 500 g par couvert déjà appliqué dans mart_teledeclarations)
    t.gaspi_total_mass_kg,
    t.gaspi_meal_count,
    t.gaspi_g_par_couvert,
    -- niveau ADEME sur le ratio non arrondi, comme int_spe_waste_by_canteen
    case
        when coalesce(t.gaspi_meal_count, 0) = 0                            then null
        when t.gaspi_total_mass_kg * 1000 / t.gaspi_meal_count <= 47        then 'Niveau 3'
        when t.gaspi_total_mass_kg * 1000 / t.gaspi_meal_count <= 74        then 'Niveau 2'
        when t.gaspi_total_mass_kg * 1000 / t.gaspi_meal_count <= 95        then 'Niveau 1'
        else                                                                     'Non atteint'
    end                                                         as niveau_ademe,

    -- heure du run dbt (Paris) ; les données sont celles de l'export de la nuit
    (select maintenant from aujourdhui)                         as date_mise_a_jour

from perimetre as p
inner join cantines as c on p.canteen_id = c.id
left join cantines as g on c.groupe_id = g.id
inner join statuts as s on p.canteen_id = s.canteen_id
-- teledeclaration_id n'est pas unique (satellites déclarés par un groupe) : jointure sur la cantine aussi
left join teledeclarations as t
    on s.canteen_id = t.canteen_id and s.teledeclaration_id = t.teledeclaration_id
left join sources_saisie as ss
    on t.canteen_id = ss.canteen_id and t.teledeclaration_id = ss.teledeclaration_id
left join gestionnaires as gc on c.id = gc.canteen_id
left join gestionnaires as gg on c.groupe_id = gg.canteen_id
left join campagnes as cal on s.annee = cal.annee
left join campagnes as cal_n1 on s.annee - 1 = cal_n1.annee
-- statut de l'année précédente, pour la comparaison au même jour de campagne
left join statuts as s1 on s.canteen_id = s1.canteen_id and s.annee - 1 = s1.annee

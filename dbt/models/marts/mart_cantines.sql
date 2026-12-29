-- Une ligne par cantine non supprimée.
-- Aligné sur trois références : le Registre national des cantines (RNC, open data,
-- `CanteenOpenDataSerializer`), l'observatoire et le rapport au parlement
-- (`mart_teledeclarations`). Les noms de colonnes reprennent ceux du modèle Metabase 964.

with source as (
    select * from {{ ref('int_canteens_enriched') }}
),

-- Chaîne vide → null sur les colonnes texte où les données en contiennent (relevé du
-- 05/10/2026). Une valeur vide n'est pas une valeur : sans ce nettoyage, un filtre
-- Metabase « est vide » ne la trouverait pas, et `''` se glisserait dans les listes de valeurs.
cantines as (
    select
        canteen_id,
        nullif(siret, '')                                   as siret,
        nullif(siren_unite_legale, '')                      as siren_unite_legale,
        groupe_id,
        nullif(central_producer_siret, '')                  as central_producer_siret,
        claimed_by_id,
        cantine_name,
        daily_meal_count,
        yearly_meal_count,
        nullif(production_type, '')                         as production_type,
        nullif(management_type, '')                         as management_type,
        nullif(economic_model, '')                          as economic_model,
        nullif(line_ministry, '')                           as line_ministry,
        is_spe,
        sector_list,
        nullif(city_insee_code, '')                         as city_insee_code,
        nullif(city, '')                                    as city,
        postal_code,
        department,
        department_lib,
        region,
        region_lib,
        epci,
        epci_lib,
        pat_list,
        pat_lib_list,
        declaration_donnees_2021,
        declaration_donnees_2022,
        declaration_donnees_2023,
        declaration_donnees_2024,
        declaration_donnees_2025,
        declaration_donnees_2026,
        is_petite_structure,
        has_manager,
        manager_count,
        manager_emails,
        creation_date,
        modification_date,
        creation_source,
        recherche_entreprises_status,
        recherche_entreprises_source,
        recherche_entreprises_fetch_date,
        etablissement_etat_administratif,
        etablissement_date_fermeture,
        etablissement_activite_principale,
        etablissement_activite_principale_naf25,
        etablissement_nom_commercial,
        etablissement_liste_enseignes,
        etablissement_liste_uai,
        etablissement_liste_finess,
        etablissement_adresse,
        etablissement_latitude,
        etablissement_longitude,
        unite_legale_etat_administratif,
        unite_legale_date_fermeture,
        unite_legale_nature_juridique,
        unite_legale_activite_principale,
        unite_legale_activite_principale_naf25,
        unite_legale_nom_complet,
        siege_siret,
        siege_etat_administratif,
        siege_activite_principale,
        siege_activite_principale_naf25,
        siege_nom_commercial,
        siege_liste_enseignes,
        siege_liste_uai,
        siege_liste_finess,
        siege_adresse,
        siege_latitude,
        siege_longitude,
        siege_commune
    from source
)

select
    canteen_id                                          as id,
    siret,
    siren_unite_legale,
    groupe_id,
    central_producer_siret                              as siret_cuisine_centrale,
    claimed_by_id,
    cantine_name                                        as nom,
    daily_meal_count                                    as nbre_repas_jour,
    yearly_meal_count                                   as nbre_repas_an,
    production_type                                     as type_production,
    management_type                                     as type_gestion,
    economic_model                                      as modele_economique,

    -- ministère : code dbt (justice éclaté en justice_pjj / justice_hors_pjj),
    -- libellé (= `line_ministry` dans le RNC) et regroupement SPE
    line_ministry                                       as ministere_tutelle,
    {{ libelle_ministere('line_ministry') }}            as ministere_tutelle_lib,
    {{ groupe_spe('line_ministry') }}                   as groupe_spe,
    is_spe,

    -- secteurs et catégories : libellés séparés par `,`, liste complète
    -- (= `sector_list` dans le RNC ; `categories` = catégories de tous les secteurs)
    {{ libelles_secteurs('sector_list') }}              as secteurs,
    {{ libelles_categories('sector_list') }}            as categories,
    coalesce(jsonb_array_length(sector_list::jsonb), 0) as nb_secteurs,

    city_insee_code                                     as code_insee_commune,
    city                                                as libelle_commune,
    postal_code                                         as code_postal,
    department                                          as departement,
    department_lib                                      as departement_lib,
    region,
    region_lib,
    epci,
    epci_lib,
    nullif(
        array_to_string(array(select jsonb_array_elements_text(pat_list::jsonb)), ','),
        ''
    )                                                   as pat_liste,
    nullif(
        array_to_string(array(select jsonb_array_elements_text(pat_lib_list::jsonb)), ','),
        ''
    )                                                   as pat_lib_liste,
    declaration_donnees_2021,
    declaration_donnees_2022,
    declaration_donnees_2023,
    declaration_donnees_2024,
    declaration_donnees_2025,
    declaration_donnees_2026,

    -- expérimentation « Petites structures » : champ calculé par l'application
    -- (data/models/canteen_petite_structure.py)
    is_petite_structure,

    -- Périmètre du RNC : `Canteen.objects.publicly_visible()` (data/models/canteen.py:90)
    -- exclut les groupes et les cantines des armées. Le `exclude` de Django garde les
    -- cantines sans valeur, d'où le `coalesce` (sinon null != 'groupe' vaudrait null).
    coalesce(production_type, '') != 'groupe'
    and coalesce(line_ministry, '') != 'armee'          as est_perimetre_rnc,

    -- = `active_on_ma_cantine` dans le RNC (`get_active_on_ma_cantine` dans
    -- api/serializers/canteen.py) : présence d'au moins un gestionnaire, rien de plus.
    has_manager                                         as active_sur_ma_cantine,

    manager_count                                       as nb_gestionnaires,
    manager_emails                                      as adresses_gestionnaires,
    creation_date::timestamp                            as date_creation,
    modification_date::date                             as date_modification,
    creation_source,

    -- API Recherche Entreprises (INSEE) : photo à la date du dernier passage de la commande
    -- (recherche_entreprises_date), pas du temps réel. Vide si jamais récupéré ou si le SIRET /
    -- SIREN a changé depuis. etablissement_* = la cantine (SIRET), vide pour une cantine qui n'a
    -- qu'un SIREN ; organisme_* = l'organisme gestionnaire (SIREN). Codes INSEE, sans libellés.
    recherche_entreprises_status                        as recherche_entreprises_statut,
    recherche_entreprises_source,
    recherche_entreprises_fetch_date::timestamp         as recherche_entreprises_date,
    etablissement_etat_administratif = 'F'              as etablissement_ferme,
    etablissement_date_fermeture,
    etablissement_activite_principale                   as etablissement_naf,
    etablissement_activite_principale_naf25             as etablissement_naf25,
    etablissement_nom_commercial,
    {{ liste_jsonb_to_string('etablissement_liste_enseignes') }} as etablissement_enseignes,
    {{ liste_jsonb_to_string('etablissement_liste_uai') }} as etablissement_uai,
    {{ liste_jsonb_to_string('etablissement_liste_finess') }} as etablissement_finess,
    etablissement_adresse,
    etablissement_latitude,
    etablissement_longitude,
    unite_legale_etat_administratif = 'C'               as organisme_cesse,
    unite_legale_date_fermeture                         as organisme_date_fermeture,
    unite_legale_nature_juridique                       as organisme_nature_juridique,
    -- catégories juridiques INSEE 4 (personne morale de droit public soumise au droit
    -- commercial) et 7 (personne morale et organisme soumis au droit administratif)
    left(unite_legale_nature_juridique, 1) in ('4', '7') as organisme_public,
    unite_legale_activite_principale                    as organisme_naf,
    unite_legale_activite_principale_naf25              as organisme_naf25,
    unite_legale_nom_complet                            as organisme_nom,
    -- siege_* = le siège de l'organisme (SIREN), pour les cantines avec SIRET comme avec SIREN :
    -- ce n'est pas la cantine (sauf siege_est_cantine), seulement une localisation approximative.
    siege_siret,
    siege_siret = siret                                 as siege_est_cantine,
    siege_etat_administratif = 'F'                      as siege_ferme,
    siege_activite_principale                           as siege_naf,
    siege_activite_principale_naf25                     as siege_naf25,
    siege_nom_commercial,
    {{ liste_jsonb_to_string('siege_liste_enseignes') }} as siege_enseignes,
    {{ liste_jsonb_to_string('siege_liste_uai') }} as siege_uai,
    {{ liste_jsonb_to_string('siege_liste_finess') }} as siege_finess,
    siege_adresse,
    siege_latitude,
    siege_longitude,
    siege_commune

from cantines

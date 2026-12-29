-- Toutes les cantines, y compris celles supprimées (soft delete).
-- Couche de base de stg_canteens : les consommateurs qui ont besoin des cantines
-- supprimées (dénominateurs SPE figés à une date de référence) lisent ce modèle.
with source as (
    select * from {{ source('datawarehouse', 'canteens_raw') }}
),

-- recherche_entreprises_data : extrait de l'API Recherche Entreprises, rempli à la main par la
-- commande canteen_update_recherche_entreprises_data_using_siret_or_siren. Gardé seulement s'il
-- porte sur l'identifiant actuel de la cantine (SIRET, à défaut SIREN), normalisé comme dans
-- l'application (espaces retirés) ; sinon ignoré, car un ancien SIRET fermé ferait passer pour
-- fermée une cantine qui l'a remplacé. `{}` (jamais récupéré) donne aussi des colonnes vides.
source_avec_recherche_entreprises as (
    select
        *,
        case
            when recherche_entreprises_data ->> 'query'
                = replace(
                    replace(coalesce(nullif(siret, ''), nullif(siren_unite_legale, '')), ' ', ''),
                    chr(160), ''
                )
            then recherche_entreprises_data
        end as re
    from source
),

renamed as (
    select
        id                          as canteen_id,
        siret,
        siren_unite_legale,
        groupe_id,
        creation_date,
        deletion_date,
        modification_date,
        creation_source,
        import_source,
        central_producer_siret,
        claimed_by_id,
        name                        as cantine_name,
        daily_meal_count,
        yearly_meal_count,
        production_type,
        management_type,
        economic_model,
        case
            when line_ministry = 'justice'
                 and sector_list::jsonb @> '["social_pjj"]'
            then 'justice_pjj'
            when line_ministry = 'justice'
            then 'justice_hors_pjj'
            else line_ministry
        end                 as line_ministry,
        sector_list,
        -- geo
        city_insee_code,
        city,
        postal_code,
        department,
        department_lib,
        region,
        region_lib,
        epci,
        epci_lib,
        pat_list,
        pat_lib_list,

        -- status
        is_filled,
        is_petite_structure,
        has_been_claimed,

        -- teledeclarations
        declaration_donnees_2021,
        declaration_donnees_2022,
        declaration_donnees_2023,
        declaration_donnees_2024,
        declaration_donnees_2025,
        declaration_donnees_2026,

        redacted_appro_years,
        publication_comments,
        quality_comments,
        waste_comments,
        diversification_comments,
        plastics_comments,
        information_comments,
        reservation_expe_participant,
        vegetarian_expe_participant,

        -- automated tasks
        siret_inconnu,
        siret_etat_administratif,

        -- API Recherche Entreprises : l'organisme gestionnaire (unite_legale, SIREN) et la
        -- cantine (etablissement, SIRET, null pour une cantine qui n'a qu'un SIREN).
        -- Chaque cast passe par un contrôle de format : l'INSEE masque certaines valeurs
        -- ([PROTÉGÉ], [NON-DIFFUSIBLE]) et un cast raté ferait échouer le run de nuit.
        re ->> 'status'                                         as recherche_entreprises_status,
        re ->> 'source'                                         as recherche_entreprises_source,
        (re ->> 'fetch_date')::timestamptz                      as recherche_entreprises_fetch_date,
        re -> 'unite_legale' ->> 'etat_administratif'           as unite_legale_etat_administratif,
        case
            when re -> 'unite_legale' ->> 'date_fermeture' ~ '^\d{4}-\d{2}-\d{2}$'
            then (re -> 'unite_legale' ->> 'date_fermeture')::date
        end                                                     as unite_legale_date_fermeture,
        re -> 'unite_legale' ->> 'nature_juridique'             as unite_legale_nature_juridique,
        re -> 'unite_legale' ->> 'activite_principale'          as unite_legale_activite_principale,
        re -> 'unite_legale' ->> 'activite_principale_naf25'    as unite_legale_activite_principale_naf25,
        case
            when re -> 'unite_legale' ->> 'nom_complet' !~ '^\[.*\]$'
            then re -> 'unite_legale' ->> 'nom_complet'
        end                                                     as unite_legale_nom_complet,
        re -> 'etablissement' ->> 'etat_administratif'          as etablissement_etat_administratif,
        case
            when re -> 'etablissement' ->> 'date_fermeture' ~ '^\d{4}-\d{2}-\d{2}$'
            then (re -> 'etablissement' ->> 'date_fermeture')::date
        end                                                     as etablissement_date_fermeture,
        re -> 'etablissement' ->> 'activite_principale'         as etablissement_activite_principale,
        re -> 'etablissement' ->> 'activite_principale_naf25'   as etablissement_activite_principale_naf25,
        case
            when re -> 'etablissement' ->> 'nom_commercial' !~ '^\[.*\]$'
            then re -> 'etablissement' ->> 'nom_commercial'
        end                                                     as etablissement_nom_commercial,
        -- liste JSON brute (souvent vide) : aplatie dans mart_cantines
        re -> 'etablissement' -> 'liste_enseignes'              as etablissement_liste_enseignes,
        re -> 'etablissement' -> 'liste_uai'                    as etablissement_liste_uai,
        re -> 'etablissement' -> 'liste_finess'                 as etablissement_liste_finess,
        case
            when re -> 'etablissement' ->> 'adresse' !~ '^\[.*\]$'
            then re -> 'etablissement' ->> 'adresse'
        end                                                     as etablissement_adresse,
        case
            when re -> 'etablissement' ->> 'latitude' ~ '^-?[0-9]+(\.[0-9]+)?$'
            then (re -> 'etablissement' ->> 'latitude')::double precision
        end                                                     as etablissement_latitude,
        case
            when re -> 'etablissement' ->> 'longitude' ~ '^-?[0-9]+(\.[0-9]+)?$'
            then (re -> 'etablissement' ->> 'longitude')::double precision
        end                                                     as etablissement_longitude,

        -- le siège de l'unité légale (pour les cantines avec SIRET comme avec SIREN) : ce n'est
        -- pas la cantine (sauf même SIRET), mais une localisation approximative de l'organisme.
        re -> 'siege' ->> 'siret'                               as siege_siret,
        re -> 'siege' ->> 'etat_administratif'                  as siege_etat_administratif,
        re -> 'siege' ->> 'activite_principale'                 as siege_activite_principale,
        re -> 'siege' ->> 'activite_principale_naf25'           as siege_activite_principale_naf25,
        case
            when re -> 'siege' ->> 'nom_commercial' !~ '^\[.*\]$'
            then re -> 'siege' ->> 'nom_commercial'
        end                                                     as siege_nom_commercial,
        re -> 'siege' -> 'liste_enseignes'                      as siege_liste_enseignes,
        re -> 'siege' -> 'liste_uai'                            as siege_liste_uai,
        re -> 'siege' -> 'liste_finess'                         as siege_liste_finess,
        case
            when re -> 'siege' ->> 'adresse' !~ '^\[.*\]$'
            then re -> 'siege' ->> 'adresse'
        end                                                     as siege_adresse,
        case
            when re -> 'siege' ->> 'latitude' ~ '^-?[0-9]+(\.[0-9]+)?$'
            then (re -> 'siege' ->> 'latitude')::double precision
        end                                                     as siege_latitude,
        case
            when re -> 'siege' ->> 'longitude' ~ '^-?[0-9]+(\.[0-9]+)?$'
            then (re -> 'siege' ->> 'longitude')::double precision
        end                                                     as siege_longitude,
        re -> 'siege' ->> 'commune'                             as siege_commune
        --creation_mtm_source,
        --creation_mtm_campaign,
        --creation_mtm_medium,
        --logo

    from source_avec_recherche_entreprises
)

select *
from renamed

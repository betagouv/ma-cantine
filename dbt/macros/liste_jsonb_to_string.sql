{#
    Liste JSON (ex : `["MAIRIE", "ECOLE"]`) → texte séparé par des virgules (`MAIRIE,ECOLE`),
    même convention que `pat_liste` dans `mart_cantines` (filtres « contient » dans Metabase).
    - null si la liste est vide, absente ou n'est pas une liste (ex : `null` JSON)
    - les valeurs masquées par l'INSEE (`[ND]`, `[NON-DIFFUSIBLE]`...) sont retirées
#}

{% macro liste_jsonb_to_string(col) %}
    nullif(
        array_to_string(
            array(
                select valeur
                from jsonb_array_elements_text(
                    case when jsonb_typeof(({{ col }})::jsonb) = 'array' then ({{ col }})::jsonb end
                ) as valeur
                where valeur !~ '^\[.*\]$'
            ),
            ','
        ),
        ''
    )
{% endmacro %}

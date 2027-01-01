{#
    Seuils EGalim applicables, selon l'année des données et le département.
    indicateur : 'bio' ou 'egalim' (part, entre 0 et 1), ou 'libelle' (texte affiché).
    Données 2025 et avant : règle d'origine, conservée telle quelle (chiffres déjà publiés).
    Données 2026 et après, outre-mer : décret n° 2021-1235 (R. 271-7-1, R. 273-9 et R. 274-25-1 du
    code rural et de la pêche maritime), seuils transmis par la DGAL le 15/12/2026.
    986, 987 et 988 ne sont pas dans le décret : seuils de métropole, comme dans l'application, en
    attendant la réponse de la DGAL.
#}
{% macro seuil_egalim(indicateur, annee, departement) %}
{%- set rang = {'bio': 1, 'egalim': 2, 'libelle': 3}[indicateur] -%}
{%- set avant = annee ~ ' <= 2025 and ' ~ departement -%}
{%- set depuis = annee ~ ' >= 2026 and ' ~ departement -%}
{%- set regles = [
    (avant ~ " = '976'", '0.02', '0.05', "'Mayotte : 5 % dont 2 % de bio'"),
    (annee ~ ' <= 2025 and length(' ~ departement ~ ') = 3', '0.05', '0.20', "'DROM : 20 % dont 5 % de bio'"),
    (depuis ~ " in ('971', '972', '973', '974', '978')", '0.10', '0.35',
        "'DROM et Saint-Martin : 35 % dont 10 % de bio'"),
    (depuis ~ " = '976'", '0.05', '0.15', "'Mayotte : 15 % dont 5 % de bio'"),
    (depuis ~ " = '975'", '0.10', '0.30', "'Saint-Pierre-et-Miquelon : 30 % dont 10 % de bio'"),
    (annee ~ ' >= 2026 and length(' ~ departement ~ ') = 3', '0.20', '0.50',
        "'Autre collectivité : 50 % dont 20 % de bio'"),
] -%}
{%- set defaut = (none, '0.20', '0.50', "'Métropole : 50 % dont 20 % de bio'") -%}
    (
        case
            {%- for regle in regles %}
            when {{ regle[0] }} then {{ regle[rang] }}
            {%- endfor %}
            else {{ defaut[rang] }}
        end
    )
{%- endmacro %}

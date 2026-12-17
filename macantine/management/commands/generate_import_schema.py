import difflib
import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import models

from common.api import validata
from data.models import Diagnostic
from data.models.diagnostic_teledeclaration_fields import (
    get_teledeclaration_import_fields,
    get_teledeclaration_import_fields_required,
    get_teledeclaration_verbose_name,
)
from data.validators.diagnostic import DIAGNOSTIC_NOMBRE_REPAS_AN_MIN

COMMON_FIELDS = {
    "cantine_id": {
        "constraints": {"required": True, "unique": True},
        "description": "",
        "example": "949",
        "format": "default",
        "name": "cantine_id",
        "title": "Numéro ID de l'établissement pour lequel créer ou modifier le bilan",
        "type": "number",
    },
    "siret": {
        "constraints": {"required": True, "unique": True},
        "description": "L'établissement avec ce SIRET doit être déjà enregistré sur notre plateforme",
        "example": "49463556926130",
        "format": "default",
        "name": "siret",
        "title": "SIRET de l'établissement",
        "type": "any",
    },
    "gestionnaires_additionnels": {
        "constraints": {"required": True},
        "description": "Ces gestionnaires auront la main sur la gestion de l'établissement.",
        "doc_enum_multiple": True,
        "doc_enum_multiple_seperator": ",",
        "example": "gestionnaire1@example.com, gestionnaire2@example.com",
        "format": "default",
        "name": "gestionnaires_additionnels",
        "title": "Adresses mél de gestionnaires additionnels qui seront ajoutés sans être notifiés par email",
        "type": "string",
    },
    "source_donnees": {
        "constraints": {"required": True},
        "description": "",
        "example": "resytal",
        "format": "default",
        "name": "source_donnees",
        "title": "Identifiant décrivant la source de données",
        "type": "string",
    },
    "année_bilan": {
        "constraints": {"required": True},
        "description": "Réfère à l'année des données et non l'année de déclaration",
        "example": "2021",
        "name": "année_bilan",
        "title": "Année du bilan",
        "type": "any",
    },
}

SCHEMA_SPECS = {
    "Canteen": {
        "gestionnaires": {
            "file_name": "cantines_gestionnaires.json",
            "fields_ordered": ["siret", "gestionnaires_additionnels", "source_donnees"],
            "fields_required": ["siret", "gestionnaires_additionnels", "source_donnees"],
            "schema_name": "import-cantines-gestionnaires",
            "schema_title": "Schema import des gestionnaires de cantines",
        }
    },
    "Diagnostic": {
        "simple_id": {
            "file_name": "bilans_simple_id.json",
            "year": 2025,
            "custom_verbose_name": True,
            "fields_ordered": ["cantine_id", "année_bilan"] + get_teledeclaration_import_fields(2025, "SIMPLE"),
            "fields_required": ["cantine_id", "année_bilan"]
            + get_teledeclaration_import_fields_required(2025, "SIMPLE"),
            "schema_name": "import-bilans-simple-id",
            "schema_title": "Schema import des bilans (simple) par ID",
        },
        "simple_siret": {
            "file_name": "bilans_simple_siret.json",
            "year": 2025,
            "custom_verbose_name": True,
            "fields_ordered": ["siret", "année_bilan"] + get_teledeclaration_import_fields(2025, "SIMPLE"),
            "fields_required": ["siret", "année_bilan"] + get_teledeclaration_import_fields_required(2025, "SIMPLE"),
            "schema_name": "import-bilans-simple-siret",
            "schema_title": "Schema import des bilans (simple) par SIRET",
        },
        "simple_id_2026": {
            "file_name": "bilans_simple_id_2026.json",
            "year": 2026,
            "custom_verbose_name": True,
            "fields_ordered": ["cantine_id"] + get_teledeclaration_import_fields(2026, "SIMPLE"),
            "fields_required": ["cantine_id"] + get_teledeclaration_import_fields_required(2026, "SIMPLE"),
            "schema_name": "import-bilans-simple-id-2026",
            "schema_title": "Schema import des bilans (simple) par ID (format 2026)",
        },
        "simple_siret_2026": {
            "file_name": "bilans_simple_siret_2026.json",
            "year": 2026,
            "custom_verbose_name": True,
            "fields_ordered": ["siret"] + get_teledeclaration_import_fields(2026, "SIMPLE"),
            "fields_required": ["siret"] + get_teledeclaration_import_fields_required(2026, "SIMPLE"),
            "schema_name": "import-bilans-simple-siret-2026",
            "schema_title": "Schema import des bilans (simple) par SIRET (format 2026)",
        },
        "detaille_siret": {
            "file_name": "bilans_detaille_siret.json",
            "year": 2025,
            "custom_verbose_name": True,
            "fields_ordered": ["siret", "année_bilan"] + get_teledeclaration_import_fields(2025, "COMPLETE"),
            "fields_required": ["siret", "année_bilan"] + get_teledeclaration_import_fields_required(2025, "COMPLETE"),
            "schema_name": "import-bilans-detaille-siret",
            "schema_title": "Schema import des bilans (detaille) par SIRET",
        },
        "detaille_id_2026": {
            "file_name": "bilans_detaille_id_2026.json",
            "year": 2026,
            "custom_verbose_name": True,
            "fields_ordered": ["cantine_id"] + get_teledeclaration_import_fields(2026, "COMPLETE"),
            "fields_required": ["cantine_id"] + get_teledeclaration_import_fields_required(2026, "COMPLETE"),
            "schema_name": "import-bilans-detaille-id-2026",
            "schema_title": "Schema import des bilans (detaille) par ID (format 2026)",
        },
        "detaille_siret_2026": {
            "file_name": "bilans_detaille_siret_2026.json",
            "year": 2026,
            "custom_verbose_name": True,
            "fields_ordered": ["siret"] + get_teledeclaration_import_fields(2026, "COMPLETE"),
            "fields_required": ["siret"] + get_teledeclaration_import_fields_required(2026, "COMPLETE"),
            "schema_name": "import-bilans-detaille-siret-2026",
            "schema_title": "Schema import des bilans (detaille) par SIRET (format 2026)",
        },
    },
}


class Command(BaseCommand):
    """
    Exemples:
    - python manage.py generate_import_schema --model Canteen --schema gestionnaires --dry-run
    - python manage.py generate_import_schema --model Diagnostic --schema detaille_siret --show-diff
    - python manage.py generate_import_schema --model Diagnostic --schema detaille_siret
    """

    help = "Regenerate import schema JSON files from model fields."

    def add_arguments(self, parser):
        parser.add_argument(
            "--model",
            choices=sorted(SCHEMA_SPECS.keys()),
            required=True,
            help="Select the model for which to regenerate import schemas.",
        )
        parser.add_argument(
            "--schema",
            choices=sorted(
                {schema_key for model_schemas in SCHEMA_SPECS.values() for schema_key in model_schemas.keys()}
            ),
            required=True,
            help="Regenerate only the selected schema.",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Show which files would change without writing them.",
        )
        parser.add_argument(
            "--show-diff",
            action="store_true",
            help="Print a unified diff without writing files.",
        )

    def handle(self, *args, **options):
        model = options.get("model")
        model_schema = options.get("schema")
        show_diff = options.get("show_diff")
        dry_run = options.get("dry_run") or show_diff

        schema_spec = SCHEMA_SPECS.get(model, {}).get(model_schema)
        if not schema_spec:
            self.stdout.write(
                self.style.ERROR(f"No schema specification found for model '{model}' and schema '{model_schema}'")
            )
            return

        schema_path = Path(settings.BASE_DIR) / "data" / "schemas" / "imports" / schema_spec["file_name"]
        old_schema = self._read_schema_text(schema_path)
        new_schema = self._build_schema(schema_spec)
        new_schema_json = json.dumps(new_schema, ensure_ascii=False, indent=2, sort_keys=True)

        schema_changed = old_schema != new_schema_json
        if schema_changed:
            if show_diff:
                self._print_schema_diff(schema_path, old_schema, new_schema_json)
            elif not dry_run:
                self._write_schema_text(schema_path, new_schema_json)
                self.stdout.write(self.style.SUCCESS(f"Updated schema file: {schema_path}"))
        else:
            self.stdout.write(f"No changes for schema file: {schema_path}")

    def _build_schema(self, schema_spec: dict) -> dict:
        schema = {
            "$schema": validata.FRICTIONLESS_SCHEMA_URL,
            "encoding": "utf-8",
            "fields": [],
            "homepage": settings.GITHUB_REPO_URL,
            "name": schema_spec["schema_name"],
            "path": f"{settings.GITHUB_RAW_BASE_URL}/data/schemas/imports/{schema_spec['file_name']}",
            "title": schema_spec["schema_title"],
        }

        for name in schema_spec["fields_ordered"]:
            field = self._build_field_definition(
                name,
                is_required=name in schema_spec["fields_required"],
                year=schema_spec.get("year"),
                custom_verbose_name=schema_spec.get("custom_verbose_name", False),
            )
            schema["fields"].append(field)

        return schema

    def _build_field_definition(self, name: str, is_required=False, year=None, custom_verbose_name=False) -> dict:
        if name in COMMON_FIELDS.keys():
            return COMMON_FIELDS[name]

        title = name
        model_field = None
        try:
            model_field = Diagnostic._meta.get_field(name)
            title = (
                get_teledeclaration_verbose_name(year, "APPROVISIONNEMENT", name)
                if custom_verbose_name
                else str(model_field.verbose_name)
            )
        except Exception:
            pass

        field_definition = {
            "description": "",
            "name": name,
            "title": title,
        }

        # e.g. definition_local
        if model_field and model_field.choices:
            values = [value for value, _ in model_field.choices]
            field_definition["type"] = "string"
            field_definition["example"] = values[0]
            field_definition["doc_enum"] = values
            field_definition["constraints"] = {"pattern": f"^({'|'.join(values)})$"}
        # e.g. nombre_repas_an, definition_local_km
        elif isinstance(model_field, models.IntegerField):
            field_definition["type"] = "integer"
            field_definition["example"] = "1234"
            if name == "nombre_repas_an":
                field_definition["description"] = (
                    f"Minimum {DIAGNOSTIC_NOMBRE_REPAS_AN_MIN} (0 possible pour une cantine rattachée à un groupe : couverts additionnels)."
                )
        # e.g. valeur_totale: type "any" to accept both decimal separators ("." & ",")
        # (a Table Schema number only accepts one decimalChar). The value is then checked by the model (DecimalField)
        else:
            field_definition["type"] = "any"
            field_definition["doc_type"] = "number"
            field_definition["example"] = "1234,99"
            field_definition["description"] = "Utiliser un point ou une virgule comme séparateur décimal"

        if is_required:
            field_definition.setdefault("constraints", {})["required"] = True

        return field_definition

    def _read_schema_text(self, schema_path: Path) -> str:
        if schema_path.exists():
            return schema_path.read_text(encoding="utf-8").strip()
        return ""

    def _write_schema_text(self, schema_path: Path, content: str) -> None:
        schema_path.write_text(f"{content}\n", encoding="utf-8")

    def _print_schema_diff(self, schema_path: Path, old_json: str, new_json: str) -> None:
        diff_lines = difflib.unified_diff(
            old_json.splitlines(),
            new_json.splitlines(),
            fromfile=str(schema_path),
            tofile=str(schema_path),
            lineterm="",
        )
        self.stdout.write("\n".join(diff_lines))

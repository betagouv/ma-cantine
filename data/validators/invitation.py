from common.utils import utils as utils_utils
from data.models.diagnostic_teledeclaration_dates import get_current_campaign_year, is_in_teledeclaration_or_correction


def validate_invitation_creation_canteen_field(instance):
    """
    - clean_fields() (called by full_clean()) already checks that the creation_canteen field is a valid Canteen
    - extra validation:
        - creation_canteen must be a groupe
        - if the invitation is pending (SENT), during the teledeclaration (or correction) campaign:
            - creation_canteen must not have a teledeclared diagnostic for the current campaign year
              (the teledeclaration freezes the groupe's canteens, see validate_canteen_groupe_change)
    """
    from data.models import Canteen, Invitation  # avoid circular import

    errors = {}
    field_name = "creation_canteen"
    try:
        value = getattr(instance, field_name)
        if not value.is_groupe:
            utils_utils.add_validation_error(errors, field_name, "Le champ doit être une cantine de type 'Groupe'.")
        elif instance.status == Invitation.Status.SENT and is_in_teledeclaration_or_correction():
            campaign_year = get_current_campaign_year()
            if value.has_diagnostic_teledeclared_for_year(campaign_year):
                utils_utils.add_validation_error(
                    errors,
                    field_name,
                    f"Le groupe « {value.name} » a déjà télédéclaré son bilan {campaign_year} : il ne peut pas ajouter de cantine pendant la campagne, sauf s'il annule (corrige) sa télédéclaration.",
                )
    except Canteen.DoesNotExist:
        # already handled by clean_fields()
        pass
    return errors


def validate_invitation_invited_canteen_field(instance):
    """
    - clean_fields() (called by full_clean()) already checks that the invited_canteen field is a valid Canteen or empty
    - extra validation (for ADD_SATELLITE invitations):
        - invited_canteen must be filled
        - invited_canteen must be a satellite or a site (cannot be a groupe or a central)
        - if the invitation is pending (SENT):
            - invited_canteen cannot be already linked to a groupe
            - on create, during the teledeclaration (or correction) campaign: invited_canteen must not have
              a teledeclared diagnostic for the current campaign year (on accept: see validate_invitation_accept)
            - invited_canteen cannot have another pending invitation (from this groupe or another one)
    """
    from data.models import Canteen, Invitation  # avoid circular import

    errors = {}
    field_name = "invited_canteen"
    if instance.category != Invitation.Category.ADD_SATELLITE:
        return errors
    try:
        value = getattr(instance, field_name)
        if not value:
            utils_utils.add_validation_error(errors, field_name, "Le champ ne peut pas être vide.")
        elif not value.can_be_in_groupe:
            utils_utils.add_validation_error(
                errors,
                field_name,
                "Le champ doit être un restaurant satellite ou un restaurant avec cuisine sur place.",
            )
        elif instance.status == Invitation.Status.SENT:
            if value.groupe_id:
                utils_utils.add_validation_error(errors, field_name, "Cette cantine est déjà rattachée à un groupe.")
            elif (
                instance._state.adding
                and is_in_teledeclaration_or_correction()
                and value.has_diagnostic_teledeclared_for_year(get_current_campaign_year())
            ):
                utils_utils.add_validation_error(
                    errors,
                    field_name,
                    f"La cantine « {value.name} » a déjà télédéclaré son bilan {get_current_campaign_year()} : elle ne peut pas rejoindre un groupe pendant la campagne, sauf si elle annule (corrige) sa télédéclaration.",
                )
            else:
                other_pending_invitations = Invitation.objects.filter(
                    category=Invitation.Category.ADD_SATELLITE,
                    status=Invitation.Status.SENT,
                    invited_canteen=value,
                )
                if instance.id:
                    other_pending_invitations = other_pending_invitations.exclude(id=instance.id)
                if other_pending_invitations.filter(creation_canteen_id=instance.creation_canteen_id).exists():
                    utils_utils.add_validation_error(
                        errors, field_name, "Cette cantine a déjà une invitation en attente de ce groupe."
                    )
                elif other_pending_invitations.exists():
                    utils_utils.add_validation_error(
                        errors, field_name, "Cette cantine a déjà une invitation en attente d'un autre groupe."
                    )
    except Canteen.DoesNotExist:
        # already handled by clean_fields()
        pass
    return errors


def validate_invitation_answer_fields(instance):
    """
    - extra validation:
        - if the invitation is pending (SENT): answer_user & answer_date must be empty
        - if the invitation is answered (ACCEPTED, DECLINED, CANCELLED): answer_date must be filled
          (answer_user can be empty: the user may have been deleted since)
    """
    from data.models import Invitation  # avoid circular import

    errors = {}
    if instance.status == Invitation.Status.SENT:
        if instance.answer_user_id:
            utils_utils.add_validation_error(
                errors, "answer_user", "Le champ doit être vide tant que l'invitation est en attente."
            )
        if instance.answer_date:
            utils_utils.add_validation_error(
                errors, "answer_date", "Le champ doit être vide tant que l'invitation est en attente."
            )
    elif not instance.answer_date:
        utils_utils.add_validation_error(
            errors, "answer_date", "Le champ doit être rempli une fois que l'invitation a reçu une réponse."
        )
    return errors


def validate_invitation_accept(instance):
    """
    - when accepting the invitation (the canteen may have teledeclared since the invitation was sent)
    - extra validation (for ADD_SATELLITE invitations), during the teledeclaration (or correction) campaign:
        - invited_canteen must not have a teledeclared diagnostic for the current campaign year
    - NOTE: the groupe (creation_canteen) teledeclaration is already checked by full_clean()
    (see validate_invitation_creation_canteen_field), and again by validate_canteen_groupe_change (see Canteen.save)
    """
    from data.models import Invitation  # avoid circular import

    errors = {}
    field_name = "invited_canteen"
    if instance.category != Invitation.Category.ADD_SATELLITE or not is_in_teledeclaration_or_correction():
        return errors
    campaign_year = get_current_campaign_year()
    value = getattr(instance, field_name)
    if value.has_diagnostic_teledeclared_for_year(campaign_year):
        utils_utils.add_validation_error(
            errors,
            field_name,
            f"La cantine « {value.name} » a déjà télédéclaré son bilan {campaign_year} : elle ne peut pas rejoindre un groupe pendant la campagne, sauf si elle annule (corrige) sa télédéclaration.",
        )
    return errors

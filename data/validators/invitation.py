from common.utils import utils as utils_utils
from data.models.diagnostic_teledeclaration_dates import get_current_campaign_year, is_in_teledeclaration_or_correction


def validate_invitation_creation_canteen_field(instance):
    """
    - clean_fields() (called by full_clean()) already checks that the creation_canteen field is a valid Canteen
    - extra validation:
        - creation_canteen must be a groupe
        - on creation, during the teledeclaration (or correction) campaign:
            - creation_canteen must not have a teledeclared diagnostic for the current campaign year
              (the teledeclaration freezes the groupe's canteens, see validate_canteen_groupe_change)
              (also checked on accept, with a message for the invited canteen: see validate_invitation_accept)
    """
    from data.models import Canteen  # avoid circular import

    errors = {}
    field_name = "creation_canteen"
    try:
        value = getattr(instance, field_name)
        if not value.is_groupe:
            utils_utils.add_validation_error(errors, field_name, "Le champ doit être une cantine de type 'Groupe'.")
        elif instance._state.adding and is_in_teledeclaration_or_correction():
            campaign_year = get_current_campaign_year()
            if value.has_diagnostic_teledeclared_for_year(campaign_year):
                utils_utils.add_validation_error(
                    errors,
                    field_name,
                    f"Le groupe « {value.name} » a déjà télédéclaré {campaign_year} il n'est pas possible d'inviter une cantine tant que la campagne de télédéclaration est en cours, ou il faut annuler la télédéclaration.",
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
            - invited_canteen cannot have another pending invitation from this groupe
              (pending invitations from other groupes are allowed: they are declined when one is accepted)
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
            else:
                other_pending_invitations = Invitation.objects.filter(
                    category=Invitation.Category.ADD_SATELLITE,
                    status=Invitation.Status.SENT,
                    invited_canteen=value,
                    creation_canteen_id=instance.creation_canteen_id,
                )
                if instance.id:
                    other_pending_invitations = other_pending_invitations.exclude(id=instance.id)
                if other_pending_invitations.exists():
                    utils_utils.add_validation_error(
                        errors,
                        field_name,
                        "Cette cantine a déjà une invitation en attente pour rejoindre le groupe.",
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
    - only when accepting the invitation (not on create: the teledeclaration may be cancelled in the meantime)
    - extra validation (for ADD_SATELLITE invitations), during the teledeclaration (or correction) campaign:
        - creation_canteen must not have a teledeclared diagnostic for the current campaign year
          (same rule as on creation, see validate_invitation_creation_canteen_field, with a message for the invited
          canteen. Also checked again by validate_canteen_groupe_change, see Canteen.save)
        - invited_canteen must not have a teledeclared diagnostic for the current campaign year
    """
    from data.models import Invitation  # avoid circular import

    errors = {}
    if instance.category != Invitation.Category.ADD_SATELLITE or not is_in_teledeclaration_or_correction():
        return errors
    campaign_year = get_current_campaign_year()
    groupe = instance.creation_canteen
    if groupe.has_diagnostic_teledeclared_for_year(campaign_year):
        utils_utils.add_validation_error(
            errors,
            "creation_canteen",
            f"Le groupe « {groupe.name} » a déjà télédéclaré {campaign_year} il n'est pas possible de le rejoindre tant que la campagne de télédéclaration est en cours, ou il faut contacter le gestionnaire du groupe pour lui demander d'annuler la télédéclaration.",
        )
    invited_canteen = instance.invited_canteen
    if invited_canteen.has_diagnostic_teledeclared_for_year(campaign_year):
        utils_utils.add_validation_error(
            errors,
            "invited_canteen",
            f"La cantine « {invited_canteen.name} » a déjà télédéclaré {campaign_year} il n'est pas possible de rejoindre un groupe tant que la campagne de télédéclaration est en cours, ou il faut annuler la télédéclaration.",
        )
    return errors

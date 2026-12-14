def ignore_unknown_email(email=None):
    """
    MAGICAUTH_EMAIL_UNKNOWN_CALLBACK: do nothing when the email is not in the database
    (instead of magicauth's default form error), so that the login page doesn't reveal
    which emails have an account. See MagicauthLoginNoOracleView.
    """
    pass

def validate_login(email, password):
    return bool(email and password)


def is_valid_email(email):
    return "@" in email

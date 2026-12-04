def display_name(user):
    """The name shown on the patient card: the nickname if one was given, else the full name."""
    nickname = user.get("nickname")
    return (str(nickname) if nickname is not None else "").strip() or user["name"]

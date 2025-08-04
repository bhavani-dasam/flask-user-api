def validate_user_data(data):
    if not all(key in data for key in ("name", "email", "password")):
        return False, "Missing fields"
    if len(data["password"]) < 6:
        return False, "Password too short"
    return True, ""

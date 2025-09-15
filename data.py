from generators import *


class Data:
    @staticmethod
    def generate_user_data(email=True, password=True, name=True):
        data = {}
        if email:
            data["email"] = generate_user_email()
        if password:
            data["password"] = generate_user_password()
        if name:
            data["name"] = generate_user_username()
        return data

    INGREDIENTS = ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f"]
    INVALID_INGREDIENTS = ["invalid_hash_123"]
    REQUIRED_FIELDS = ["success", "accessToken", "refreshToken", "user"]
    REQUIRED_FIELDS_USER = ["email", "name"]

    ERROR_USER_ALREADY_EXISTS = "User already exists"
    ERROR_EMAIL_PASSWORD_AND_NAME_ARE_REQUIRED_FIELDS = "Email, password and name are required fields"
    ERROR_EMAIL_OR_PASSWORD_ARE_INCORRECT = "email or password are incorrect"
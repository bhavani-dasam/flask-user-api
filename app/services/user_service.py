from models.user_model import (
    get_all, get_by_id, insert_user, update_user_data,
    delete_by_id, search_by_name, find_by_email
)
from werkzeug.security import generate_password_hash, check_password_hash

def get_all_users():
    return get_all()

def get_user_by_id(user_id):
    return get_by_id(user_id)

def create_user(data):
    hashed = generate_password_hash(data['password'])
    return insert_user(data['name'], data['email'], hashed)

def update_user(user_id, data):
    return update_user_data(user_id, data)

def delete_user(user_id):
    return delete_by_id(user_id)

def search_users_by_name(name):
    return search_by_name(name)

def login_user(data):
    user = find_by_email(data["email"])
    if user and check_password_hash(user["password"], data["password"]):
        return {"message": "Login successful"}
    return {"error": "Invalid credentials"}, 401

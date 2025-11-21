from flask import Blueprint, request, jsonify
from app.my_project.auth.service.users_service import UsersService

users_bp = Blueprint("users", __name__)
service = UsersService()

@users_bp.get("/")
def get_all_users():
    return jsonify(service.get_all())

@users_bp.get("/<int:user_id>")
def get_user_by_id(user_id):
    return jsonify(service.get_by_id(user_id))

@users_bp.post("/")
def create_user():
    data = request.json
    return jsonify(service.create(data))

@users_bp.put("/<int:user_id>")
def update_user(user_id):
    data = request.json
    return jsonify(service.update(user_id, data))

@users_bp.delete("/<int:user_id>")
def delete_user(user_id):
    return jsonify(service.delete(user_id))

@users_bp.get("/<int:user_id>/rooms")
def get_rooms_for_user(user_id):
    return jsonify(service.get_rooms_for_user(user_id))


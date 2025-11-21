from flask import Blueprint, request, jsonify
from app.my_project.auth.service.game_rooms_service import GameRoomsService

rooms_bp = Blueprint("rooms", __name__, url_prefix="/rooms")
service = GameRoomsService()

@rooms_bp.get("/")
def get_all_rooms():
    return jsonify(service.get_all())

@rooms_bp.get("/<int:room_id>")
def get_room_by_id(room_id):
    return jsonify(service.get_by_id(room_id))

@rooms_bp.post("/")
def create_room():
    data = request.json
    return jsonify(service.create(data)), 201

@rooms_bp.put("/<int:room_id>")
def update_room(room_id):
    data = request.json
    return jsonify(service.update(room_id, data))

@rooms_bp.delete("/<int:room_id>")
def delete_room(room_id):
    return jsonify(service.delete(room_id))

@rooms_bp.get("/<int:room_id>/users")
def get_users_for_room(room_id):
    return jsonify(service.get_users_for_room(room_id))

@rooms_bp.get("/with-users")
def get_all_rooms_with_users():
    return jsonify(service.get_all_with_users())

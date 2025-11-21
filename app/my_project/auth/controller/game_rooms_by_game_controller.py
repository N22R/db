from flask import Blueprint, jsonify
from app.my_project.auth.service.room_service import RoomService

game_rooms_bp = Blueprint("game_rooms_bp", __name__, url_prefix="/games")
service = RoomService()

@game_rooms_bp.get("/<int:game_id>/rooms")
def rooms_with_users(game_id):
    return jsonify(service.get_rooms_with_users(game_id))


from flask import Blueprint, request, jsonify
from app.my_project.auth.service.games_service import GamesService

games_bp = Blueprint("games", __name__, url_prefix="/games")
service = GamesService()

@games_bp.get("/")
def get_all_games():
    return jsonify(service.get_all())

@games_bp.get("/<int:game_id>")
def get_game_by_id(game_id):
    return jsonify(service.get_by_id(game_id))

@games_bp.post("/")
def create_game():
    try:
        data = request.get_json(force=True)  
        if not data or not data.get("name"):
            return jsonify({"error": "name is required"}), 400

        result = service.create(data)
        return jsonify(result), 201
    except Exception as e:
        print("Error in POST /games/:", e)
        return jsonify({"error": str(e)}), 500

@games_bp.put("/<int:game_id>")
def update_game(game_id):
    try:
        data = request.get_json(force=True)
        if not data or not data.get("name"):
            return jsonify({"error": "name is required"}), 400
        return jsonify(service.update(game_id, data))
    except Exception as e:
        print("Error in PUT /games/:", e)
        return jsonify({"error": str(e)}), 500

@games_bp.delete("/<int:game_id>")
def delete_game(game_id):
    try:
        return jsonify(service.delete(game_id))
    except Exception as e:
        print("Error in DELETE /games/:", e)
        return jsonify({"error": str(e)}), 500

@games_bp.get("/<int:game_id>/rooms")
def get_rooms_for_game(game_id):
    try:
        return jsonify(service.get_rooms_for_game(game_id))
    except Exception as e:
        print("Error in GET /games/<id>/rooms:", e)
        return jsonify({"error": str(e)}), 500

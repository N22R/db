from flask import Blueprint, jsonify
import mysql.connector

many2many_bp = Blueprint("many2many", __name__, url_prefix="/rooms")

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="nazar_melnyk",
        database="discord"
    )

@many2many_bp.get("/with-users")
def get_all_rooms_with_users():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT gr.id AS room_id, gr.room_name, gr.game_id,
               u.id AS user_id, u.username, u.email
        FROM GameRooms gr
        LEFT JOIN UserGameRooms ugr ON gr.id = ugr.gameRoom_id
        LEFT JOIN Users u ON ugr.user_id = u.id
        ORDER BY gr.id
    """)
    rows = cursor.fetchall()
    conn.close()

    rooms = {}
    for row in rows:
        rid = row["room_id"]
        if rid not in rooms:
            rooms[rid] = {
                "id": rid,
                "room_name": row["room_name"],
                "game_id": row["game_id"],
                "users": []
            }
        if row["user_id"]:
            rooms[rid]["users"].append({
                "id": row["user_id"],
                "username": row["username"],
                "email": row["email"]
            })

    return jsonify(list(rooms.values()))
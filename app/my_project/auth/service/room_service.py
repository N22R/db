from app.utils.db import get_connection

class RoomService:
    @staticmethod
    def get_rooms_with_users(game_id: int):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT gr.id AS room_id, gr.room_name, u.id AS user_id, u.username
            FROM GameRooms gr
            LEFT JOIN UserGameRooms ugr ON gr.id = ugr.gameRoom_id
            LEFT JOIN Users u ON ugr.user_id = u.id
            WHERE gr.game_id = %s
        """, (game_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()

        rooms = {}
        for row in result:
            rid = row["room_id"]
            if rid not in rooms:
                rooms[rid] = {"id": rid, "room_name": row["room_name"], "users": []}
            if row["user_id"]:
                rooms[rid]["users"].append({"id": row["user_id"], "username": row["username"]})
        return list(rooms.values())

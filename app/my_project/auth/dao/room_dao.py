from app.utils.db import get_connection

class RoomDAO:

    @staticmethod
    def get_rooms_with_users(game_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = """
        SELECT g.id AS game_id, gr.id AS room_id, gr.room_name, u.id AS user_id, u.username, u.email
        FROM GameRooms gr
        LEFT JOIN UserGameRooms ugr ON gr.id = ugr.gameRoom_id
        LEFT JOIN Users u ON ugr.user_id = u.id
        WHERE gr.game_id = %s
        """
        
        cursor.execute(query, (game_id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()

        rooms = {}
        for row in result:
            rid = row["room_id"]
            if rid not in rooms:
                rooms[rid] = {
                    "game_id": row["game_id"],
                    "room_id": rid,
                    "room_name": row["room_name"],
                    "users": []
                }
            if row["user_id"]:
                rooms[rid]["users"].append({
                    "id": row["user_id"],
                    "username": row["username"],
                    "email": row["email"]
                })
        return list(rooms.values())

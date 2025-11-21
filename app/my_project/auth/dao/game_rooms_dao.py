from app.utils.db import get_connection
from app.my_project.auth.domain.game_room import GameRoom

class GameRoomsDAO:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM GameRooms")
        rows = cursor.fetchall()
        conn.close()

        return [GameRoom(*row).to_dict() for row in rows]

    def get_by_id(self, room_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM GameRooms WHERE id=%s", (room_id,))
        row = cursor.fetchone()
        conn.close()

        return GameRoom(*row).to_dict() if row else None

    def create(self, game_id, room_name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO GameRooms (game_id, room_name) VALUES (%s, %s)",
            (game_id, room_name)
        )
        conn.commit()
        conn.close()

    def update(self, room_id, game_id, room_name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE GameRooms SET game_id=%s, room_name=%s WHERE id=%s",
            (game_id, room_name, room_id)
        )
        conn.commit()
        conn.close()

    def delete(self, room_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM GameRooms WHERE id=%s", (room_id,))
        conn.commit()
        conn.close()

    def get_users_for_room(self, room_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT Users.id, Users.username, Users.email
            FROM UserGameRooms
            JOIN Users ON Users.id = UserGameRooms.user_id
            WHERE UserGameRooms.gameRoom_id = %s
        """, (room_id,))
        rows = cursor.fetchall()
        conn.close()

        return [{"id": r[0], "username": r[1], "email": r[2]} for r in rows]

    def get_all_with_users(self):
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

        return list(rooms.values())
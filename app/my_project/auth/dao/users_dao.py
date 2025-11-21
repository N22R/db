from app.utils.db import get_connection
from app.my_project.auth.domain.user import User

class UsersDAO:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, password FROM Users")
        rows = cursor.fetchall()
        conn.close()

        return [User(*row).to_dict() for row in rows]

    def get_by_id(self, user_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, password FROM Users WHERE id=%s", (user_id,))
        row = cursor.fetchone()
        conn.close()

        return User(*row).to_dict() if row else None

    def create(self, username, email, password):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Users (username, email, password) VALUES (%s, %s, %s)",
            (username, email, password)
        )
        conn.commit()
        conn.close()

    def update(self, user_id, username, email):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE Users SET username=%s, email=%s WHERE id=%s",
            (username, email, user_id)
        )
        conn.commit()
        conn.close()

    def delete(self, user_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Users WHERE id=%s", (user_id,))
        conn.commit()
        conn.close()

    def get_rooms_for_user(self, user_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT GameRooms.id, GameRooms.room_name, GameRooms.game_id
            FROM UserGameRooms
            JOIN GameRooms ON GameRooms.id = UserGameRooms.gameRoom_id
            WHERE UserGameRooms.user_id = %s
        """, (user_id,))
        rows = cursor.fetchall()
        conn.close()

        return [{
            "id": r[0],
            "room_name": r[1],
            "game_id": r[2]
        } for r in rows]
    
    def get_all_with_rooms(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT u.id AS user_id, u.username, u.email,
                   gr.id AS room_id, gr.room_name, gr.game_id
            FROM Users u
            LEFT JOIN UserGameRooms ugr ON u.id = ugr.user_id
            LEFT JOIN GameRooms gr ON ugr.gameRoom_id = gr.id
            ORDER BY u.id
        """)
        rows = cursor.fetchall()
        conn.close()

        users = {}
        for row in rows:
            uid = row["user_id"]
            if uid not in users:
                users[uid] = {
                    "id": uid,
                    "username": row["username"],
                    "email": row["email"],
                    "rooms": []
                }
            if row["room_id"]:
                users[uid]["rooms"].append({
                    "id": row["room_id"],
                    "room_name": row["room_name"],
                    "game_id": row["game_id"]
                })

        return list(users.values())

    

    

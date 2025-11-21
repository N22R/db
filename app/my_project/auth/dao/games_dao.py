from app.utils.db import get_connection
from app.my_project.auth.domain.game import Game

class GamesDAO:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Games")
        rows = cursor.fetchall()
        conn.close()

        return [Game(*row).to_dict() for row in rows]

    def get_by_id(self, game_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Games WHERE id = %s", (game_id,))
        row = cursor.fetchone()
        conn.close()

        return Game(*row).to_dict() if row else None

    def create(self, name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Games (name) VALUES (%s)", (name,))
        conn.commit()
        conn.close()

    def update(self, game_id, name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Games SET name=%s WHERE id=%s", (name, game_id))
        conn.commit()
        conn.close()

    def delete(self, game_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Games WHERE id=%s", (game_id,))
        conn.commit()
        conn.close()

    def get_rooms_for_game(self, game_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, game_id, room_name
            FROM GameRooms
            WHERE game_id = %s
        """, (game_id,))
        rows = cursor.fetchall()
        conn.close()

        return [{"id": r[0], "game_id": r[1], "room_name": r[2]} for r in rows]

from app.my_project.auth.dao.game_rooms_dao import GameRoomsDAO


class GameRoomsService:
    def __init__(self):
        self.dao = GameRoomsDAO()

    def get_all(self):
        return self.dao.get_all()

    def get_by_id(self, room_id):
        return self.dao.get_by_id(room_id)

    def create(self, data):
        game_id = data.get("game_id")
        room_name = data.get("room_name")
        self.dao.create(game_id, room_name)
        return {"status": "created"}

    def update(self, room_id, data):
        game_id = data.get("game_id")
        room_name = data.get("room_name")
        self.dao.update(room_id, game_id, room_name)
        return {"status": "updated"}

    def delete(self, room_id):
        self.dao.delete(room_id)
        return {"status": "deleted"}

    def get_users_for_room(self, room_id):
        return self.dao.get_users_for_room(room_id)

    def get_all_with_users(self):
        return self.dao.get_all_with_users()
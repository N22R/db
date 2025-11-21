from app.my_project.auth.dao.games_dao import GamesDAO

class GamesService:
    def __init__(self):
        self.dao = GamesDAO()

    def get_all(self):
        return self.dao.get_all()

    def get_by_id(self, game_id):
        return self.dao.get_by_id(game_id)

    def create(self, data):
        name = data.get("name")
        self.dao.create(name)
        return {"status": "created"}

    def update(self, game_id, data):
        name = data.get("name")
        self.dao.update(game_id, name)
        return {"status": "updated"}

    def delete(self, game_id):
        self.dao.delete(game_id)
        return {"status": "deleted"}

    def get_rooms_for_game(self, game_id):
        return self.dao.get_rooms_for_game(game_id)

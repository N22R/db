class GameRoom:
    def __init__(self, id, game_id, room_name):
        self.id = id
        self.game_id = game_id
        self.room_name = room_name

    def to_dict(self):
        return {
            "id": self.id,
            "game_id": self.game_id,
            "room_name": self.room_name
        }

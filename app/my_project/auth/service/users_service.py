from app.my_project.auth.dao.users_dao import UsersDAO

class UsersService:
    def __init__(self):
        self.dao = UsersDAO()

    def get_all(self):
        return self.dao.get_all()

    def get_by_id(self, user_id):
        return self.dao.get_by_id(user_id)

    def create(self, data):
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        self.dao.create(username, email, password)
        return {"status": "created"}

    def update(self, user_id, data):
        username = data.get("username")
        email = data.get("email")
        self.dao.update(user_id, username, email)
        return {"status": "updated"}

    def delete(self, user_id):
        self.dao.delete(user_id)
        return {"status": "deleted"}

    def get_rooms_for_user(self, user_id):
        return self.dao.get_rooms_for_user(user_id)
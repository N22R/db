from flask import Blueprint
from app.my_project.auth.controller.users_controller import users_bp
from app.my_project.auth.controller.games_controller import games_bp
from app.my_project.auth.controller.game_rooms_by_game_controller import game_rooms_bp
from app.my_project.auth.controller.many2many import many2many_bp
from app.my_project.auth.controller.procedures_controller import discord_bp  

api = Blueprint("api", __name__)

# Реєструємо всі блуепринти без додаткових префіксів
api.register_blueprint(users_bp)        
api.register_blueprint(games_bp)        
api.register_blueprint(game_rooms_bp)  
api.register_blueprint(many2many_bp)  
api.register_blueprint(discord_bp)

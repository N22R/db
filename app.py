from flask import Flask
from app.my_project.auth.route.routes import api

def create_app():
    app = Flask(__name__)
    # Всі маршрути під /api
    app.register_blueprint(api, url_prefix="/api")
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

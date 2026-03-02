from flask import Flask

from app.models.database import init_db


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "replace-with-secure-key"
    app.config["DATABASE"] = "career_intelligence.db"

    init_db(app)

    from app.controllers.main_controller import main_bp

    app.register_blueprint(main_bp)
    return app

import os
from pathlib import Path

from flask import Flask
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from flask_sqlalchemy import SQLAlchemy

from config import Config


db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    if os.environ.get("VERCEL") != "1":
        Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    login_manager.login_view = "auth.login"

    from app.routes.auth import auth
    from app.routes.main import main

    app.register_blueprint(main)
    app.register_blueprint(auth)

    from app import models

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(models.User, int(user_id))

    with app.app_context():
        db.create_all()

    register_seed_command(app)
    return app


def register_seed_command(app):
    @app.cli.command("seed-demo")
    def seed_demo():
        """Create sample Karnataka events and festival information."""
        from app.services.seed import seed_demo_data

        seed_demo_data()
        print("Demo events and festival information are ready.")

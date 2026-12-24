import os
from dotenv import load_dotenv
from flask import Flask
from .config import DevelopmentConfig, TestingConfig, ProductionConfig
from .extensions import db, migrate

CONFIG_MAP = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name=None):
    load_dotenv()

    env_name = config_name or os.environ.get("APP_ENV", "development")
    config_class = CONFIG_MAP.get(env_name.lower(), DevelopmentConfig)

    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config["APP_NAME"] = os.environ.get("APP_NAME", app.config["APP_NAME"])
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        os.environ.get("DATABASE_URL") or "sqlite:///dev.db"
    )
    app.config["JWT_SECRET"] = os.environ["JWT_SECRET"]

    print("APP_NAME:", app.config["APP_NAME"])
    print("DB URL:", app.config["SQLALCHEMY_DATABASE_URI"])

    db.init_app(app)
    migrate.init_app(app, db)

    from .main import main_bp
    app.register_blueprint(main_bp)

    return app

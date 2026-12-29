import os
from flask import Flask
from dotenv import load_dotenv
from extensions import db
from .main import main_bp
from .config import DevelopmentConfig, TestingConfig, ProductionConfig

load_dotenv()

# Map simple names to config classes
config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name="development"):
    app = Flask(__name__)
    config_class = config_map[config_name]
    app.config.from_object(config_class)
    db.init_app(app)
    app.register_blueprint(main_bp)
    return app
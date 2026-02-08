from flask import Flask
from app.api.endpoints import api_bp
from app.routes import register_routes
import logging
import os

def create_app():
    app = Flask(__name__)

    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    app.register_blueprint(api_bp, url_prefix="/api")
    register_routes(app)

    return app

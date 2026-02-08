import socket
import os
import logging
from flask import jsonify

def register_routes(app):

    @app.route("/")
    def index():
        logging.info("GET /")
        return "<h1>Flask P12 funcionando</h1>"

    @app.route("/info")
    def info():
        logging.info("GET /info")
        return jsonify({
            "hostname": socket.gethostname(),
            "port": os.environ.get("PORT", "8000")
        })

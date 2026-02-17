from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import logging

db = SQLAlchemy()
def create_app():
    app = Flask(__name__)
    CORS(app)
    app.config.from_object("app.config.Config")

    db.init_app(app)

    logging.basicConfig(level=logging.INFO)

    from .routes.task_routes import task_bp
    app.register_blueprint(task_bp, url_prefix="/tasks")

    @app.route("/")
    def home():
        return {
            "message": "TaskFlow API is running",
            "available_endpoints": [
                "GET /tasks/",
                "POST /tasks/",
                "PATCH /tasks/<id>/status"
            ]
        }

    @app.errorhandler(Exception)
    def handle_error(e):
        from werkzeug.exceptions import HTTPException

        if isinstance(e, HTTPException):
            return {"error": e.description}, e.code

        logging.exception("Unhandled Exception")
        return {"error": "Internal Server Error"}, 500

    with app.app_context():
        db.create_all()

    return app

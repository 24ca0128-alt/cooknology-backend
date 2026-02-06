from flask import Flask, jsonify
from .config import Config
from .extensions import db, migrate, jwt
from flask_cors import CORS
from werkzeug.exceptions import HTTPException
import os


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Open CORS to connect with frontend(React)
    CORS(app, supports_credentials=True, 
         resources={r"/*": {"origins": "*"}},
         allow_headers=["Content-Type", "Authorization"],
        )

    # start Database and other Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Create upload folder if it doesn't exist
    upload_dir = app.config.get("UPLOAD_FOLDER", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    app.config["UPLOAD_FOLDER"] = upload_dir

    # call all of the blueprints
    from .api.auth.routes import auth_bp
    from .api.recipes.routes import recipes_bp
    from .api.favourites.routes import favourites_bp
    from .api.history.routes import history_bp
    from .api.chat.routes import chat_bp
    from .api.vision.routes import vision_bp

    
    # register blueprints so the imports are used and routes are available
    app.register_blueprint(auth_bp, url_prefix = "/auth")
    app.register_blueprint(recipes_bp, url_prefix = "/recipes")
    app.register_blueprint(favourites_bp, url_prefix = "/favourites")
    app.register_blueprint(history_bp, url_prefix = "/history")
    app.register_blueprint(chat_bp, url_prefix = "/chat")
    app.register_blueprint(vision_bp, url_prefix = "/vision")

    # error handler
    @app.errorhandler(Exception)
    def handle_exception(e):
        # if we might have HTTPException (404, 400) will use
        if isinstance(e, HTTPException):
            return jsonify({"error" : e.description}), e.code
        app.logger.exception(e)
        return jsonify({"error" : "Internal server error"}), 500

    return app 

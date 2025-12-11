from flask import Flask
from flask_cors import CORS
from datetime import timedelta
import os

def create_app():
    app = Flask(__name__)

    # Secret key
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "supersecretkey")

    # Session / cookie config
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    # If using HTTPS in production:
    # app.config['SESSION_COOKIE_SECURE'] = True

    # ----------------------------------------------------
    # ✅ Allow ALL origins *while* supporting cookies
    # ----------------------------------------------------
    CORS(
        app,
        resources={r"/*": {"origins": "*"}},
        supports_credentials=True,
        allow_headers="*"
    )

    # Register routes
    from app.routes import bp
    app.register_blueprint(bp, url_prefix='/api')

    print("Registered routes:")
    for rule in app.url_map.iter_rules():
        print(rule)

    return app

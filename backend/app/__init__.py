from flask import Flask
from flask_cors import CORS
from datetime import timedelta
import os

def create_app():
    app = Flask(__name__)

    # Secret key
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "supersecretkey")

    # --------------------------------------------------------
    # SESSION / COOKIE SETTINGS — THE IMPORTANT FIXES
    # --------------------------------------------------------

    # How long a login lasts
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

    # Prevent JavaScript from reading the cookie (good)
    app.config['SESSION_COOKIE_HTTPONLY'] = True

    # *** FIX 1: Allow cookies to be sent cross-site (Vercel => Render) ***
    app.config['SESSION_COOKIE_SAMESITE'] = 'None'

    # *** FIX 2: Required for SameSite=None to work in all browsers ***
    app.config['SESSION_COOKIE_SECURE'] = True

    # --------------------------------------------------------
    # CORS SETTINGS — ALLOW ALL ORIGINS + CREDENTIALS
    # --------------------------------------------------------
    CORS(
        app,
        resources={r"/*": {"origins": "*"}},
        supports_credentials=True,
        allow_headers="*"
    )

    # --------------------------------------------------------
    # REGISTER ROUTES
    # --------------------------------------------------------
    from app.routes import bp
    app.register_blueprint(bp, url_prefix='/api')

    print("Registered routes:")
    for rule in app.url_map.iter_rules():
        print(rule)

    return app

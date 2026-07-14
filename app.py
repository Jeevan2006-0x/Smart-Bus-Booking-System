"""
=========================================================
Smart Bus Booking System
Main Flask Application
=========================================================
"""

from flask import Flask, redirect, url_for, session

# Configuration
from config import Config

# MongoDB
from database.mongodb import init_db

# Blueprints
from routes.auth import auth_bp
from routes.bus import bus_bp
from routes.booking import booking_bp


def create_app():
    """
    Create and configure the Flask application.
    """

    app = Flask(__name__)

    # Load configuration
    app.config["SECRET_KEY"] = Config.SECRET_KEY
    app.config["MONGO_URI"] = Config.MONGO_URI

    # Initialize MongoDB
    init_db(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(bus_bp)
    app.register_blueprint(booking_bp)

    # -----------------------------
    # Home Route
    # -----------------------------
    @app.route("/")
    def home():
        """
        Redirect users based on login status.
        """
        if session.get("user"):
            return redirect(url_for("auth.dashboard"))

        return redirect(url_for("auth.login"))

    # -----------------------------
    # Error Pages
    # -----------------------------
    @app.errorhandler(404)
    def page_not_found(error):
        return (
            "<h2>404 - Page Not Found</h2>"
            "<p>The page you requested does not exist.</p>",
            404,
        )

    @app.errorhandler(500)
    def internal_server_error(error):
        return (
            "<h2>500 - Internal Server Error</h2>"
            "<p>Something went wrong.</p>",
            500,
        )

    return app


# ------------------------------------
# Run Application
# ------------------------------------
app = create_app()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
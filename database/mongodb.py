"""
MongoDB Configuration File
--------------------------
This file initializes the MongoDB connection using Flask-PyMongo.
The 'mongo' object can be imported anywhere in the project.
"""

from flask_pymongo import PyMongo

# Create a PyMongo object
mongo = PyMongo()


def init_db(app):
    """
    Initialize MongoDB with the Flask application.

    Parameters:
        app (Flask): Flask application instance
    """
    mongo.init_app(app)

    # Test MongoDB connection
    try:
        mongo.cx.admin.command("ping")
        print("=" * 50)
        print("✅ Connected to MongoDB Atlas Successfully!")
        print("=" * 50)
    except Exception as e:
        print("=" * 50)
        print("❌ MongoDB Connection Failed")
        print(f"Error: {e}")
        print("=" * 50)
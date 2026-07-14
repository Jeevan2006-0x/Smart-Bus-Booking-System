from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database.mongodb import mongo

auth_bp = Blueprint("auth", __name__)


def create_admin():
    admin = mongo.db.users.find_one({"username": "admin"})

    if not admin:
        mongo.db.users.insert_one({
            "username": "admin",
            "password": generate_password_hash("admin123"),
            "role": "admin"
        })


@auth_bp.before_app_request
def initialize():
    try:
        create_admin()
    except Exception:
        pass


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user"):
        return redirect(url_for("auth.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            flash("Please enter username and password.", "error")
            return render_template("login.html")

        user = mongo.db.users.find_one({"username": username})

        if user and check_password_hash(user["password"], password):
            session["user"] = username
            session["role"] = user["role"]
            return redirect(url_for("auth.dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("login.html")


@auth_bp.route("/dashboard")
def dashboard():
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    total_buses = mongo.db.buses.count_documents({})
    total_bookings = mongo.db.bookings.count_documents({})

    revenue = 0
    available_seats = 0

    for booking in mongo.db.bookings.find():
        revenue += booking.get("total_fare", 0)

    for bus in mongo.db.buses.find():
        available_seats += bus.get("available_seats", 0)

    recent_bookings = list(
        mongo.db.bookings.find().sort("_id", -1).limit(5)
    )

    return render_template(
        "dashboard.html",
        total_buses=total_buses,
        total_bookings=total_bookings,
        available_seats=available_seats,
        revenue=revenue,
        recent_bookings=recent_bookings
    )


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
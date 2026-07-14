from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from bson.objectid import ObjectId
from database.mongodb import mongo

bus_bp = Blueprint("bus", __name__)


@bus_bp.route("/buses")
def buses():
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    search = request.args.get("search", "").strip()

    if search:
        bus_list = list(
            mongo.db.buses.find({
                "$or": [
                    {"bus_number": {"$regex": search, "$options": "i"}},
                    {"bus_name": {"$regex": search, "$options": "i"}},
                    {"source": {"$regex": search, "$options": "i"}},
                    {"destination": {"$regex": search, "$options": "i"}}
                ]
            })
        )
    else:
        bus_list = list(mongo.db.buses.find())

    return render_template(
        "buses.html",
        buses=bus_list,
        search=search
    )


@bus_bp.route("/bus/add", methods=["POST"])
def add_bus():
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    bus_number = request.form.get("bus_number", "").strip()
    bus_name = request.form.get("bus_name", "").strip()
    source = request.form.get("source", "").strip()
    destination = request.form.get("destination", "").strip()
    fare = request.form.get("fare", "").strip()
    available_seats = request.form.get("available_seats", "").strip()

    if not all([
        bus_number,
        bus_name,
        source,
        destination,
        fare,
        available_seats
    ]):
        flash("All fields are required.", "error")
        return redirect(url_for("bus.buses"))

    existing = mongo.db.buses.find_one({"bus_number": bus_number})

    if existing:
        flash("Bus Number already exists.", "error")
        return redirect(url_for("bus.buses"))

    mongo.db.buses.insert_one({
        "bus_number": bus_number,
        "bus_name": bus_name,
        "source": source,
        "destination": destination,
        "fare": float(fare),
        "available_seats": int(available_seats)
    })

    flash("Bus added successfully.", "success")
    return redirect(url_for("bus.buses"))


@bus_bp.route("/bus/edit/<id>", methods=["POST"])
def edit_bus(id):
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    bus_number = request.form.get("bus_number", "").strip()
    bus_name = request.form.get("bus_name", "").strip()
    source = request.form.get("source", "").strip()
    destination = request.form.get("destination", "").strip()
    fare = request.form.get("fare", "").strip()
    available_seats = request.form.get("available_seats", "").strip()

    duplicate = mongo.db.buses.find_one({
        "bus_number": bus_number,
        "_id": {"$ne": ObjectId(id)}
    })

    if duplicate:
        flash("Bus Number already exists.", "error")
        return redirect(url_for("bus.buses"))

    mongo.db.buses.update_one(
        {"_id": ObjectId(id)},
        {
            "$set": {
                "bus_number": bus_number,
                "bus_name": bus_name,
                "source": source,
                "destination": destination,
                "fare": float(fare),
                "available_seats": int(available_seats)
            }
        }
    )

    flash("Bus updated successfully.", "success")
    return redirect(url_for("bus.buses"))


@bus_bp.route("/bus/delete/<id>")
def delete_bus(id):
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    mongo.db.buses.delete_one({"_id": ObjectId(id)})

    flash("Bus deleted successfully.", "success")
    return redirect(url_for("bus.buses"))


@bus_bp.route("/bus/<id>")
def view_bus(id):
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    bus = mongo.db.buses.find_one({"_id": ObjectId(id)})

    if not bus:
        flash("Bus not found.", "error")
        return redirect(url_for("bus.buses"))

    return render_template(
        "booking.html",
        bus=bus
    )
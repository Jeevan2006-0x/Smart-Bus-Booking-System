from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from bson.objectid import ObjectId
from datetime import datetime
from database.mongodb import mongo

booking_bp = Blueprint("booking", __name__)


@booking_bp.route("/booking")
def booking():
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    buses = list(
        mongo.db.buses.find({
            "available_seats": {
                "$gt": 0
            }
        })
    )

    return render_template(
        "booking.html",
        buses=buses
    )


@booking_bp.route("/booking/search")
def search_bus():
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    source = request.args.get("source", "").strip()
    destination = request.args.get("destination", "").strip()

    buses = list(
        mongo.db.buses.find({
            "source": {
                "$regex": source,
                "$options": "i"
            },
            "destination": {
                "$regex": destination,
                "$options": "i"
            },
            "available_seats": {
                "$gt": 0
            }
        })
    )

    return render_template(
        "booking.html",
        buses=buses,
        source=source,
        destination=destination
    )


@booking_bp.route("/booking/<bus_id>")
def book_bus(bus_id):
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    bus = mongo.db.buses.find_one({
        "_id": ObjectId(bus_id)
    })

    if not bus:
        flash("Bus not found.", "error")
        return redirect(url_for("booking.booking"))

    return render_template(
        "booking.html",
        bus=bus
    )


@booking_bp.route("/booking/confirm/<bus_id>", methods=["POST"])
def confirm_booking(bus_id):
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    passenger_name = request.form.get("passenger_name", "").strip()
    age = request.form.get("age", "").strip()
    gender = request.form.get("gender", "").strip()
    phone = request.form.get("phone", "").strip()
    seats_required = request.form.get("seats_required", "").strip()

    if not all([
        passenger_name,
        age,
        gender,
        phone,
        seats_required
    ]):
        flash("All fields are required.", "error")
        return redirect(url_for("booking.book_bus", bus_id=bus_id))

    bus = mongo.db.buses.find_one({
        "_id": ObjectId(bus_id)
    })

    if not bus:
        flash("Bus not found.", "error")
        return redirect(url_for("booking.booking"))

    seats_required = int(seats_required)

    if seats_required <= 0:
        flash("Invalid seat count.", "error")
        return redirect(url_for("booking.book_bus", bus_id=bus_id))

    if seats_required > bus["available_seats"]:
        flash("Not enough seats available.", "error")
        return redirect(url_for("booking.book_bus", bus_id=bus_id))

    total_fare = seats_required * bus["fare"]

    mongo.db.bookings.insert_one({
        "bus_id": bus["_id"],
        "bus_number": bus["bus_number"],
        "bus_name": bus["bus_name"],
        "source": bus["source"],
        "destination": bus["destination"],
        "passenger_name": passenger_name,
        "age": int(age),
        "gender": gender,
        "phone": phone,
        "seats_required": seats_required,
        "fare_per_seat": bus["fare"],
        "total_fare": total_fare,
        "booking_date": datetime.now()
    })

    mongo.db.buses.update_one(
        {
            "_id": ObjectId(bus_id)
        },
        {
            "$inc": {
                "available_seats": -seats_required
            }
        }
    )

    flash("Booking completed successfully.", "success")

    return redirect(url_for("auth.dashboard"))


@booking_bp.route("/bookings")
def booking_history():
    if not session.get("user"):
        return redirect(url_for("auth.login"))

    bookings = list(
        mongo.db.bookings.find().sort(
            "booking_date",
            -1
        )
    )

    return render_template(
        "admin.html",
        bookings=bookings
    )
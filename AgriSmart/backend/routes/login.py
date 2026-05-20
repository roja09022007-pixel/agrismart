from flask import Blueprint, request, jsonify
from config.db import conn, cursor

login_bp = Blueprint("login", __name__)

@login_bp.route("/register", methods=["POST"])
def register_farmer():

    data = request.json

    cursor.execute("""
        INSERT INTO market_farmers (
            farmer_name, crop_name, crop_quantity,
            crop_price, farmer_phone, farmer_location,
            farmer_email, farmer_password
        )
        VALUES (?,?,?,?,?,?,?,?)
    """, (
        data["name"],
        data["crop"],
        data["quantity"],
        data["price"],
        data["phone"],
        data["location"],
        data["email"],
        data["password"]
    ))

    conn.commit()

    return jsonify({"message": "Farmer Registered Successfully"})
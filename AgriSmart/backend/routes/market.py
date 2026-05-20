from flask import Blueprint, jsonify
from config.db import cursor

market_bp = Blueprint("market", __name__)

@market_bp.route("/farmers", methods=["GET"])
def get_farmers():

    cursor.execute("SELECT * FROM market_farmers")
    rows = cursor.fetchall()

    farmers = []

    for r in rows:
        farmers.append({
            "id": r[0],
            "name": r[1],
            "crop": r[2],
            "quantity": r[3],
            "price": r[4],
            "phone": r[5],
            "location": r[6]
        })

    return jsonify(farmers)
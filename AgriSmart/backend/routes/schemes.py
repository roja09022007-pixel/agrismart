from flask import Blueprint
from flask import jsonify

# ================= BLUEPRINT =================

schemes_bp = Blueprint("schemes", __name__)

# ================= SCHEMES ROUTE =================

@schemes_bp.route("/schemes", methods=["GET"])
def get_schemes():

    schemes = [

        {
            "name": "PM-KISAN",

            "description":
            "Provides yearly financial support for farmers.",

            "website":
            "https://pmkisan.gov.in"
        },

        {
            "name": "YSR Rythu Bharosa",

            "description":
            "Financial support scheme for Andhra Pradesh farmers.",

            "website":
            "https://ysrrythubharosa.ap.gov.in"
        },

        {
            "name": "PM Fasal Bima Yojana",

            "description":
            "Crop insurance protection for farmers.",

            "website":
            "https://pmfby.gov.in"
        },

        {
            "name": "Soil Health Card Scheme",

            "description":
            "Provides soil testing and fertilizer guidance.",

            "website":
            "https://soilhealth.dac.gov.in"
        },

        {
            "name": "Kisan Credit Card",

            "description":
            "Provides low-interest agricultural loans.",

            "website":
            "https://www.myscheme.gov.in/schemes/kcc"
        },

        {
            "name": "eNAM",

            "description":
            "Online marketplace platform for farmers.",

            "website":
            "https://www.enam.gov.in"
        },

        {
            "name": "PM Kusum Scheme",

            "description":
            "Supports solar irrigation systems for farmers.",

            "website":
            "https://pmkusum.mnre.gov.in"
        },

        {
            "name": "PKVY",

            "description":
            "Promotes organic farming methods.",

            "website":
            "https://pgsindia-ncof.gov.in/pkvy/index.aspx"
        },

        {
            "name": "PM Krishi Sinchai Yojana",

            "description":
            "Improves irrigation and water management.",

            "website":
            "https://pmksy.gov.in"
        },

        {
            "name": "AP Crop Insurance Scheme",

            "description":
            "Insurance support for Andhra Pradesh farmers.",

            "website":
            "https://apagrisnet.gov.in"
        }

    ]

    return jsonify(schemes)
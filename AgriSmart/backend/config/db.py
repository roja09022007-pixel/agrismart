import sqlite3

# ================= SQLITE CONNECTION =================

conn = sqlite3.connect("agrismart_v2.db", check_same_thread=False)

cursor = conn.cursor()

# ================= CREATE TABLE =================

cursor.execute("""
CREATE TABLE IF NOT EXISTS market_farmers (
    farmer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    farmer_name TEXT,
    crop_name TEXT,
    crop_quantity TEXT,
    crop_price TEXT,
    farmer_phone TEXT,
    farmer_location TEXT,
    farmer_email TEXT,
    farmer_password TEXT
)
""")

conn.commit()
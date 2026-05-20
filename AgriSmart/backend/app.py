from flask import Flask
from flask_cors import CORS

# ================= IMPORT ROUTES =================

from routes.login import login_bp
from routes.market import market_bp
from routes.schemes import schemes_bp

# ================= APP =================

app = Flask(__name__)

CORS(app)

# ================= REGISTER ROUTES =================

app.register_blueprint(login_bp)

app.register_blueprint(market_bp)

app.register_blueprint(schemes_bp)

# ================= HOME ROUTE =================

@app.route("/")
def home():

    return "AgriSmart Backend Running Successfully"

# ================= RUN APP =================

if __name__ == "__main__":

    app.run(debug=True)
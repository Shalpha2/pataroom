from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import os

from models import db

from routes.auth import auth_bp
from routes.bookings import bookings_bp
from routes.listings import listings_bp
from routes.dashboard import dashboard_bp
from routes.payments import payments_bp


app = Flask(__name__)


# =========================================
# CONFIG
# =========================================
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pataroom.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.config['JWT_SECRET_KEY'] = os.getenv(
    'JWT_SECRET_KEY',
    'dev-secret-key'
)

# JWT Cookies
app.config["JWT_TOKEN_LOCATION"] = ["cookies"]

app.config["JWT_ACCESS_COOKIE_PATH"] = "/"

# ⚠️ False for local development
app.config["JWT_COOKIE_SECURE"] = False

app.config["JWT_COOKIE_CSRF_PROTECT"] = False

app.config["JWT_COOKIE_SAMESITE"] = "Lax"

app.config["JWT_COOKIE_DOMAIN"] = None


# =========================================
# INITIALIZE EXTENSIONS
# =========================================
db.init_app(app)

migrate = Migrate(app, db)

jwt = JWTManager(app)

CORS(
    app,
    supports_credentials=True
)


# =========================================
# REGISTER BLUEPRINTS
# =========================================
app.register_blueprint(auth_bp)

app.register_blueprint(bookings_bp)

app.register_blueprint(listings_bp)

app.register_blueprint(dashboard_bp)

app.register_blueprint(payments_bp)


# =========================================
# ROOT ROUTE
# =========================================
@app.route('/')
def index():
    return "Welcome to PataRoom!"


# =========================================
# TEST ROUTE
# =========================================
@app.route('/test', methods=['GET', 'POST'])
def test():

    return jsonify({
        "message": "PataRoom API working",
        "method": request.method
    })


# =========================================
# RUN SERVER
# =========================================
if __name__ == '__main__':

    app.run(
        debug=True,
        host='0.0.0.0',
        port=5555
    )
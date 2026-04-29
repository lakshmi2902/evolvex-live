from flask import Blueprint

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/")
def home():
    return "EvolveX Live Project is running"

@auth_bp.route("/login")
def login():
    return "Login page coming soon"
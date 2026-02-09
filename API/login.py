from flask import Blueprint
from models.user import User

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/")
def home():
    return "Login blueprint working"

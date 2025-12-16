from flask import Blueprint

main_routes = Blueprint('main', __name__)

@main_routes.route("/")
def home():
    return "Hello Flask Backend!"

@main_routes.route("/login")
def login():
    return "Login Page"

@main_routes.route("/signup")
def signup():
    return "Signup Page"

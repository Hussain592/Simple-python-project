from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'thisisasecretkey'  # Security ke liye

    # Routes import karo
    from .routes import main_routes
    app.register_blueprint(main_routes)

    return app

import logging
from logging.handlers import RotatingFileHandler
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    """Factory function to create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    # Initialize extensions with the app
    db.init_app(app)
    login_manager.init_app(app)
    
    # Set up logging
    setup_logging()
    
    # Register blueprints, error handlers, etc.
    # from your_application import main as main_blueprint
    # app.register_blueprint(main_blueprint)
    
    return app


def setup_logging():
    """Sets up logging configuration for the application with rotating file handler."""
    handler = RotatingFileHandler('app.log', maxBytes=10000, backupCount=1)
    handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logging.getLogger().addHandler(handler)


def initialize_roles():
    """Function to initialize default roles in the database."""
    # Add logic to create default roles if they do not exist
    # Example:
    # role = Role(name='admin')
    # db.session.add(role)
    # db.session.commit()
    pass

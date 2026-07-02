from flask import Blueprint

# Define the authentication blueprint
auth_bp = Blueprint('auth', __name__)

# Import the routes to register them with the blueprint
import auth.register
import auth.login
import auth.logout

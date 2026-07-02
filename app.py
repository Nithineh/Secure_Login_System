from flask import Flask, render_template, redirect, url_for, session
from config import Config
from auth import auth_bp

# Initialize Flask application
app = Flask(__name__)

# Load configurations (SECRET_KEY, DATABASE_PATH, etc.)
app.config.from_object(Config)

# Register the authentication Blueprint
# We do not use url_prefix to make the paths /login, /register, and /logout direct and clean
app.register_blueprint(auth_bp)

@app.route('/')
def index():
    """Application home page. Redirects to dashboard if user is already logged in."""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """
    Secure user dashboard page.
    Redirects to login if user session is not active.
    """
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    return render_template(
        'dashboard.html', 
        username=session['username'], 
        user_id=session['user_id']
    )

if __name__ == '__main__':
    # Run the application locally
    app.run(debug=True, host='127.0.0.1', port=5000)

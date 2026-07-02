from flask import render_template, request, redirect, url_for, flash
from auth import auth_bp
from auth.validation import validate_registration
from utils.database import get_db_connection
from utils.password_utils import hash_password
import sqlite3

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Handles user registration."""
    if request.method == 'POST':
        # Retrieve form data
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validate input formatting
        is_valid, error_msg = validate_registration(username, email, password, confirm_password)
        if not is_valid:
            flash(error_msg, "danger")
            return render_template('register.html', username=username, email=email)
        
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            
            # Check if username or email already exists using a safe parameterized query
            cursor.execute(
                "SELECT id, username, email FROM users WHERE username = ? OR email = ?", 
                (username, email)
            )
            existing_user = cursor.fetchone()
            
            if existing_user:
                if existing_user['username'] == username:
                    flash("Username is already taken.", "danger")
                else:
                    flash("Email is already registered.", "danger")
                return render_template('register.html', username=username, email=email)
            
            # Hash password securely using bcrypt
            hashed_pw = hash_password(password)
            
            # Insert the user into the database securely using parameterized query
            cursor.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, hashed_pw)
            )
            conn.commit()
            
            flash("Registration successful! You can now log in.", "success")
            return redirect(url_for('auth.login'))
            
        except sqlite3.Error as e:
            # Handle database errors gracefully
            flash("A database error occurred. Please try again later.", "danger")
            print(f"Database error during registration: {e}")
            return render_template('register.html', username=username, email=email)
        finally:
            conn.close()
            
    return render_template('register.html')

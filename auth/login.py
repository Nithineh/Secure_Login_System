from flask import render_template, request, redirect, url_for, flash, session
from auth import auth_bp
from auth.validation import validate_login
from utils.database import get_db_connection
from utils.password_utils import verify_password
import pyotp
import sqlite3

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handles the initial step of user authentication."""
    # Redirect to dashboard if the user is already fully authenticated
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        # Validate inputs are present
        is_valid, error_msg = validate_login(username, password)
        if not is_valid:
            flash(error_msg, "danger")
            return render_template('login.html', username=username)
            
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            # Fetch user credentials using safe parameterized SQL
            cursor.execute("SELECT id, username, password FROM users WHERE username = ?", (username,))
            user = cursor.fetchone()
            
            # Verify user exists and the password matches
            if user and verify_password(password, user['password']):
                # Generate 2FA secret and current OTP code
                secret = pyotp.random_base32()
                totp = pyotp.TOTP(secret)
                otp = totp.now()
                
                # Output the OTP to the console for testing
                print("\n" + "=" * 50)
                print(f"  [2FA OTP DEMO] User: {username}")
                print(f"  Your Verification Code is: {otp}")
                print("=" * 50 + "\n")
                
                # Set temporary session data for validation stage
                session['temp_user_id'] = user['id']
                session['temp_username'] = user['username']
                session['temp_totp_secret'] = secret
                
                flash("Login credentials accepted. Please verify the OTP code printed to the server console.", "info")
                return redirect(url_for('auth.verify_2fa'))
            else:
                flash("Invalid username or password.", "danger")
                return render_template('login.html', username=username)
                
        except sqlite3.Error as e:
            flash("A database error occurred. Please try again later.", "danger")
            print(f"Database error during login: {e}")
            return render_template('login.html', username=username)
        finally:
            conn.close()
            
    return render_template('login.html')

@auth_bp.route('/verify-2fa', methods=['GET', 'POST'])
def verify_2fa():
    """Handles the verification of the 2-factor authentication OTP code."""
    # Ensure temporary authentication state is present
    if 'temp_user_id' not in session or 'temp_totp_secret' not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for('auth.login'))
        
    if request.method == 'POST':
        otp = request.form.get('otp', '').strip()
        
        if not otp:
            flash("Verification code cannot be empty.", "danger")
            return render_template('verify_2fa.html')
            
        secret = session.get('temp_totp_secret')
        totp = pyotp.TOTP(secret)
        
        # Verify entered code against PyOTP
        if totp.verify(otp):
            # Promote temporary credentials to authenticated state
            session['user_id'] = session['temp_user_id']
            session['username'] = session['temp_username']
            
            # Clean up temp state
            session.pop('temp_user_id', None)
            session.pop('temp_username', None)
            session.pop('temp_totp_secret', None)
            
            flash("Two-Factor Authentication passed successfully!", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid or expired verification code. Please check the console output.", "danger")
            return render_template('verify_2fa.html')
            
    return render_template('verify_2fa.html')

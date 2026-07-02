# Secure Login System (Python Flask)

This is a simple, secure, modular, and beginner-friendly **Secure Login System** built as a college mini-project using **Python, Flask, and SQLite**. 

It demonstrates fundamental web security principles including **password hashing (bcrypt)**, **SQL injection prevention (parameterized queries)**, **session management**, and **Two-Factor Authentication (2FA)** using **PyOTP**.

---

## Features

1. **User Registration**: Create a new account with fields for Username, Email, Password, and Password Confirmation.
2. **Input Validation**: Validates blank inputs, correct email formats, password minimum length of 8 characters, and password matches.
3. **Password Hashing**: Uses `bcrypt` to hash and verify passwords. Plaintext passwords are never stored in the database.
4. **SQL Injection Protection**: Ensures safety by executing all SQL queries using parameterized inputs instead of string formatting or concatenation.
5. **Session Management**: Restricts dashboard access. Protects the `/dashboard` route and logs out securely by clearing session memory.
6. **Two-Factor Authentication (2FA)**: Generates a 6-digit OTP code using `pyotp` upon successful password check, prints it directly to the server terminal, and verifies the user's input before giving access to the dashboard.

---

## Folder Structure

```text
secure_login_system/
│
├── app.py                  # Main Flask application & routes registration
├── config.py               # Session key and database path configuration
├── requirements.txt        # Library dependencies
├── README.md               # Documentation
│
├── database/
│   ├── database.db         # SQLite database file (automatically created)
│   └── init_db.py          # Database initializer and table builder
│
├── templates/
│   ├── index.html          # Homepage with Login/Register links
│   ├── register.html       # Registration form
│   ├── login.html          # Login form
│   ├── verify_2fa.html     # 2FA OTP verification screen
│   └── dashboard.html      # Secure user landing page
│
├── static/
│   └── style.css           # Premium glassmorphic stylesheet
│
├── auth/
│   ├── __init__.py         # Blueprint initialization
│   ├── register.py         # Registration route and data saving logic
│   ├── login.py            # Login credential checking and 2FA trigger
│   ├── logout.py           # Session termination
│   └── validation.py       # Helper functions to check user inputs
│
└── utils/
    ├── password_utils.py   # Hashing and checking passwords using bcrypt
    └── database.py         # Thread-safe database connection helper
```

---

## Installation & Setup

1. **Verify Python Installation**:
   Ensure you have Python 3.10+ installed on your computer.

2. **Install Dependencies**:
   Install the required packages using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the Database**:
   Run the database initialization script to create the tables:
   ```bash
   python database/init_db.py
   ```
   This will create a `database/` folder and generate the SQLite database file `database.db`.

---

## Running the Application

1. **Start the Flask Development Server**:
   ```bash
   python app.py
   ```
   By default, the server runs on `http://127.0.0.1:5000/`.

2. **Test the Application**:
   * Open `http://127.0.0.1:5000/` in a web browser.
   * Click **Register** to create a new user.
   * Go to **Log In** and enter your credentials.
   * After submitting the credentials, **look at the terminal console where Flask is running**. You will see the generated OTP printed.
   * Enter the OTP code in the web browser screen to complete login and enter the **Dashboard**.
   * Click **Log Out** to securely clear your session.

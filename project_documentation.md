# Secure Login System - Project Documentation & Client Report

This document provides a comprehensive, structured explanation of the **Secure Login System** web application. It is organized to explain technical concepts from simple definitions (for non-technical stakeholders) to advanced concepts (for development reviews).

---

## 1. What the Project is About

The **Secure Login System** is a modular web application built using **Python, Flask, and SQLite**. Its primary goal is to provide a highly secure yet lightweight user portal where individuals can register, verify their identities via two factors, and access a protected member-only dashboard. 

Instead of relying on heavy third-party authentication services, this application implements secure custom code to showcase web security best practices, including:
* **Identity Verification**: Making sure the person logging in is who they claim to be.
* **Data Defense**: Preventing malicious inputs from reading or destroying database records.
* **Cryptography**: Ensuring user passwords are completely unreadable even if the database is stolen.
* **Two-Factor Authentication (2FA)**: Adding an extra layer of defense beyond a standard password.

---

## 2. Project Directory Structure

The application is structured modularly. Keeping code modular makes it clean, easy to audit for security gaps, and easy to maintain:

```text
secure_login_system/
│
├── app.py                  # Entry Point: Runs the server, links blueprints, and defines main page routes.
├── config.py               # Settings: Stores security keys and database file paths.
├── requirements.txt        # Dependencies: Lists libraries required to run the project.
├── README.md               # Quickstart Guide: Simple instructions on installation and setup.
│
├── database/
│   ├── database.db         # Storage: The actual SQLite database file (where data is written).
│   └── init_db.py          # Setup Script: Installs the database structure and sets up the tables.
│
├── templates/              # User Interfaces: HTML layouts (the visual structures of the website).
│   ├── index.html          # - Landing Page
│   ├── register.html       # - Registration Form
│   ├── login.html          # - Log In Form
│   ├── verify_2fa.html     # - 2FA Verification Form
│   └── dashboard.html      # - Protected Dashboard Portal
│
├── static/
│   └── style.css           # Styling: Custom CSS containing theme colors, cards, and transitions.
│
├── auth/                   # Authentication Module: Handles user credential flows.
│   ├── __init__.py         # - Module Linker: Groups routes together as a Flask Blueprint.
│   ├── register.py         # - Registration Handler: Receives user sign-ups and saves them.
│   ├── login.py            # - Login/2FA Validator: Authenticates users and triggers OTP tokens.
│   ├── logout.py           # - Session Cleanser: Logs out users and clears cookies.
│   └── validation.py       # - Input Sanitization: Ensures form inputs meet safety rules.
│
└── utils/                  # Utility Libraries: Reusable tools used across different files.
    ├── password_utils.py   # - Cryptography: Functions to hash and verify passwords using bcrypt.
    └── database.py         # - Database Connection: Handles opening and closing DB connections.
```

---

## 3. What Has Been Done (Key Implementation Pointers)

* **Established Secure Session Keys**: Configured cryptographically signed session tokens in `config.py` to prevent session tampering.
* **Created Database Schemas Safely**: Set up an automated SQLite database configuration using `database/init_db.py` to create the users table with unique constraints on username and email fields.
* **Implemented Parameterized Queries**: Built database access helpers using placeholder arguments (`?`) rather than string concatenation to prevent SQL injection.
* **Integrated Bcrypt Password Protection**: Used blowfish-based password hashing with random salt generation to secure user passwords in `utils/password_utils.py`.
* **Developed Input Sanitizers**: Created registration filters checking for empty fields, proper email strings (using regular expressions), and minimum password lengths.
* **Built Blueprint-Based Routing**: Structured routes cleanly under a unified Flask Blueprint (`auth_bp`) in the `auth/` directory to separate credentials logic from the main application shell.
* **Implemented Console-Based Two-Factor Authentication**: Configured `pyotp` to generate Time-based One-Time Passwords (TOTP) that print to the server console and verify when entered by the user.
* **Designed a Premium Glassmorphic User Interface**: Styled all templates using pure CSS in `static/style.css` featuring dark mode colors, glass backdrop filters, and hover micro-animations.

---

## 4. Technical Explanation (Basic to Advanced)

Here is a breakdown of how the systems function under the hood, explained from three levels of technical detail:

### Level 1: Basic (For Clients / Non-Technical Users)
> *Imagine a building with a VIP vault inside. Here is how our app acts as that building's security staff:*

* **Registering (Creating a card key)**: When a new user signs up, we don't write down their password in a book. Instead, we put it through a "shredder" (hash function) to turn it into a scrambled string of gibberish. We store only the gibberish. Even if someone steals our book, they cannot unscramble it to find the real password.
* **Logging In (The Front Gate)**: The user shows their username and password. We run their password through the same shredder. If the gibberish matches what's in our books, we unlock the first lock.
* **Two-Factor Authentication (The Security Guard)**: To make sure someone didn't just guess the password, we print a secret, single-use 6-digit number on a ticket machine (the server console). The user must look at the ticket, type it into the screen, and submit it before we let them pass.
* **The Dashboard (The VIP Lounge)**: Once they pass, we give them an ID badge (a session cookie). As long as they keep the badge, they can walk around the lounge. If they walk out the door (click Logout), we shred the badge immediately.

---

### Level 2: Intermediate (For Technical Managers / IT Administrators)
> *How the codebase structures standard web protocols to operate safely:*

* **Input Filtering**: In `auth/validation.py`, registration forms are checked before database entry. We use a regular expression (`^[\w\.-]+@[\w\.-]+\.\w+$`) to check email syntax. If checks fail, we pass error alerts back using Flask's `flash()` mechanism.
* **Session Controls**: Web requests are stateless, meaning the server forgets who you are after every click. To stay logged in, Flask sessions are signed with a server-side `SECRET_KEY` and stored as a browser cookie. The `/dashboard` route checks for the presence of `user_id` inside this session. If not found, it rejects the request and performs an HTTP 302 redirect to `/login`.
* **Database Management**: Connections to SQLite are fetched dynamically per request inside a `try/finally` block. This ensures that the database connection is closed properly even if code crashes midway, preventing database lock-ups.

---

### Level 3: Advanced (For Developers / Security Engineers)
> *Detailed cryptographical and structural mechanics:*

#### SQL Injection Mitigation (parameterized queries)
Instead of executing raw SQL constructed with python's format strings:
```python
# VULNERABLE: DO NOT DO THIS
cursor.execute(f"SELECT * FROM users WHERE username='{username}'")
```
Which allows a user to input `' OR '1'='1` to bypass security, we use parameterized statements:
```python
# SECURE: IMPLEMENTED IN THIS APP
cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
```
This forces the database engine to treat the user's input strictly as a literal value (parameter) rather than executable SQL instructions.

#### Password Hashing (bcrypt)
`bcrypt` is used rather than simple hashes like MD5 or SHA256 because MD5/SHA256 are too fast, making them vulnerable to brute-force attacks. `bcrypt` uses:
1. **Adaptive Salting**: Generates a random string (salt) for each password, ensuring that two users with the same password have completely different hashes. This renders Rainbow Table attacks useless.
2. **Key Stretching**: Internally runs a cost factor (work factor) to slow down calculations. This computational delay is unnoticeable to a logging-in user but makes parallel hardware-based brute-force cracking prohibitively expensive.

#### Session-Based Two-Factor Authentication (2FA) Flow
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Browser
    participant Flask Server
    participant DB as SQLite Database

    User->>Browser: Enters Username + Password
    Browser->>Flask Server: HTTP POST /login
    Flask Server->>DB: Query hash for Username
    DB-->>Flask Server: Return hashed password
    Flask Server->>Flask Server: Check password via bcrypt.checkpw()
    
    alt Password is Correct
        Flask Server->>Flask Server: Generate temporary 2FA secret (PyOTP)
        Flask Server->>Flask Server: Print 6-digit OTP token to terminal console
        Flask Server->>Browser: Store temp user info in Session & redirect to /verify-2fa
        User->>Browser: Enters 6-digit OTP code
        Browser->>Flask Server: HTTP POST /verify-2fa (with OTP code)
        Flask Server->>Flask Server: Verify OTP using pyotp.TOTP()
        alt OTP is Valid
            Flask Server->>Browser: Promote temp info to active session & redirect to /dashboard
            Browser-->>User: Display Dashboard Page
        else OTP is Invalid
            Flask Server-->>Browser: Render error alert and remain on /verify-2fa
        end
    else Credentials Invalid
        Flask Server-->>Browser: Render error alert and remain on /login
    end
```
By storing the authentication context in temporary session variables (`temp_user_id`, `temp_totp_secret`) before the 2FA is verified, we prevent unauthenticated users from accessing the `/dashboard` route. The user is only promoted to the authenticated session state (`session['user_id'] = session['temp_user_id']`) once the time-based OTP matches the server-generated key.

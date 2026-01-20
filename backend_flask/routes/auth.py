from flask import Blueprint, request, jsonify, session
from extensions import db
from models import User

auth_bp = Blueprint('auth', __name__)

# Note: For production, use secure session management (e.g. Flask-Login or JWT).
# Here we use simple session or just ID passing for simplicity as per "Class 8 project".
# Actually, for a React frontend, simple session cookies work if SameSite is configured, 
# but JWT is often easier to debug. 
# I will use a simple JSON response simulating login successful for now 
# and verify if session cookie works with Flask-CORS or just return user info.

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    is_admin = data.get('is_admin', False)

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"error": "User already exists"}), 400

    # In a real app, hash the password!
    new_user = User(username=username, password=password, is_admin=is_admin)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()

    if user and user.password == password: # Plaintext comparison for Class 8 level simplicity
        return jsonify({
            "message": "Login successful",
            "user": user.to_dict()
        }), 200
    
    return jsonify({"error": "Invalid credentials"}), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    # Frontend handles clearing client-side state
    return jsonify({"message": "Logged out"}), 200

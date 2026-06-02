from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
    set_access_cookies,
    unset_jwt_cookies
)

from models import db, User

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


# =========================================
# REGISTER
# =========================================
@auth_bp.route('/register', methods=['POST'])
def register_user():

    data = request.get_json()

    if not data:
        return jsonify(message="Missing JSON body"), 400

    required_fields = ['name', 'email', 'password']

    for field in required_fields:
        if not data.get(field):
            return jsonify(message=f"{field} is required"), 400

    if len(data['password']) < 6:
        return jsonify(message="Password too weak"), 400

    if User.query.filter_by(email=data['email']).first():
        return jsonify(message="Email already exists"), 400

    if data.get('phone_number') and User.query.filter_by(phone_number=data['phone_number']).first():
        return jsonify(message="Phone number already exists"), 400
    
    role = data.get('role', 'tenant')

    if role not in ['tenant', 'landlord']:
        return jsonify(message="Invalid role"), 400

    user = User(
        name=data['name'],
        email=data['email'],
        password_hash=generate_password_hash(data['password']),
        phone_number=data.get('phone_number'),
        role=role
    )

    db.session.add(user)
    db.session.commit()

    return jsonify(message="User created successfully"), 201


# =========================================
# LOGIN
# =========================================
@auth_bp.route('/login', methods=['POST'])
def login_user():

    data = request.get_json()

    if not data:
        return jsonify(message="Missing JSON body"), 400

    user = User.query.filter_by(email=data.get('email')).first()

    if not user or not check_password_hash(user.password_hash, data.get('password', '')):
        return jsonify(message="Invalid email or password"), 401

    access_token = create_access_token(identity=str(user.id))

    response = jsonify({
        'access_token': access_token,
        'user': {
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'role': user.role
        }
    })

    set_access_cookies(response, access_token)

    return response, 200


# =========================================
# LOGOUT
# =========================================
@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout_user():

    response = jsonify(message="Logged out successfully")
    unset_jwt_cookies(response)

    return response, 200


# =========================================
# PROFILE
# =========================================
@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():

    user_id = get_jwt_identity()
    user = db.session.get(User, user_id)

    if not user:
        return jsonify(message="User not found"), 404

    return jsonify({
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'phone_number': user.phone_number,
        'role': user.role,
        'plan_type': user.plan_type
    }), 200


# =========================================
# UPDATE PROFILE
# =========================================
@auth_bp.route('/profile', methods=['PATCH'])
@jwt_required()
def update_profile():

    user_id = get_jwt_identity()
    user = db.session.get(User, user_id)

    if not user:
        return jsonify(message="User not found"), 404

    data = request.get_json()

    if data.get('name'):
        user.name = data['name']

    if data.get('phone_number'):
        user.phone_number = data['phone_number']

    db.session.commit()

    return jsonify(message="Profile updated successfully"), 200
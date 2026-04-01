
from flask import Blueprint, request, jsonify
from models import db, User
from utils import role_required

user_bp = Blueprint('users', __name__)

@user_bp.route('/users', methods=['POST'])
@role_required(['admin'])
def create_user():
    data = request.json
    if not data or 'name' not in data or 'email' not in data or 'role' not in data:
        return jsonify({"error": "Missing required fields"}), 400
    
    # Check if user already exists
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"error": "User with this email already exists"}), 400

    user = User(
        name=data['name'],
        email=data['email'],
        role=data.get('role', 'viewer'),
        is_active=data.get('is_active', True)
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User created", "id": user.id}), 201

@user_bp.route('/users', methods=['GET'])
@role_required(['admin'])
def get_users():
    users = User.query.all()
    return jsonify([{
        "id": u.id,
        "name": u.name,
        "email": u.email,
        "role": u.role,
        "is_active": u.is_active
    } for u in users])

@user_bp.route('/users/<int:user_id>', methods=['GET'])
@role_required(['admin'])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "is_active": user.is_active
    })

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
@role_required(['admin'])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.json
    
    if 'name' in data: user.name = data['name']
    if 'email' in data: user.email = data['email']
    if 'role' in data: user.role = data['role']
    if 'is_active' in data: user.is_active = data['is_active']
    
    db.session.commit()
    return jsonify({"message": "User updated"})

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@role_required(['admin'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted"})

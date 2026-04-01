
from functools import wraps
from flask import request, jsonify
from models import User

def role_required(roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            role = request.headers.get("role")
            email = request.headers.get("email") # Mock auth using email
            
            if not role:
                return jsonify({"error": "Role header is missing"}), 401
            
            if role not in roles:
                return jsonify({"error": f"Unauthorized. Role '{role}' not allowed for this action"}), 403
            
            # If email is provided, check if user is active
            if email:
                user = User.query.filter_by(email=email).first()
                if user and not user.is_active:
                    return jsonify({"error": "User account is inactive"}), 403
            
            return f(*args, **kwargs)
        return wrapper
    return decorator

import jwt
from datetime import datetime, timedelta, timezone
from flask import Blueprint, request, jsonify, make_response
from models import db, User
from functools import wraps
import os
from dotenv import load_dotenv

load_dotenv()

auth_bp = Blueprint('auth', __name__)
SECRET_KEY = os.getenv('SECRET_KEY')

def create_token(user_id: int):
    return jwt.encode(
        {'user_id': user_id, 'exp': datetime.now(timezone.utc) + timedelta(hours=24)},
        SECRET_KEY,
        algorithm='HS256'
    )

def token_required(f):
    @wraps(f)
    def decorator(*args, **kwargs):
        token = request.cookies.get('access_token')
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        try:
            data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            current_user = User.query.get(data['user_id'])
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Invalid token'}), 401
        return f(current_user, *args, **kwargs)
    return decorator

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if User.query.filter_by(email=email).first():
        return jsonify({'message': 'User already exists'}), 400

    user = User(email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    return jsonify({'message': 'User created'}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data.get('email')).first()

    if user and user.check_password(data.get('password')):
        token = create_token(user.id)
        resp = make_response(jsonify({'message': 'Logged in'}))
        resp.set_cookie(
            'access_token',
            token,
            httponly=True,
            secure=True,        # Set False in dev if not using HTTPS
            samesite='Lax',
            max_age=24*60*60
        )
        return resp

    return jsonify({'message': 'Invalid credentials'}), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    resp = make_response(jsonify({'message': 'Logged out'}))
    resp.set_cookie(
        'access_token',
        '',
        expires=0,
        httponly=True,
        secure=False,  # Set True in production with HTTPS
        samesite='Lax',
        path='/'
    )
    return resp

@auth_bp.route('/me')
@token_required
def me(current_user):
    return jsonify({'id': current_user.id, 'email': current_user.email})
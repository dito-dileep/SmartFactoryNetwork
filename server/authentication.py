from functools import wraps
from flask import jsonify, request, session

from server.database import get_user_by_username, log_event


def verify_password(input_password, password_hash):
    from werkzeug.security import check_password_hash
    return check_password_hash(password_hash, input_password)


def require_roles(*allowed_roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if 'username' not in session:
                return jsonify({'error': 'Authentication required'}), 401
            if session.get('role') not in allowed_roles:
                username = session.get('username', 'unknown')
                log_event(username, 'unauthorized_access', f'{username} attempted access to {request.path}', 'warning')
                return jsonify({'error': 'Forbidden: insufficient permissions'}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def login_user(username, password):
    user = get_user_by_username(username)
    if not user:
        return None
    if verify_password(password, user['password_hash']):
        session['username'] = username
        session['role'] = user['role']
        session['full_name'] = user['full_name']
        session['department'] = user['department']
        log_event(username, 'login_success', f'{username} logged in successfully', 'info')
        return user
    log_event(username, 'login_failed', f'Failed login attempt for {username}', 'warning')
    return None

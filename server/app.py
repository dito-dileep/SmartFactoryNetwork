from datetime import datetime

from flask import Flask, jsonify, redirect, render_template, request, session

from server.config import APP_HOST, APP_PORT, BASE_DIR, SECRET_KEY
from server.database import get_recent_logs, get_thresholds, get_users, initialize_database, log_event
from server.authentication import login_user, require_roles
from server.historian import read_sensor_history, record_sensor_reading
from server.monitoring import build_overview

app = Flask(__name__, template_folder=str(BASE_DIR / 'dashboard' / 'templates'), static_folder=str(BASE_DIR / 'dashboard' / 'static'))
app.config['SECRET_KEY'] = SECRET_KEY

initialize_database()


@app.route('/')
def index():
    if 'username' in session:
        return redirect('/dashboard')
    return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login_route():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if not username or not password:
            return render_template('login.html', error='Please enter both username and password.')
        user = login_user(username, password)
        if user is None:
            return render_template('login.html', error='Invalid username or password.')
        return redirect('/dashboard')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')


@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect('/login')
    role = session.get('role')
    dashboard_titles = {
        'Administrator': 'Factory Administration Console',
        'IT User': 'IT Operations Console',
        'OT Operator': 'OT Operations Console',
        'Viewer': 'Read-only Monitoring Dashboard',
    }
    return render_template(
        'dashboard.html',
        user=session.get('username'),
        role=role,
        dashboard_title=dashboard_titles.get(role, 'Smart Factory Dashboard'),
    )


@app.route('/api/health')
def health():
    return jsonify({'status': 'ok', 'timestamp': datetime.utcnow().isoformat()})


@app.route('/api/dashboard-data')
def dashboard_data():
    if 'username' not in session:
        return jsonify({'error': 'Authentication required'}), 401
    overview = build_overview()
    history = read_sensor_history(30)
    logs = get_recent_logs(20)
    thresholds = get_thresholds()
    role = session.get('role', 'Viewer')
    permissions = {
        'Administrator': ['Full system access', 'Adjust thresholds', 'View all security logs'],
        'IT User': ['View business dashboard', 'Read monitoring data', 'Access approved links'],
        'OT Operator': ['Submit sensor data', 'Monitor temperature and smoke', 'View OT status'],
        'Viewer': ['Read-only monitoring', 'View dashboard graphs', 'View logs']
    }.get(role, ['View dashboard'])
    data = {
        'role': role,
        'permissions': permissions,
        'overview': overview,
        'history': history,
        'logs': logs,
        'thresholds': thresholds,
        'clients': [
            {'name': 'Laptop 1', 'role': 'Central Server', 'status': 'online'},
            {'name': 'Laptop 2', 'role': 'IT Department', 'status': 'online'},
            {'name': 'Laptop 3', 'role': 'OT Department', 'status': 'online'},
        ],
    }
    return jsonify(data)


@app.route('/api/submit-sensor', methods=['POST'])
@require_roles('OT Operator', 'Administrator')
def submit_sensor():
    payload = request.get_json(silent=True) or {}
    temperature = float(payload.get('temperature', 45))
    smoke = float(payload.get('smoke', 5))
    machine_status = payload.get('machine_status', 'Running')
    production_line = payload.get('production_line', 'Line A')
    device_identifier = payload.get('device_identifier', 'OT-LAPTOP-3')
    if temperature >= 60:
        alert_status = 'Warning' if temperature < 80 else 'Critical'
    else:
        alert_status = 'Normal'
    if smoke >= 25:
        alert_status = 'Warning' if smoke < 50 else 'Critical'
    record_sensor_reading({
        'temperature': temperature,
        'smoke': smoke,
        'machine_status': machine_status,
        'production_line': production_line,
        'device_identifier': device_identifier,
        'alert_status': alert_status,
        'source_role': session.get('role', 'OT Operator'),
    })
    log_event(session.get('username'), 'sensor_submission', f'Sensor update received from {device_identifier}', 'info')
    return jsonify({'status': 'success', 'alert_status': alert_status})


@app.route('/api/users')
@require_roles('Administrator', 'IT User')
def user_list():
    return jsonify({'users': get_users()})


@app.route('/api/thresholds', methods=['GET', 'POST'])
@require_roles('Administrator')
def thresholds_route():
    if request.method == 'POST':
        payload = request.get_json(silent=True) or {}
        from server.database import update_thresholds
        update_thresholds(
            temperature_warning=float(payload.get('temperature_warning', 60)),
            temperature_critical=float(payload.get('temperature_critical', 80)),
            smoke_warning=float(payload.get('smoke_warning', 25)),
            smoke_critical=float(payload.get('smoke_critical', 50)),
        )
        log_event(session.get('username'), 'threshold_update', 'Thresholds updated', 'info')
        return jsonify({'status': 'updated'})
    return jsonify({'thresholds': get_thresholds()})


if __name__ == '__main__':
    app.run(host=APP_HOST, port=APP_PORT, debug=True)

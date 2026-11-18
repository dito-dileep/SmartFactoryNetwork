import sqlite3
from werkzeug.security import generate_password_hash

from server.config import DB_PATH, SCHEMA_PATH, DEFAULT_THRESHOLDS


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()
    try:
        schema_sql = SCHEMA_PATH.read_text(encoding='utf-8')
        conn.executescript(schema_sql)
        users = [
            ('admin', generate_password_hash('Admin@123'), 'Administrator', 'System Admin', 'Administration'),
            ('it_user', generate_password_hash('ITUser@123'), 'IT User', 'IT Operations', 'IT'),
            ('ot_operator', generate_password_hash('OTUser@123'), 'OT Operator', 'Plant Operator', 'OT'),
            ('viewer', generate_password_hash('Viewer@123'), 'Viewer', 'Operations Viewer', 'Management'),
        ]
        for username, password_hash, role, full_name, department in users:
            conn.execute(
                '''
                INSERT OR IGNORE INTO users (username, password_hash, role, full_name, department)
                VALUES (?, ?, ?, ?, ?)
                ''',
                (username, password_hash, role, full_name, department),
            )
        conn.commit()
    finally:
        conn.close()


def get_user_by_username(username):
    conn = get_connection()
    try:
        row = conn.execute(
            'SELECT id, username, password_hash, role, full_name, department FROM users WHERE username = ?',
            (username,),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_users():
    conn = get_connection()
    try:
        rows = conn.execute(
            'SELECT id, username, role, full_name, department FROM users ORDER BY id'
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def log_event(username, event_type, message, severity='info'):
    conn = get_connection()
    try:
        conn.execute(
            'INSERT INTO security_log (timestamp, username, event_type, message, severity) VALUES (datetime("now"), ?, ?, ?, ?)',
            (username, event_type, message, severity),
        )
        conn.commit()
    finally:
        conn.close()


def get_recent_logs(limit=50):
    conn = get_connection()
    try:
        rows = conn.execute(
            'SELECT timestamp, username, event_type, message, severity FROM security_log ORDER BY id DESC LIMIT ?',
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def save_sensor_data(temperature, smoke, machine_status, production_line, device_identifier, alert_status, source_role='OT'):
    conn = get_connection()
    try:
        conn.execute(
            '''
            INSERT INTO sensor_data (timestamp, temperature, smoke, machine_status, production_line, device_identifier, alert_status, source_role)
            VALUES (datetime("now"), ?, ?, ?, ?, ?, ?, ?)
            ''',
            (temperature, smoke, machine_status, production_line, device_identifier, alert_status, source_role),
        )
        conn.commit()
    finally:
        conn.close()


def get_sensor_history(limit=30):
    conn = get_connection()
    try:
        rows = conn.execute(
            '''
            SELECT timestamp, temperature, smoke, machine_status, production_line, device_identifier, alert_status
            FROM sensor_data ORDER BY id DESC LIMIT ?
            ''',
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows][::-1]
    finally:
        conn.close()


def get_thresholds():
    conn = get_connection()
    try:
        row = conn.execute('SELECT temperature_warning, temperature_critical, smoke_warning, smoke_critical FROM thresholds WHERE id = 1').fetchone()
        return dict(row) if row else DEFAULT_THRESHOLDS
    finally:
        conn.close()


def update_thresholds(**values):
    conn = get_connection()
    try:
        current = get_thresholds()
        current.update(values)
        conn.execute(
            '''
            UPDATE thresholds
            SET temperature_warning = ?, temperature_critical = ?, smoke_warning = ?, smoke_critical = ?
            WHERE id = 1
            ''',
            (
                current['temperature_warning'],
                current['temperature_critical'],
                current['smoke_warning'],
                current['smoke_critical'],
            ),
        )
        conn.commit()
    finally:
        conn.close()

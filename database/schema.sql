CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL,
    full_name TEXT,
    department TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sensor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    temperature REAL,
    smoke REAL,
    machine_status TEXT,
    production_line TEXT,
    device_identifier TEXT,
    alert_status TEXT,
    source_role TEXT DEFAULT 'OT'
);

CREATE TABLE IF NOT EXISTS security_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    username TEXT,
    event_type TEXT NOT NULL,
    message TEXT NOT NULL,
    severity TEXT DEFAULT 'info'
);

CREATE TABLE IF NOT EXISTS thresholds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature_warning REAL DEFAULT 60.0,
    temperature_critical REAL DEFAULT 80.0,
    smoke_warning REAL DEFAULT 25.0,
    smoke_critical REAL DEFAULT 50.0
);

INSERT OR IGNORE INTO thresholds (id, temperature_warning, temperature_critical, smoke_warning, smoke_critical) VALUES (1, 60.0, 80.0, 25.0, 50.0);

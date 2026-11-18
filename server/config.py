import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.getenv('SMART_FACTORY_DB_PATH', BASE_DIR / 'database' / 'smart_factory.db'))
SCHEMA_PATH = BASE_DIR / 'database' / 'schema.sql'
SECRET_KEY = os.getenv('SMART_FACTORY_SECRET_KEY', 'smart-factory-demo-secret-change-me')
APP_HOST = os.getenv('SMART_FACTORY_HOST', '0.0.0.0')
APP_PORT = int(os.getenv('SMART_FACTORY_PORT', '5000'))
DEFAULT_THRESHOLDS = {
    'temperature_warning': 60.0,
    'temperature_critical': 80.0,
    'smoke_warning': 25.0,
    'smoke_critical': 50.0,
}
SERVER_SLEEP_SECONDS = 10

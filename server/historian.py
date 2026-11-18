from server.database import get_sensor_history, save_sensor_data


def record_sensor_reading(payload):
    save_sensor_data(
        temperature=payload.get('temperature', 0),
        smoke=payload.get('smoke', 0),
        machine_status=payload.get('machine_status', 'Running'),
        production_line=payload.get('production_line', 'Line A'),
        device_identifier=payload.get('device_identifier', 'SIM-01'),
        alert_status=payload.get('alert_status', 'Normal'),
        source_role=payload.get('source_role', 'OT'),
    )
    return {'status': 'saved'}


def read_sensor_history(limit=30):
    return get_sensor_history(limit)

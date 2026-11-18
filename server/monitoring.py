import platform
import re
import socket
import subprocess

import psutil


def get_system_stats():
    return {
        'hostname': socket.gethostname(),
        'cpu_percent': round(psutil.cpu_percent(interval=None), 2),
        'memory_percent': round(psutil.virtual_memory().percent, 2),
        'disk_percent': round(psutil.disk_usage('/').percent, 2),
        'platform': platform.platform(),
    }


def get_network_interfaces():
    counters = psutil.net_io_counters(pernic=True)
    interfaces = []
    for name, stats in counters.items():
        interfaces.append({
            'name': name,
            'bytes_sent': stats.bytes_sent,
            'bytes_recv': stats.bytes_recv,
            'packets_sent': stats.packets_sent,
            'packets_recv': stats.packets_recv,
            'status': 'online' if stats.bytes_sent + stats.bytes_recv > 0 else 'idle',
        })
    return interfaces


def get_wifi_status():
    try:
        result = subprocess.run(['netsh', 'wlan', 'show', 'interfaces'], capture_output=True, text=True, check=False)
        output = result.stdout
        if not output:
            return {'status': 'not_available', 'ssid': 'Unknown', 'signal_percent': 0}
        ssid_match = re.search(r'SSID\s*:\s*(.+)', output, re.IGNORECASE)
        signal_match = re.search(r'Signal\s*:\s*([0-9]+)\s*%', output, re.IGNORECASE)
        status_match = re.search(r'Status\s*:\s*(.+)', output, re.IGNORECASE)
        return {
            'status': status_match.group(1).strip() if status_match else 'unknown',
            'ssid': ssid_match.group(1).strip() if ssid_match else 'Unknown',
            'signal_percent': int(signal_match.group(1)) if signal_match else 0,
        }
    except Exception:
        return {'status': 'not_available', 'ssid': 'Unknown', 'signal_percent': 0}


def build_overview():
    return {
        'it_zone': 'Enabled',
        'ot_zone': 'Active',
        'dmz_zone': 'Monitored',
        'factory_mode': 'Secure Simulation',
        'client_count': 3,
        'system': get_system_stats(),
        'wifi': get_wifi_status(),
        'network': get_network_interfaces(),
    }

import argparse
import json
import random
import sys
import time
from urllib import error, parse, request


def login(server_url):
    opener = request.build_opener(request.HTTPCookieProcessor())
    payload = {'username': 'ot_operator', 'password': 'OTUser@123'}
    login_req = request.Request(
        server_url.rstrip('/') + '/login',
        data=parse.urlencode(payload).encode('utf-8'),
        headers={'Content-Type': 'application/x-www-form-urlencoded'},
        method='POST',
    )
    try:
        with opener.open(login_req, timeout=10) as response:
            print(f'[{time.strftime("%H:%M:%S")}] Login status: {response.status}')
            return opener
    except error.HTTPError as exc:
        print(f'Login failed: {exc.code} - {exc.read().decode("utf-8", "ignore")}')
        raise


def send_payload(opener, server_url, payload):
    req = request.Request(
        server_url.rstrip('/') + '/api/submit-sensor',
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    try:
        with opener.open(req, timeout=10) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            print(f'[{time.strftime("%H:%M:%S")}] {data}')
    except error.HTTPError as exc:
        print(f'[{time.strftime("%H:%M:%S")}] HTTP error {exc.code}: {exc.read().decode("utf-8", "ignore")}')
        return False
    return True


def generate_payload(index):
    temperature = round(random.uniform(35, 90), 2)
    smoke = round(random.uniform(2, 55), 2)
    machine_status = 'Warning' if temperature >= 75 or smoke >= 30 else 'Running'
    return {
        'temperature': temperature,
        'smoke': smoke,
        'machine_status': machine_status,
        'production_line': f'Line {chr(65 + (index % 3))}',
        'device_identifier': 'SIM-OT-CLIENT',
        'alert_status': 'Normal',
    }


def main():
    parser = argparse.ArgumentParser(description='Smart Factory industrial sensor simulator')
    parser.add_argument('--server', default='http://127.0.0.1:5000', help='Central server URL')
    parser.add_argument('--interval', type=int, default=10, help='Seconds between sensor updates')
    parser.add_argument('--count', type=int, default=0, help='Number of updates (0 = infinite)')
    args = parser.parse_args()
    print(f'Starting simulator against {args.server}')
    opener = login(args.server)
    index = 0
    while True:
        payload = generate_payload(index)
        send_payload(opener, args.server, payload)
        index += 1
        if args.count and index >= args.count:
            break
        time.sleep(args.interval)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nSimulator stopped by user.')
        sys.exit(0)

import json
import random
import time
from urllib import error, parse, request

SERVER_URL = 'http://127.0.0.1:5000'
USERNAME = 'ot_operator'
PASSWORD = 'OTUser@123'


def build_opener():
    return request.build_opener(request.HTTPCookieProcessor())


def login(opener):
    payload = {'username': USERNAME, 'password': PASSWORD}
    req = request.Request(
        SERVER_URL.rstrip('/') + '/login',
        data=parse.urlencode(payload).encode('utf-8'),
        headers={'Content-Type': 'application/x-www-form-urlencoded'},
        method='POST',
    )
    try:
        with opener.open(req, timeout=10) as resp:
            return resp.status, resp.geturl()
    except error.HTTPError as exc:
        return exc.code, exc.geturl()


def post_sensor(opener, temperature, smoke, machine_status, line_name='Line A', device='OT-LAPTOP-3'):
    payload = {
        'temperature': temperature,
        'smoke': smoke,
        'machine_status': machine_status,
        'production_line': line_name,
        'device_identifier': device,
        'alert_status': 'Normal',
    }
    req = request.Request(
        SERVER_URL.rstrip('/') + '/api/submit-sensor',
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    try:
        with opener.open(req, timeout=10) as resp:
            response = json.loads(resp.read().decode('utf-8'))
            print(f'[{time.strftime("%H:%M:%S")}] Sensor update accepted: {resp.status}')
            print(response)
    except error.HTTPError as exc:
        print(f'[{time.strftime("%H:%M:%S")}] Sensor update failed: {exc.code}')
        print(exc.read().decode('utf-8', 'ignore'))


if __name__ == '__main__':
    opener = build_opener()
    print('Smart Factory OT Client')
    login_status, login_url = login(opener)
    print(f'Login status: {login_status}, redirected to: {login_url}')
    for _ in range(6):
        temp = round(random.uniform(40, 88), 2)
        smoke = round(random.uniform(5, 60), 2)
        machine_status = 'Running' if temp < 75 else 'Warning'
        post_sensor(opener, temp, smoke, machine_status)
        time.sleep(5)

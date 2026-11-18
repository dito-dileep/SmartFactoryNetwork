import json
from urllib import error, parse, request

SERVER_URL = 'http://127.0.0.1:5000'
USERNAME = 'it_user'
PASSWORD = 'ITUser@123'


def build_opener():
    return request.build_opener(request.HTTPCookieProcessor())


def login(opener):
    data = parse.urlencode({'username': USERNAME, 'password': PASSWORD}).encode('utf-8')
    req = request.Request(SERVER_URL.rstrip('/') + '/login', data=data, method='POST')
    req.add_header('Content-Type', 'application/x-www-form-urlencoded')
    try:
        with opener.open(req, timeout=10) as resp:
            return resp.status, resp.geturl()
    except error.HTTPError as exc:
        return exc.code, exc.geturl()


def call_api(opener, path, payload=None, method='GET'):
    url = SERVER_URL.rstrip('/') + path
    headers = {}
    data = None
    if payload is not None:
        if method.upper() == 'POST':
            data = json.dumps(payload).encode('utf-8')
            headers['Content-Type'] = 'application/json'
    req = request.Request(url, data=data, headers=headers, method=method)
    try:
        with opener.open(req, timeout=10) as resp:
            body = resp.read().decode('utf-8', 'ignore')
            return resp.status, json.loads(body) if body else {}
    except error.HTTPError as exc:
        body = exc.read().decode('utf-8', 'ignore')
        return exc.code, json.loads(body) if body else {'error': 'HTTPError'}


if __name__ == '__main__':
    opener = build_opener()
    print('Smart Factory IT Client')
    print('Attempting to connect to the central server: ' + SERVER_URL)
    print('Logging in as IT user...')
    login_status, login_url = login(opener)
    print(f'Login status: {login_status}, redirected to: {login_url}')
    status, payload = call_api(opener, '/api/dashboard-data', method='GET')
    print(f'Server response status: {status}')
    print(json.dumps(payload, indent=2)[:1500])

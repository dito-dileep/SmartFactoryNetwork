import unittest

from server.app import app


class SmartFactoryTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_login_success(self):
        resp = self.client.post('/login', data={'username': 'admin', 'password': 'Admin@123'})
        self.assertEqual(resp.status_code, 302)

    def test_dashboard_data_requires_auth(self):
        resp = self.client.get('/api/dashboard-data')
        self.assertEqual(resp.status_code, 401)

    def test_it_user_cannot_submit_sensor_data(self):
        self.client.post('/login', data={'username': 'it_user', 'password': 'ITUser@123'})
        resp = self.client.post('/api/submit-sensor', json={'temperature': 70, 'smoke': 20})
        self.assertEqual(resp.status_code, 403)

    def test_ot_operator_can_submit_sensor_data(self):
        self.client.post('/login', data={'username': 'ot_operator', 'password': 'OTUser@123'})
        resp = self.client.post('/api/submit-sensor', json={'temperature': 72, 'smoke': 30, 'device_identifier': 'TEST-SENSOR'})
        self.assertEqual(resp.status_code, 200)

    def test_dashboard_data_returns_expected_structure(self):
        self.client.post('/login', data={'username': 'admin', 'password': 'Admin@123'})
        resp = self.client.get('/api/dashboard-data')
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertIn('overview', data)
        self.assertIn('history', data)
        self.assertIn('logs', data)
        self.assertIn('thresholds', data)

    def test_dashboard_has_role_specific_console(self):
        accounts = [
            ('admin', 'Admin@123', 'Administrator', 'Factory Administration Console'),
            ('it_user', 'ITUser@123', 'IT User', 'IT Operations Console'),
            ('ot_operator', 'OTUser@123', 'OT Operator', 'OT Operations Console'),
            ('viewer', 'Viewer@123', 'Viewer', 'Read-only Monitoring Dashboard'),
        ]
        for username, password, role, title in accounts:
            with self.subTest(role=title):
                client = app.test_client()
                client.post('/login', data={'username': username, 'password': password})
                response = client.get('/dashboard')
                self.assertEqual(response.status_code, 200)
                self.assertIn(title.encode(), response.data)
                self.assertIn(f'data-role="{role}"'.encode(), response.data)


if __name__ == '__main__':
    unittest.main()

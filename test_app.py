import unittest
from app import app, tasks

class LabTests(unittest.TestCase):
    def setUp(self):
        tasks.clear()
        self.client = app.test_client()
    def test_index(self):
        self.assertEqual(self.client.get('/').status_code, 200)
    def test_task(self):
        response = self.client.post('/', data={'task': 'Estudar SCA'}, follow_redirects=True)
        self.assertIn(b'Estudar SCA', response.data)
    def test_status(self):
        self.assertEqual(self.client.get('/status').json['status'], 'ok')

if __name__ == '__main__':
    unittest.main()

import json
import os
import threading
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from app import Handler

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        cls.base = 'http://127.0.0.1:' + str(cls.server.server_port)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_health(self):
        with urlopen(self.base + '/health') as response:
            self.assertEqual(json.load(response)['status'], 'healthy')

    def test_catalog(self):
        with urlopen(self.base + '/products') as response:
            self.assertGreaterEqual(len(json.load(response)), 2)

    def test_missing_product(self):
        with self.assertRaises(HTTPError) as caught:
            urlopen(self.base + '/products/999')
        self.assertEqual(caught.exception.code, 404)
        caught.exception.close()

    def test_metrics(self):
        with urlopen(self.base + '/products') as response:
            response.read()
        with urlopen(self.base + '/metrics') as response:
            self.assertIn('meow_http_requests_total{route="/products",status="200"}', response.read().decode())

    def test_demo_error(self):
        with patch.dict(os.environ, {'DEMO_ERRORS': '1'}):
            with self.assertRaises(HTTPError) as caught:
                urlopen(self.base + '/demo/error')
            self.assertEqual(caught.exception.code, 500)
            caught.exception.close()

if __name__ == '__main__':
    unittest.main()

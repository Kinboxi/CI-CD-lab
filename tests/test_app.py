import json
import os
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from unittest.mock import patch

from app import Handler, greeting


class UnitTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting("DevOps"), "Hello, DevOps!")

    def test_strips_spaces(self):
        self.assertEqual(greeting("  CI  "), "Hello, CI!")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            greeting("   ")


class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def test_health(self):
        with urllib.request.urlopen(self.url + "/healthz", timeout=3) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.load(response)["status"], "ok")

    def test_unhealthy_is_503(self):
        with patch.dict(os.environ, {"FAIL_HEALTH": "1"}):
            with self.assertRaises(urllib.error.HTTPError) as error:
                urllib.request.urlopen(self.url + "/healthz", timeout=3)
            self.assertEqual(error.exception.code, 503)
            error.exception.close()

    def test_missing_route(self):
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(self.url + "/missing", timeout=3)
        self.assertEqual(error.exception.code, 404)
        error.exception.close()

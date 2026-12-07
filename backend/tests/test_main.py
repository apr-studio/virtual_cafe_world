import unittest

from main import app, health_check, read_root


class TestMain(unittest.TestCase):
    def test_read_root_returns_api_status(self):
        self.assertEqual(
            read_root(),
            {
                "message": "Welcome to Virtual Café World!",
                "status": "running",
            },
        )

    def test_app_metadata(self):
        self.assertEqual(app.title, "Virtual Café World API")
        self.assertEqual(app.version, "0.1.0")

    def test_health_check(self):
        self.assertEqual(health_check(), {"status": "ok"})


if __name__ == "__main__":
    unittest.main()

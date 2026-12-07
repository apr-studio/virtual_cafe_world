import unittest

from main import app, read_root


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


if __name__ == "__main__":
    unittest.main()

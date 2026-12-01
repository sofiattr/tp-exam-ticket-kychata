import unittest
from app import app, pyramidal_number


class TestPyramidalApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_pyramidal_values(self):
        self.assertEqual(pyramidal_number(0), 0)
        self.assertEqual(pyramidal_number(1), 1)
        self.assertEqual(pyramidal_number(2), 4)
        self.assertEqual(pyramidal_number(3), 10)
        self.assertEqual(pyramidal_number(4), 20)

    def test_negative_raises_exception(self):
        with self.assertRaises(ValueError):
            pyramidal_number(-1)
        with self.assertRaises(ValueError):
            pyramidal_number(-10)

    def test_web_route_success(self):
        response = self.client.get("/?n=4")
        self.assertEqual(response.status_code, 200)
        self.assertIn("P(4) = 20", response.get_data(as_text=True))

    def test_web_route_negative(self):
        response = self.client.get("/?n=-3")
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
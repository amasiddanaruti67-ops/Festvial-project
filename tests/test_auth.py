import unittest

from config import Config
from app import create_app, db
from app.models import Category, User
from app.services.seed import seed_demo_data


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test-secret"
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    WTF_CSRF_ENABLED = False


class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(TestConfig)
        self.client = self.app.test_client()
        with self.app.app_context():
            seed_demo_data()
            self.category_id = Category.query.filter_by(name="Culture").one().id

    def tearDown(self):
        with self.app.app_context():
            db.drop_all()
            db.engine.dispose()

    def register(self, email="maya@example.com", password="karnataka123"):
        return self.client.post(
            "/register",
            data={
                "name": "Maya Rao",
                "email": email,
                "password": password,
                "confirm_password": password,
            },
        )

    def test_registration_hashes_password_and_profile_saves_preferences(self):
        response = self.register()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers["Location"], "/profile")

        with self.app.app_context():
            user = User.query.filter_by(email="maya@example.com").one()
            self.assertNotEqual(user.password_hash, "karnataka123")
            self.assertTrue(user.check_password("karnataka123"))

        response = self.client.post(
            "/profile",
            data={
                "name": "Maya R.",
                "location": "Hubballi|Dharwad",
                "interests": [str(self.category_id)],
            },
        )
        self.assertEqual(response.status_code, 302)

        with self.app.app_context():
            user = User.query.filter_by(email="maya@example.com").one()
            self.assertEqual(user.name, "Maya R.")
            self.assertEqual(user.selected_city, "Hubballi")
            self.assertEqual(user.selected_district, "Dharwad")
            self.assertEqual(
                [interest.category.name for interest in user.interests],
                ["Culture"],
            )

    def test_duplicate_email_and_short_password_are_rejected(self):
        response = self.register(password="short")
        self.assertEqual(response.status_code, 200)
        with self.app.app_context():
            self.assertEqual(User.query.count(), 0)

        self.assertEqual(self.register().status_code, 302)
        self.client.post("/logout")

        response = self.register(email="MAYA@example.com")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"already exists", response.data)
        with self.app.app_context():
            self.assertEqual(User.query.count(), 1)

    def test_login_rejects_bad_credentials_and_external_next_url(self):
        self.register()
        self.client.post("/logout")

        bad_login = self.client.post(
            "/login",
            data={"email": "maya@example.com", "password": "incorrect-password"},
        )
        self.assertEqual(bad_login.status_code, 200)
        self.assertIn(b"Email or password is incorrect", bad_login.data)

        login = self.client.post(
            "/login?next=https://example.com/",
            data={"email": "MAYA@example.com", "password": "karnataka123"},
        )
        self.assertEqual(login.status_code, 302)
        self.assertEqual(login.headers["Location"], "/")
        self.assertEqual(self.client.get("/profile").status_code, 200)

    def test_csrf_protects_account_creation(self):
        self.app.config["WTF_CSRF_ENABLED"] = True
        response = self.client.post(
            "/register",
            data={
                "name": "Maya Rao",
                "email": "maya@example.com",
                "password": "karnataka123",
                "confirm_password": "karnataka123",
            },
        )
        self.assertEqual(response.status_code, 400)
        with self.app.app_context():
            self.assertEqual(User.query.count(), 0)


if __name__ == "__main__":
    unittest.main()

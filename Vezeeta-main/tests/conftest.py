"""Tests use a real MongoDB server and a separate database that is wiped first."""
import os
import secrets

os.environ["MONGO_CONNECTION_STRING"] = os.getenv(
    "TEST_MONGO_URL", "mongodb://127.0.0.1:27017"
)
os.environ["MONGO_DATABASE"] = "vezeeta_test"
os.environ["JWT_SECRET"] = secrets.token_hex(32)
os.environ["ADMIN_EMAIL"] = "admin@example.com"
os.environ["ADMIN_PASSWORD"] = secrets.token_hex(12)

import pytest
from fastapi.testclient import TestClient
from pymongo import MongoClient

from main import app
from services import login_guard

DOCTOR_INFO = {
    "specialty": "Cardiology",
    "experience": 5,
    "price": 300,
    "location": "Maadi",
    "waiting_time": 15,
}


@pytest.fixture(scope="session")
def client():
    with MongoClient(os.environ["MONGO_CONNECTION_STRING"]) as mongo:
        mongo.drop_database("vezeeta_test")
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def clean_login_guard():
    login_guard._failures.clear()


class Account:
    def __init__(self, client, data, password):
        self.client, self.password = client, password
        self.id, self.email, self.role = data["id"], data["email"], data["role"]
        self.headers = {"Authorization": f"Bearer {data['token']}"}

    def call(self, method, path, json=None):
        return self.client.request(method, path, json=json, headers=self.headers)


def registration(**changes):
    return {
        "first_name": "Test",
        "last_name": "User",
        "gender": "male",
        "email": f"{secrets.token_hex(6)}@example.com",
        "phone_number": f"010{secrets.randbelow(10**8):08d}",
        "password": secrets.token_hex(8),
        **changes,
    }


@pytest.fixture
def new_patient(client):
    def create():
        data = registration()
        response = client.post("/user/register", json=data)
        assert response.status_code == 200, response.text
        return Account(client, response.json(), data["password"])

    return create


@pytest.fixture
def patient(new_patient):
    return new_patient()


@pytest.fixture
def admin(client):
    password = os.environ["ADMIN_PASSWORD"]
    response = client.post(
        "/user/login", json={"email": "admin@example.com", "password": password}
    )
    return Account(client, response.json(), password)


@pytest.fixture
def new_doctor(new_patient, admin):
    def create():
        account = new_patient()
        path = f"/user/{account.id}/make-doctor"
        assert admin.call("PUT", path, DOCTOR_INFO).status_code == 200
        return account

    return create


@pytest.fixture
def doctor(new_doctor):
    return new_doctor()

import pytest
from conftest import DOCTOR_INFO, registration


def test_picture_and_medical_history_are_optional(client):
    data = registration(image_url=None, medical_history=None)
    assert client.post("/user/register", json=data).status_code == 200


@pytest.mark.parametrize("role", ["admin", "doctor"])
def test_new_accounts_are_always_patients(client, role):
    data = registration(role=role, doctor_information={**DOCTOR_INFO, "rating": 5})
    assert client.post("/user/register", json=data).json()["role"] == "patient"


@pytest.mark.parametrize(
    "change",
    [
        {"email": "not-an-email"},
        {"phone_number": "123"},
        {"password": "short"},
        {"gender": "x"},
        {"first_name": ""},
    ],
)
def test_invalid_registration_is_rejected(client, change):
    response = client.post("/user/register", json=registration(**change))
    assert response.status_code == 422


@pytest.mark.parametrize("field", ["email", "phone_number"])
def test_duplicate_email_or_phone_is_rejected(client, field):
    first = registration()
    client.post("/user/register", json=first)
    again = registration(**{field: first[field]})
    assert client.post("/user/register", json=again).status_code == 409


def test_login_and_logout(client, patient):
    login = {"email": patient.email, "password": patient.password}
    assert client.post("/user/login", json=login).status_code == 200
    assert patient.call("GET", "/user/").status_code == 200
    assert patient.call("POST", "/user/logout").status_code == 200
    assert patient.call("GET", "/user/").status_code == 401


def test_repeated_wrong_passwords_are_blocked(client, patient):
    wrong = {"email": patient.email, "password": "wrong-password"}
    codes = [client.post("/user/login", json=wrong).status_code for _ in range(6)]
    assert codes == [401] * 5 + [429]


def test_forged_token_is_rejected(client):
    headers = {"Authorization": "Bearer not.a.token"}
    assert client.get("/user/", headers=headers).status_code == 401

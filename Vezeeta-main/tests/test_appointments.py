from concurrent.futures import ThreadPoolExecutor

import pytest

DATE = "Friday, December 25, 2026, 10:00 AM - 12:00 PM"


def book(patient, doctor, date=DATE, **extra):
    data = {"doctor_id": doctor.id, "date": date, **extra}
    return patient.call("POST", "/appointment/", data)


@pytest.fixture
def path(patient, doctor):
    return f"/appointment/{book(patient, doctor).json()['_id']}"


def test_booking_starts_as_pending(patient, doctor):
    response = book(patient, doctor, status="accepted")
    assert response.status_code == 200
    assert response.json()["status"] == "pending"


def test_same_time_cannot_be_booked_twice(new_patient, patient, doctor, new_doctor):
    assert book(patient, doctor).status_code == 200
    assert book(new_patient(), doctor).status_code == 409
    assert book(new_patient(), doctor, f"  {DATE.upper()} ").status_code == 409
    assert book(new_patient(), new_doctor()).status_code == 200


def test_only_one_of_many_simultaneous_bookings_wins(patient, doctor):
    with ThreadPoolExecutor(10) as pool:
        results = pool.map(lambda _: book(patient, doctor).status_code, range(10))
    assert sorted(results) == [200] + [409] * 9


def test_booking_needs_a_real_doctor(patient, new_patient):
    assert book(patient, new_patient()).status_code == 404


@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE"])
def test_strangers_cannot_touch_an_appointment(
    client, new_patient, new_doctor, path, method
):
    body = {"status": "accepted"} if method == "PUT" else None
    assert client.request(method, path, json=body).status_code == 401
    assert new_doctor().call(method, path, body).status_code == 404
    assert new_patient().call(method, path, body).status_code in (403, 404)


def test_only_the_doctor_accepts(patient, doctor, path):
    accepted = {"status": "accepted"}
    assert patient.call("PUT", path, accepted).status_code == 403
    assert doctor.call("PUT", path, {"status": "anything"}).status_code == 422
    assert doctor.call("PUT", path, accepted).json()["status"] == "accepted"


def test_lists_show_names(patient, doctor, path):
    mine = patient.call("GET", "/appointment/by-patient").json()
    assert [item["doctor_name"] for item in mine] == ["Test User"]
    theirs = doctor.call("GET", "/appointment/").json()
    assert [item["patient_id"] for item in theirs] == [patient.id]


def test_cancelling_frees_the_time(patient, new_patient, doctor, path):
    assert patient.call("DELETE", path).status_code == 200
    assert book(new_patient(), doctor).status_code == 200

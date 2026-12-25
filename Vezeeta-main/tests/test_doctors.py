from conftest import DOCTOR_INFO

REQUEST = {"request_message": "Please review", "doctor_data": DOCTOR_INFO}


def test_patient_cannot_become_a_doctor_alone(patient):
    path = f"/user/{patient.id}/make-doctor"
    assert patient.call("PUT", path, DOCTOR_INFO).status_code == 403


def test_request_list_is_for_admins_only(client, patient, admin):
    assert client.get("/request").status_code == 401
    assert patient.call("GET", "/request").status_code == 403
    assert admin.call("GET", "/request").status_code == 200


def test_admin_approves_a_request(client, patient, admin):
    cheating = {**REQUEST, "doctor_data": {**DOCTOR_INFO, "rating": 5}}
    request = patient.call("POST", "/request", cheating).json()
    assert patient.call("POST", "/request", REQUEST).status_code == 409

    path = f"/request/approve/{request['_id']}"
    assert patient.call("PUT", path).status_code == 403
    assert admin.call("PUT", path).status_code == 200

    doctor = client.get(f"/doctor/{patient.id}").json()
    assert doctor["doctor_information"]["rating"] == 0


def test_admin_denies_a_request(client, patient, admin):
    request = patient.call("POST", "/request", REQUEST).json()
    assert admin.call("PUT", f"/request/deny/{request['_id']}").status_code == 200
    assert client.get(f"/doctor/{patient.id}").status_code == 404


def test_public_profile_hides_private_data(client, doctor):
    profile = client.get(f"/doctor/{doctor.id}").json()
    assert not {"email", "phone_number", "medical_history"} & set(profile)
    assert client.get("/doctor/").status_code == 200


def test_invalid_doctor_id(client):
    assert client.get("/doctor/abc").status_code == 422

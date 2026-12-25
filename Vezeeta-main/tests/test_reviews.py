def review(account, doctor, rating):
    data = {"doctor_id": doctor.id, "rating": rating, "comment": "", "angry": False}
    return account.call("POST", "/review/setReview", data).status_code


def test_one_review_per_patient(client, new_patient, doctor):
    first = new_patient()
    assert review(first, doctor, 2) == 200
    assert review(first, doctor, 5) == 409
    assert review(new_patient(), doctor, 4) == 200

    profile = client.get(f"/doctor/{doctor.id}").json()
    assert profile["doctor_information"]["rating"] == 3
    assert len(client.get(f"/review/{doctor.id}/allReviews").json()) == 2


def test_doctors_cannot_review_themselves(doctor):
    assert review(doctor, doctor, 5) == 403


def test_rating_must_be_between_one_and_five(patient, doctor):
    assert review(patient, doctor, 6) == 422

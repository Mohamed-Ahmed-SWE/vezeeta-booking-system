"""Fill an empty database with sample doctors, patients and reviews.

Usage: python seed_demo.py
All sample accounts share one password: DEMO_PASSWORD, or a random one.
"""
import asyncio
import os
import secrets

from core.security import get_password_hash
from core.setup import create_admin_user, start_beanie
from models.user import UserModel
from schemas.review import ReviewSchema
from schemas.user import DoctorSchema
from services.doctors import promote_to_doctor
from services.reviews import add_review

# name, picture, gender, specialty, area
DOCTORS = [
    ("Ahmed Salem", "Dr. Ahmed Salem.avif", "male", "Cardiology", "Nasr City"),
    ("Mariam Hafez", "Dr. Mariam Hafez.jpg", "female", "Dermatology", "Zamalek"),
    ("Karim Nabil", "Dr. Karim Nabil.avif", "male", "Orthopedics", "Maadi"),
    ("Salma Ehab", "Dr. Salma Ehab.jpg", "female", "Pediatrics", "New Cairo"),
    ("Tarek Ismail", "Dr. Tarek Ismail.avif", "male", "Neurology", "Heliopolis"),
    ("Hoda Shabaan", "Dr. Hoda Shabaan.jpg", "female", "Gynecology", "Dokki"),
    ("Omar Hamdy", "Dr. Omar Hamdy.avif", "male", "Ophthalmology", "Shubra"),
    ("Yasmin Fathy", "Dr. Yasmin Fathy.jpg", "female", "Psychiatry", "Maadi"),
    ("Wael Soliman", "Dr. Wael Soliman.avif", "male", "Internal Medicine", "El Rehab"),
    ("Nour Gamal", "Dr. Nour Gamal.jpg", "female", "Cardiology", "Garden City"),
    ("Samer Farid", "Dr. Samer Farid.avif", "male", "General Surgery", "Mohandessin"),
    ("Hani Anwar", "Dr. Hani Anwar.avif", "male", "Dermatology", "6th of October"),
]
PATIENTS = ["Sara Adel", "Youssef Ali", "Nada Samy", "Hassan Omar"]
RATINGS = [(5, 5, 4, 5), (4, 5, 4, 4), (5, 4, 3, 5), (4, 4, 4, 3)]


async def create_user(index: int, name: str, password_hash: str, **extra) -> UserModel:
    first_name, last_name = name.split()
    return await UserModel(
        first_name=first_name,
        last_name=last_name,
        email=f"{first_name}.{last_name}@example.com".lower(),
        phone_number=f"010{index:08d}",
        hashed_password=password_hash,
        **extra,
    ).insert()


async def seed() -> None:
    client = await start_beanie()
    if await UserModel.find(UserModel.role != "admin").count():
        raise SystemExit("The database already has users. Nothing was changed.")
    await create_admin_user()

    password = os.getenv("DEMO_PASSWORD") or secrets.token_urlsafe(9)
    password_hash = get_password_hash(password)

    patients = [
        await create_user(100 + index, name, password_hash, gender="female" if index % 2 == 0 else "male")
        for index, name in enumerate(PATIENTS)
    ]
    for index, (name, picture, gender, specialty, area) in enumerate(DOCTORS):
        user = await create_user(
            200 + index, name, password_hash, gender=gender, image_url=f"/images/{picture}"
        )
        await promote_to_doctor(
            user,
            DoctorSchema(
                specialty=specialty,
                location=area,
                price=200 + index * 35 % 300,
                experience=4 + index * 5 % 21,
                waiting_time=10 + index * 5 % 30,
            ),
        )
        for patient, rating in zip(patients, RATINGS[index % len(RATINGS)]):
            review = ReviewSchema(doctor_id=user.id, rating=rating, comment="", angry=False)
            await add_review(review, patient)

    client.close()
    print(f"Created {len(DOCTORS)} doctors and {len(PATIENTS)} patients.")
    print("Patient login: sara.adel@example.com")
    print("Doctor login:  ahmed.salem@example.com")
    if not os.getenv("DEMO_PASSWORD"):
        print(f"Password for all of them: {password}")


if __name__ == "__main__":
    asyncio.run(seed())

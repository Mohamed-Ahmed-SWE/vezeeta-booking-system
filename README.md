# Vezeeta Booking System

A full-stack doctor booking website. Patients find doctors and book visits, doctors manage their appointments, and an admin approves new doctors.

This is a student project inspired by Vezeeta. It is not connected to the real company, and the doctors, prices and reviews are sample data.

![Doctors page](docs/screenshots/doctors.png)

## Demo video



https://github.com/user-attachments/assets/272333df-240f-4fa4-81dc-f598ede3826c



[Download the demo video](docs/vezeeta-demo.mp4) (85 seconds, with voice and captions)

## Team

Mohamed Ahmed, Ali Elsebaey, Mostafa Behairy and Hassan Ahmed Fouad.

## Features

**Patients**
- Sign up, log in and log out
- Filter doctors by specialty, area, gender, price, rating and experience
- Book a time, follow its status and cancel it
- Leave one review for each doctor

**Doctors**
- Send a request to join as a doctor
- See, accept and delete their appointments

**Admin**
- Approve or deny doctor requests

## Tech stack

| Area | Tools |
|---|---|
| Backend | Python 3.12, FastAPI, Pydantic |
| Database | MongoDB with Beanie and Motor |
| Authentication | JWT, bcrypt password hashing |
| Frontend | React 18, TypeScript, Vite |
| Tests and delivery | pytest, Docker Compose, GitHub Actions |

## How it works

```mermaid
flowchart LR
    B[Browser] --> W[React website]
    W -->|JSON and JWT| R[FastAPI routes]
    R --> S[Services<br/>booking, reviews, doctor approval]
    S --> M[Beanie models]
    M --> D[(MongoDB)]
```

## Project structure

```
Vezeeta-main/        Backend
  routes/            API endpoints
  services/          Business rules: booking, reviews, doctor approval, login limit
  models/            Database documents and indexes
  schemas/           Request and response validation
  core/              Security, errors and startup
  tests/             Automated tests
vezeeta-frontend/    React website
```

## Run it with Docker

1. Copy `Vezeeta-main/.env.example` to `Vezeeta-main/.env`.
2. Set `JWT_SECRET` in that file. Set `ADMIN_EMAIL` and `ADMIN_PASSWORD` too if you want an admin account.
3. Run:

```bash
docker compose up --build -d
docker compose exec api python seed_demo.py
```

The second command adds sample doctors and prints the login details. Open http://localhost:5173. The API documentation is at http://localhost:8000/docs.

## Run it without Docker

You need Python 3.12, Node.js 22 and a MongoDB server. Prepare the `.env` file as above, then:

```bash
cd Vezeeta-main
python -m venv venv
```

Activate it with `venv\Scripts\activate` on Windows, or `source venv/bin/activate` on Linux and macOS.

```bash
pip install -r requirements.txt
python seed_demo.py
uvicorn main:app --reload
```

In a second terminal:

```bash
cd vezeeta-frontend
npm ci
npm run dev
```

### Settings

| Name | Meaning |
|---|---|
| `MONGO_CONNECTION_STRING` | Address of the MongoDB server (required) |
| `MONGO_DATABASE` | Database name, `vezeeta` by default |
| `JWT_SECRET` | Long random text that signs the login tokens (required) |
| `JWT_TOKEN_EXPIRY` | Token lifetime in hours, 24 by default |
| `CORS_ORIGINS` | Websites that may call the API, separated by commas |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD` | Create the first admin account (optional) |
| `VITE_API_URL` | API address used when the website is built, `http://127.0.0.1:8000` by default |

## Main API endpoints

| Method | Endpoint | Who can use it |
|---|---|---|
| POST | `/user/register`, `/user/login` | Everyone |
| GET | `/doctor/`, `/doctor/{id}` | Everyone |
| POST | `/appointment/` | Patients |
| GET | `/appointment/by-patient` | Patients, their own only |
| GET | `/appointment/` | Doctors, their own only |
| PUT | `/appointment/{id}` | Its doctor or an admin |
| DELETE | `/appointment/{id}` | Its patient, its doctor or an admin |
| POST | `/review/setReview` | Patients |
| POST | `/request` | Patients |
| PUT | `/request/approve/{id}`, `/request/deny/{id}` | Admins |

## Technical notes

- **No double booking.** A unique index in MongoDB decides who gets a time, even when two requests arrive together. A test sends ten at once and only one succeeds.
- **Roles are set by the server.** Every new account is a patient, whatever the request says.
- **Private data stays private.** Doctor pages never include email, phone or medical history.
- **Login limit.** Five wrong passwords for one email and address block it for five minutes.
- **Logout really ends the session.** The token is blocked until it expires, then MongoDB removes it.

## Tests

The tests need a MongoDB server on port 27017 and use their own database, `vezeeta_test`.

```bash
cd Vezeeta-main
pip install -r requirements-dev.txt
pytest
```

## Screenshots

| Booking | Doctor's appointments |
|---|---|
| ![Booking](docs/screenshots/doctor.png) | ![Appointments](docs/screenshots/doctor-appointments.png) |

## Known limits

- All doctors share the same working hours.
- There is no online payment.
- Login attempts are counted in memory, so the limit works for one server process.

## License

[MIT](LICENSE)

## Author

Mohamed Ahmed, Computer Science student. [GitHub](https://github.com/Mohamed-Ahmed-SWE)

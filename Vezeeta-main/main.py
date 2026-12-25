from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import CORS_ORIGINS
from core.setup import create_admin_user, start_beanie
from routes.appointment_router import router as appointment_router
from routes.doctor_router import router as doctor_router
from routes.review_router import router as review_router
from routes.role_request_router import router as role_request_router
from routes.user_router import router as user_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await start_beanie()
    await create_admin_user()
    yield
    client.close()


app = FastAPI(
    title="Vezeeta Booking API",
    lifespan=lifespan,
    swagger_ui_parameters={"syntaxHighlight.theme": "obsidian"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "ok"}


app.include_router(user_router, prefix="/user", tags=["User"])
app.include_router(doctor_router, prefix="/doctor", tags=["Doctors"])
app.include_router(appointment_router, prefix="/appointment", tags=["Appointment"])
app.include_router(review_router, prefix="/review", tags=["Review"])
app.include_router(role_request_router, prefix="/request", tags=["Request"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)

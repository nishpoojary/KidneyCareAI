
from contextlib import asynccontextmanager
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.prediction import router as prediction_router
from app.api.ocr import router as ocr_router
from app.api.auth import router as auth_router
from app.api.history import router as history_router

from app.database.connection import Base, engine
from app.database import models
from app.core.storage import UPLOAD_DIR, GRADCAM_DIR


cors_origins = [
    origin.strip().rstrip("/")
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="KidneyCare AI",
    description="AI-Based Kidney CT Analysis and Medical Decision Support System",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.mount(
    "/uploads",
    StaticFiles(directory=str(UPLOAD_DIR)),
    name="uploads"
)

app.mount(
    "/gradcam",
    StaticFiles(directory=str(GRADCAM_DIR)),
    name="gradcam"
)


app.include_router(prediction_router)
app.include_router(ocr_router)
app.include_router(auth_router)
app.include_router(history_router)


@app.get("/")
def home():
    return {
        "message": "KidneyCare AI API is running",
        "status": "success"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}

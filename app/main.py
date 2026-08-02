from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.routers import eda

app = FastAPI(
    title="Housing EDA Dashboard",
    description="Exploratory data analysis API and interactive dashboard over the real California Housing dataset (1990 US Census, via scikit-learn).",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(eda.router)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

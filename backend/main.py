from __future__ import annotations

from typing import Optional
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

import db

TEMP_ALARM_THRESHOLD = 30.0
STATIC_DIR = Path(__file__).parent / "static"

STATIC_DIR = Path(__file__).parent.parent / "web"


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield


app = FastAPI(title="Pi5 Sensör API", lifespan=lifespan)


class ReadingIn(BaseModel):
    temperature: float = Field(..., ge=-40.0, le=85.0, description="Sıcaklık (°C)")
    humidity: float = Field(..., ge=0.0, le=100.0, description="Nem (%)")


@app.get("/api/health")
def health_check() -> dict:
    return {"status": "ok"}


@app.post("/api/readings", status_code=201)
def create_reading(data: ReadingIn) -> dict:
    is_alarm = data.temperature >= TEMP_ALARM_THRESHOLD
    row_id = db.insert_reading(
        temperature=data.temperature,
        humidity=data.humidity,
        is_alarm=is_alarm,
    )
    return {
        "id": row_id,
        "temperature": data.temperature,
        "humidity": data.humidity,
        "is_alarm": is_alarm,
    }


@app.get("/api/readings")
def get_readings(limit: int = Query(default=100, ge=1, le=2000)) -> list[dict]:
    return db.fetch_readings(limit=limit)


@app.get("/api/readings/latest")
def get_latest_reading() -> Optional[dict]:
    return db.fetch_latest()


@app.get("/api/stats")
def get_stats(hours: int = Query(default=24, ge=1, le=720)) -> dict:
    return db.fetch_stats(hours=hours)


if STATIC_DIR.exists():
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")
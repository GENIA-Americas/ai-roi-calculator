from fastapi import FastAPI

from app.config import settings
from app.db import Base, engine
from app.routers import roi

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="Builds the financial case (ROI, payback period, NPV) for a scoped AI project.",
    version="0.1.0",
)

app.include_router(roi.router)


@app.get("/health")
def health():
    return {"status": "ok"}

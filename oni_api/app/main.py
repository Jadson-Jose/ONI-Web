from fastapi import FastAPI

from app.database import Base, engine
from app.routers import faction

app = FastAPI(
    title="ONI Lore API",
    description="Halo universe structure API using FastAPI + PostgreSQL",
    version="1.0",
)

Base.metadata.create_all(bind=engine)

app.include_router(faction.router)


@app.get("/")
def root():
    return {"message": "Welcome to the ONI Lore API"}

from app.database import SessionLocal
from app.models.faction import Faction
from app.schemas.faction import FactionCreate, FactionRead
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter(prefix="/factions", tags=["Factions"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=FactionRead)
def create_faction(payload: FactionCreate, db: Session = Depends(get_db)):
    faction = Faction(**payload.dict())
    db.add(faction)
    db.commit()
    db.refresh(faction)
    return faction


@router.get("/", response_model=list[FactionRead])
def list_faction(db: Session = Depends(get_db)):
    return db.query(Faction).all()

from pydantic import BaseModel


class FactionBase(BaseModel):
    name: str
    description: str | None = None


class FactionCreate(FactionBase):
    pass


class FactionRead(FactionBase):
    id: int

    class Config:
        orm_mode = True

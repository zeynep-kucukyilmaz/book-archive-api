from pydantic import BaseModel
from typing import Optional

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    genre: Optional[str] = "Genel"

class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True
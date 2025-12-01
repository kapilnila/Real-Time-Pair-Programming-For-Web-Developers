# app/schemas.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RoomCreateResponse(BaseModel):
    roomId: str

class RoomInDB(BaseModel):
    id: str
    code: str
    updated_at: datetime

    class Config:
        orm_mode = True

class AutocompleteRequest(BaseModel):
    code: str
    cursorPosition: int
    language: str

class AutocompleteResponse(BaseModel):
    suggestion: str
    replaceStart: int
    replaceEnd: int

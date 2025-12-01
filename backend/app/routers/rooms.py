# app/routers/rooms.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import uuid4
from app.database import get_db
from app.schemas import RoomCreateResponse, RoomInDB
from app.services.room_service import create_room, get_room, get_cached_code

router = APIRouter(prefix="/rooms", tags=["rooms"])

@router.post("/", response_model=RoomCreateResponse)
async def create_room_endpoint(db: AsyncSession = Depends(get_db)):
    room_id = str(uuid4())
    await create_room(db, room_id)
    return {"roomId": room_id}

@router.get("/{room_id}", response_model=RoomInDB)
async def get_room_endpoint(room_id: str, db: AsyncSession = Depends(get_db)):
    room = await get_room(db, room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room

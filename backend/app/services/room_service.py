# app/services/room_service.py
from typing import Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.models import Room
import asyncio

# Simple in-memory cache: room_id -> code
CACHE: Dict[str, str] = {}
CACHE_LOCKS: Dict[str, asyncio.Lock] = {}

async def create_room(db: AsyncSession, room_id: str) -> Room:
    new = Room(id=room_id, code="")
    db.add(new)
    await db.commit()
    await db.refresh(new)
    CACHE[room_id] = ""
    return new

async def get_room(db: AsyncSession, room_id: str) -> Optional[Room]:
    q = await db.execute(select(Room).where(Room.id == room_id))
    result = q.scalar_one_or_none()
    if result:
        CACHE.setdefault(room_id, result.code or "")
    return result

async def save_room_code(db: AsyncSession, room_id: str, code: str):
    # persist to DB and update cache
    # use optimistic simple update
    await db.execute(update(Room).where(Room.id == room_id).values(code=code))
    await db.commit()
    CACHE[room_id] = code

def get_cached_code(room_id: str) -> str:
    return CACHE.get(room_id, "")

# app/main.py
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.ws_manager import WsManager
from app.database import engine, Base, get_db
from app.routers import rooms as rooms_router, autocomplete as autocomplete_router
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.room_service import get_cached_code, save_room_code, get_room

app = FastAPI(title="Pair Programming Prototype Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routers
app.include_router(rooms_router.router)
app.include_router(autocomplete_router.router)

ws_manager = WsManager()

@app.on_event("startup")
async def startup():
    # create tables if they do not exist (simple)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.websocket("/ws/{room_id}")
async def websocket_endpoint(websocket: WebSocket, room_id: str, db: AsyncSession = Depends(get_db)):
    await ws_manager.connect(room_id, websocket)
    try:
        # on connect, send current code state from cache or DB
        initial_code = get_cached_code(room_id)
        if initial_code == "":
            # try to load from DB if not in cache
            room = await get_room(db, room_id)
            if room:
                initial_code = room.code or ""

        await websocket.send_text(json.dumps({"type": "init", "code": initial_code}))

        while True:
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
            except Exception:
                continue

            msg_type = msg.get("type")
            if msg_type == "code_change":
                code = msg.get("code", "")
                # update cache and persist
                await save_room_code(db, room_id, code)
                # broadcast to others in room
                await ws_manager.broadcast(room_id, {"type": "code_change", "code": code}, sender=websocket)

            elif msg_type == "cursor":
                # broadcast cursor positions to others
                await ws_manager.broadcast(room_id, {"type": "cursor", "cursor": msg.get("cursor", 0)}, sender=websocket)

            else:
                # ignore unknown message types for now
                pass

    except WebSocketDisconnect:
        await ws_manager.disconnect(room_id, websocket)

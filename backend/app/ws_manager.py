# app/ws_manager.py
from typing import Dict, Set
from fastapi import WebSocket
import json
import asyncio

class WsManager:
    def __init__(self):
        # room_id -> set of websockets
        self.active: Dict[str, Set[WebSocket]] = {}
        self.locks: Dict[str, asyncio.Lock] = {}

    async def connect(self, room_id: str, websocket: WebSocket):
        await websocket.accept()
        self.active.setdefault(room_id, set()).add(websocket)
        self.locks.setdefault(room_id, asyncio.Lock())

    async def disconnect(self, room_id: str, websocket: WebSocket):
        sockets = self.active.get(room_id)
        if sockets and websocket in sockets:
            sockets.remove(websocket)
        # cleanup if empty
        if sockets and len(sockets) == 0:
            self.active.pop(room_id, None)
            self.locks.pop(room_id, None)

    async def broadcast(self, room_id: str, message: dict, sender: WebSocket | None = None):
        data = json.dumps(message)
        sockets = list(self.active.get(room_id, set()))
        for ws in sockets:
            # optionally skip sender
            if sender is not None and ws is sender:
                continue
            try:
                await ws.send_text(data)
            except Exception:
                # ignore or log; could remove closed sockets
                pass

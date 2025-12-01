Real-time Pair Programming App (FastAPI + React + WebSockets)

A full-stack real-time collaborative code editor with room-based WebSockets, mocked AI autocomplete, and persistent PostgreSQL storage.

🚀 Tech Stack
Backend

FastAPI

WebSockets

PostgreSQL

SQLAlchemy

Asyncpg

Render (Deployment)

Frontend

React + TypeScript

Redux Toolkit

Vite

WebSocket client

Vercel (Deployment)

📌 Features
🔹 Real-time Collaborative Editing

Two users in the same room see each other’s code instantly through WebSockets.

🔹 Room Creation API

POST /rooms returns a UUID-based room ID.

🔹 Persistent Code Storage

Room code saved to PostgreSQL (cloud).

🔹 AI-style Autocomplete (Mocked)

Debounced 600ms API call → returns code snippet suggestion.

🔹 In-memory + DB Hybrid Sync

Fast real-time updates + database persistence.

🔹 Clean Separation of Backend + Frontend

Frontend communicates only via REST + WebSockets.

🏛 Architecture Overview
🔸 Backend Architecture
backend/
 ├── app/
 │   ├── main.py                 # App entrypoint + WebSocket routing
 │   ├── database.py             # DB engine & session
 │   ├── models.py               # SQLAlchemy models (Room)
 │   ├── schemas.py              # Pydantic schemas
 │   ├── routers/
 │   │    ├── rooms.py           # Room creation & fetch
 │   │    └── autocomplete.py    # Mocked suggestion API
 │   ├── services/
 │   │    └── room_service.py    # Cache + DB persistence
 │   └── ws_manager.py           # WebSocket room manager
 ├── requirements.txt
 └── Dockerfile (optional)

🔸 Frontend Architecture
frontend/
 ├── src/
 │   ├── App.tsx
 │   ├── store.ts
 │   ├── features/editorSlice.ts
 │   ├── components/
 │   │      ├── RoomPage.tsx
 │   │      └── Editor.tsx
 │   └── main.tsx
 ├── package.json
 └── vite.config.ts

🔄 Data Flow
User joins room

→ frontend fetches /rooms/<id>
→ opens WebSocket ws://.../ws/<id>
→ server sends initial code state

When user types

→ frontend dispatches Redux setCode
→ sends {"type": "code_change", "code": "..."}
→ backend updates cache + DB
→ broadcasts to all clients
→ all editors update

Autocomplete

→ debounce 600ms
→ POST /autocomplete
→ show suggestion
→ user accepts → inserted + broadcast

🧪 Running Locally

Backend:

cd backend
uvicorn app.main:app --reload


Frontend:

cd frontend
npm install
npm run dev

🚀 Deployment
Backend (Render):

Start command:

uvicorn app.main:app --host 0.0.0.0 --port $PORT

Frontend (Vercel):

Build command:

npm run build


Output folder:

dist

🛠 Future Improvements

CRDT / Operational Transform for conflict-free editing

Monaco Editor integration

Cursor & selection sync

Auth + user presence

Cloud-based AI autocomplete (OpenAI)
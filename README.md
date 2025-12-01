📘 Real-time Pair Programming Prototype

A simplified real-time pair-programming application built using FastAPI, WebSockets, React, TypeScript, and Redux Toolkit.

Two users can:

Join the same room

Edit code collaboratively in real time

Receive mocked AI autocomplete suggestions

Persist code state across reloads (PostgreSQL)

🚀 Tech Stack
Backend

Python

FastAPI

WebSockets

Async SQLAlchemy

PostgreSQL

Pydantic

Frontend

React

TypeScript

Redux Toolkit

Vite

WebSockets

✨ Features
✔ Real-Time Collaborative Editor

Live code sync between two browsers using WebSockets.

✔ Room Creation

Simple POST /rooms endpoint generates a unique roomId.

✔ Join via URL

Example:

http://localhost:5173/room/<roomId>

✔ Mocked AI Autocomplete

Debounced 600ms after typing → calls:

POST /autocomplete


Returns a suggestion to insert.

✔ Persistent Code Storage

Room's code is saved to PostgreSQL.

🏗 Backend Folder Structure
backend/
 ├── app/
 │   ├── main.py
 │   ├── database.py
 │   ├── models.py
 │   ├── schemas.py
 │   ├── ws_manager.py
 │   ├── routers/
 │   │   ├── rooms.py
 │   │   └── autocomplete.py
 │   └── services/
 │       └── room_service.py
 ├── requirements.txt
 └── .env

🎨 Frontend Structure
frontend/
 ├── src/
 │   ├── App.tsx
 │   ├── store.ts
 │   ├── main.tsx
 │   ├── features/
 │   │   └── editorSlice.ts
 │   └── components/
 │       ├── RoomPage.tsx
 │       └── Editor.tsx
 └── package.json

🧪 How to Run Locally
1️⃣ Backend
cd backend
source venv/Scripts/activate   # Activate virtualenv
uvicorn app.main:app --reload


Your backend opens at:

http://127.0.0.1:8000


Swagger Docs:

http://127.0.0.1:8000/docs

2️⃣ Frontend
cd frontend
npm install
npm run dev


App runs at:

http://localhost:5173

🧭 Testing Steps
🟦 1. Create a Room
POST /rooms


Copy roomId.

🟩 2. Open room in browser
http://localhost:5173/room/<roomId>

🟧 3. Open same URL in two tabs

Typing in tab 1 appears in tab 2 → real-time sync works.

🟪 4. Test Autocomplete

Type:

def 


Wait 600ms → suggestion appears.

⚙ Improvements (If More Time Was Given)

Replace textarea with Monaco Editor (VS Code)

Multi-user cursor position sync

CRDT/OT-based conflict resolution

Persistent user sessions

Cloud deployment + HTTPS WebSockets

Syntax highlighting

Real AI autocompletion (OpenAI API)

📌 Limitations

No authentication

Basic diffing (last-write-wins)

No rate limiting

Editor is plain text (textarea)

🎥 Demo Flow (for evaluator)

Create a room through /rooms endpoint

Open the URL in two browser tabs

Type in one tab → shows in other

Test autocomplete popup

Reload page → previous code persists
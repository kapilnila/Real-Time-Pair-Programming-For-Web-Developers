// src/components/RoomPage.tsx
import { useEffect } from "react";
import { useParams } from "react-router-dom";
import axios from "axios";
import { useDispatch, useSelector } from "react-redux";

import { setCode, setRoomId, setWebSocket } from "../features/editorSlice";
import Editor from "./Editor";

const BACKEND_URL = "http://127.0.0.1:8000";

export default function RoomPage() {
  const { roomId } = useParams<{ roomId: string }>();
  const dispatch: any = useDispatch();
  const ws = useSelector((state: any) => state.editor.ws);

  useEffect(() => {
    if (!roomId) return;

    dispatch(setRoomId(roomId));

    // Fetch initial code
    axios
      .get(`${BACKEND_URL}/rooms/${roomId}`)
      .then((res) => {
        dispatch(setCode(res.data.code || ""));
      })
      .catch((err) => {
        console.warn("Could not fetch room:", err?.message || err);
      });

    // Open WebSocket
    const socket = new WebSocket(`ws://127.0.0.1:8000/ws/${roomId}`);

    socket.onopen = () => {
      console.log("WS Connected");
      dispatch(setWebSocket(socket));
    };

    socket.onmessage = (event) => {
      try {
        const msg = JSON.parse(event.data);
        if (msg.type === "init") {
          dispatch(setCode(msg.code || ""));
        } else if (msg.type === "code_change") {
          dispatch(setCode(msg.code || ""));
        }
      } catch (e) {
        console.warn("WS parse error", e);
      }
    };

    socket.onerror = (e) => {
      console.warn("WebSocket error", e);
    };

    return () => {
      try {
        socket.close();
      } catch {}
    };
  }, [roomId, dispatch]);

  return (
    <div style={{ width: "100%", padding: "20px" }}>
      <h2>Room: {roomId}</h2>
      <Editor />
    </div>
  );
}

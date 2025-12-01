// src/features/editorSlice.ts
import { createSlice } from "@reduxjs/toolkit";

interface EditorState {
  code: string;
  suggestion: string;
  ws: any; // use `any` to avoid strict WebSocket typing issues
  roomId: string | null;
}

const initialState: EditorState = {
  code: "",
  suggestion: "",
  ws: null,
  roomId: null,
};

const editorSlice = createSlice({
  name: "editor",
  initialState,
  reducers: {
    setCode(state, action: { payload: string }) {
      state.code = action.payload;
    },
    setSuggestion(state, action: { payload: string }) {
      state.suggestion = action.payload;
    },
    setRoomId(state, action: { payload: string }) {
      state.roomId = action.payload;
    },
    setWebSocket(state, action: { payload: any }) {
      state.ws = action.payload;
    },
  },
});

export const { setCode, setSuggestion, setRoomId, setWebSocket } =
  editorSlice.actions;

export default editorSlice.reducer;

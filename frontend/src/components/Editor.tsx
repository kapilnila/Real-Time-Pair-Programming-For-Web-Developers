// src/components/Editor.tsx
import type { ChangeEvent } from "react";
import { useDispatch, useSelector } from "react-redux";
import axios from "axios";
import { setCode, setSuggestion } from "../features/editorSlice";
import { useEffect, useRef, useState } from "react";

const BACKEND_URL = "http://127.0.0.1:8000";

export default function Editor() {
  const dispatch: any = useDispatch();
  const code = useSelector((state: any) => state.editor.code || "");
  const suggestion = useSelector((state: any) => state.editor.suggestion || "");
  const ws = useSelector((state: any) => state.editor.ws);
  const [typingTimeout, setTypingTimeout] = useState<any>(null);

  const handleChange = (e: ChangeEvent<HTMLTextAreaElement>) => {
    const newCode = e.target.value;
    dispatch(setCode(newCode));

    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ type: "code_change", code: newCode }));
    }

    if (typingTimeout) clearTimeout(typingTimeout);
    const t = setTimeout(() => {
      axios
        .post(`${BACKEND_URL}/autocomplete`, {
          code: newCode,
          cursorPosition: newCode.length,
          language: "python",
        })
        .then((res) => dispatch(setSuggestion(res.data.suggestion || "")))
        .catch(() => dispatch(setSuggestion("")));
    }, 600);
    setTypingTimeout(t);
  };

  const applySuggestion = () => {
    const newCode = code + suggestion;
    dispatch(setCode(newCode));
    dispatch(setSuggestion(""));

    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ type: "code_change", code: newCode }));
    }
  };

  const textareaRef = useRef<HTMLTextAreaElement | null>(null);
  useEffect(() => {
    const el = textareaRef.current;
    if (!el) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Tab" && suggestion) {
        e.preventDefault();
        applySuggestion();
      }
    };
    el.addEventListener("keydown", onKeyDown);
    return () => el.removeEventListener("keydown", onKeyDown);
  }, [suggestion, code]);

  return (
    <div style={{ width: "100%" }}>
      <textarea
        ref={textareaRef}
        value={code}
        onChange={handleChange}
        style={{
          width: "100%",
          height: "300px",
          fontSize: "16px",
          fontFamily: "monospace",
          padding: "10px",
        }}
      />

      {suggestion && (
        <div
          style={{
            marginTop: "10px",
            padding: "10px",
            background: "#eaf2ff",
            borderLeft: "4px solid #6699ff",
          }}
        >
          <strong>Suggestion:</strong> {suggestion}
          <br />
          <button onClick={applySuggestion} style={{ marginTop: "10px" }}>
            Apply Suggestion
          </button>
        </div>
      )}
    </div>
  );
}

import { BrowserRouter, Routes, Route } from "react-router-dom";
import RoomPage from "./components/RoomPage";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/room/:roomId" element={<RoomPage />} />
        <Route path="/" element={<h2>Create or join a room from backend</h2>} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;

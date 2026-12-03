import LoginPanel from "./components/Login/Login";
import { Routes, Route } from "react-router-dom";
import Dealers from "./components/Dealers/Dealers";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Dealers />} />
      <Route path="/login" element={<LoginPanel />} />
    </Routes>
  );
}
export default App;
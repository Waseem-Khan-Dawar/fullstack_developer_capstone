<<<<<<< HEAD

import LoginPanel from "./components/Login/Login";
=======
import LoginPanel from "./components/Login/Login";
import Register from "./components/Register/Register";
>>>>>>> b67225e (Implement user registration and update deployment configuration)
import Dealers from "./components/Dealers/Dealers";
import Dealer from "./components/Dealers/Dealer";
import PostReview from "./components/Dealers/PostReview";
import { Routes, Route } from "react-router-dom";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Dealers />} />
      <Route path="/login" element={<LoginPanel />} />
<<<<<<< HEAD
=======
      <Route path="/register" element={<Register />} />
>>>>>>> b67225e (Implement user registration and update deployment configuration)
      <Route path="/dealer/:id" element={<Dealer />} />
      <Route path="/postreview/:id" element={<PostReview />} />
    </Routes>
  );
}

export default App;


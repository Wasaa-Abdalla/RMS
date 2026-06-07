import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import { Toaster } from "react-hot-toast";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import Login from "./pages/Login";
import Register from "./pages/Register";
import RegisterAdmin from "./pages/RegisterAdmin";
import { AuthProvider } from "./context/AuthContext";
import { UserProvider } from "./context/UserContext";
import { ClientProvider } from "./context/ClientContext";
import ViewUsers from "./pages/ViewUsers";
import ViewClients from "./pages/ViewClients";
import ViewOneUser from "./pages/ViewOneUser";
import AddUser from "./pages/AddUser";


function App() {
  return (
    <Router>
      <AuthProvider>
        <UserProvider>
          <ClientProvider>
        <Navbar />
        <div className="p-1">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/login" element={<Login />} />
            <Route path="/view-users" element={<ViewUsers />} />
            <Route path="/view-clients" element={<ViewClients />} />
            <Route path="/view-user/:id" element={<ViewOneUser />} />
            <Route path="/add-user" element={<AddUser />} />
            <Route path="/register" element={<Register />} />
            <Route path="/registerAdmin" element={<RegisterAdmin />} />  
          </Routes>
        </div>
        <Toaster position="top-right" reverseOrder={false} />
        </ClientProvider>
        </UserProvider>
        </AuthProvider>
    </Router>
  );
}

export default App;

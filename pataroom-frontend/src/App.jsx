import HomePage from "./pages/HomePage";
import ListingDetailsPage from "./pages/ListingDetailsPage";
import RegisterPage from "./pages/RegisterPage";
import { Route, Routes } from "react-router-dom";
import ProtectedRoute from "./routes/ProtectedRoutes";
import LoginPage from "./pages/LoginPage";
import DashboardPage from "./pages/DashboardPage";
import RoleProtectedRoute from "./routes/RoleProtectedRoute";
import EditListingPage from "./pages/EditListingPage";
import MyBookingsPage from "./pages/MyBookingsPage";
import CreateListingPage from "./pages/CreateListingPage";
import ProfilePage from "./pages/ProfilePage";

function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="/dashboard" element={<RoleProtectedRoute allowedRole={["landlord"]}><DashboardPage /></RoleProtectedRoute>} />
      <Route path="/listings/:id" element={<RoleProtectedRoute allowedRole={["landlord"]}><ListingDetailsPage /></RoleProtectedRoute>} />
      <Route path="/listings/:id/edit" element={<RoleProtectedRoute allowedRole={["landlord"]}><EditListingPage /></RoleProtectedRoute>} />
      <Route path="/bookings" element={<RoleProtectedRoute allowedRole={["tenant"]}><MyBookingsPage /></RoleProtectedRoute>} />
      <Route path="/create-listing" element={<RoleProtectedRoute allowedRole={["landlord"]}><CreateListingPage /></RoleProtectedRoute>} />
      <Route path="/profile" element={<ProtectedRoute><ProfilePage /></ProtectedRoute>} />
    </Routes>
  );
}


export default App;
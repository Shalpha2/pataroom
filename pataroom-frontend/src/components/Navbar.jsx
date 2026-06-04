import { Link, useNavigate } from "react-router-dom";
import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";

function Navbar() {
  const navigate = useNavigate();
  const { user, logout } = useContext(AuthContext);

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <nav className="bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">

        <Link
          to="/"
          className="text-2xl font-bold text-blue-600"
        >
          PataRoom
        </Link>

        <div className="flex items-center gap-4">

          <Link to="/">
            Home
          </Link>

          {!user && (
            <>
              <Link to="/login">
                Login
              </Link>

              <Link
                to="/register"
                className="bg-blue-600 text-white px-4 py-2 rounded"
              >
                Register
              </Link>
            </>
          )}

          {user?.role === "tenant" && (
            <>
              <Link to="/my-bookings">
                My Bookings
              </Link>

              <Link to="/profile">
                Profile
              </Link>
            </>
          )}

          {user?.role === "landlord" && (
            <>
              <Link to="/dashboard">
                Dashboard
              </Link>

              <Link to="/create-listing">
                Create Listing
              </Link>

              <Link to="/profile">
                Profile
              </Link>
            </>
          )}

          {user && (
            <button
              onClick={handleLogout}
              className="bg-red-500 text-white px-4 py-2 rounded"
            >
              Logout
            </button>
          )}

        </div>
      </div>
    </nav>
  );
}

export default Navbar;
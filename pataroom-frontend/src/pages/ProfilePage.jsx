import { useEffect, useState, useContext } from "react";

import Navbar from "../components/Navbar";
import API from "../api/axios";
import { AuthContext } from "../context/AuthContext";

function ProfilePage() {
  const { user, logout, login } = useContext(AuthContext);

  const [formData, setFormData] = useState({
    name: "",
    email: "",
    phone_number: "",
  });

  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  async function fetchProfile() {
    try {
      const response = await API.get("/auth/me");

      setFormData({
        name: response.data.name,
        email: response.data.email,
        phone_number: response.data.phone_number || "",
      });

    } catch (error) {
      console.error("Profile fetch error:", error);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchProfile();
  }, []);

  function handleChange(e) {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  }

  async function handleUpdate(e) {
    e.preventDefault();

    try {
      setSaving(true);

      const response = await API.patch(
        "/auth/profile",
        formData
      );

      // update context user
      login(response.data.user, localStorage.getItem("token"));

      alert("Profile updated successfully");

    } catch (error) {
      console.error("Update error:", error);
      alert("Failed to update profile");
    } finally {
      setSaving(false);
    }
  }

  if (loading) {
    return (
      <>
        <Navbar />
        <div className="text-center py-10">
          Loading profile...
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar />

      <div className="max-w-2xl mx-auto p-6">

        <h1 className="text-3xl font-bold mb-6">
          My Profile
        </h1>

        <div className="bg-white p-6 rounded-xl shadow">

          {/* ROLE BADGE */}
          <p className="mb-4">
            Role:{" "}
            <span className="font-bold text-blue-600">
              {user?.role}
            </span>
          </p>

          {/* FORM */}
          <form onSubmit={handleUpdate}>

            <input
              type="text"
              name="name"
              placeholder="Name"
              value={formData.name}
              onChange={handleChange}
              className="w-full border p-3 rounded-lg mb-4"
            />

            <input
              type="email"
              name="email"
              placeholder="Email"
              value={formData.email}
              disabled
              className="w-full border p-3 rounded-lg mb-4 bg-gray-100"
            />

            <input
              type="text"
              name="phone_number"
              placeholder="Phone Number"
              value={formData.phone_number}
              onChange={handleChange}
              className="w-full border p-3 rounded-lg mb-6"
            />

            <button
              type="submit"
              disabled={saving}
              className="w-full bg-blue-600 text-white py-3 rounded-lg"
            >
              {saving ? "Saving..." : "Update Profile"}
            </button>

          </form>

          {/* LOGOUT */}
          <button
            onClick={logout}
            className="w-full mt-4 bg-red-600 text-white py-3 rounded-lg"
          >
            Logout
          </button>

        </div>

      </div>
    </>
  );
}

export default ProfilePage;
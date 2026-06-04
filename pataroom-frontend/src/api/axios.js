import axios from "axios";

// Base API instance
const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:5000/api",
  withCredentials: true, // 🔥 required for cookies
  headers: {
    "Content-Type": "application/json",
  },
});

// 🚨 Global response handler (optional but useful)
API.interceptors.response.use(
  (response) => response,
  (error) => {
    // Handle unauthorized access (expired session / no cookie)
    if (error.response?.status === 401) {
      // No localStorage cleanup needed anymore

      // Redirect to login
      window.location.href = "/login";
    }

    return Promise.reject(error);
  }
);

export default API;
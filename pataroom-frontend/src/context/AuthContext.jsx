import { createContext, useEffect, useState } from "react";
import API from "../api/axios";

export const AuthContext = createContext();

function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // 🔄 Check if user is logged in (cookie-based)
  useEffect(() => {
    async function checkAuth() {
      try {
        const res = await API.get("/auth/me", {
          withCredentials: true,
        });

        setUser(res.data.user);
      } catch (error) {
        setUser(null);
      } finally {
        setLoading(false);
      }
    }

    checkAuth();
  }, []);

  // 🔐 LOGIN
  async function login(credentials) {
    try {
      const res = await API.post(
        "/auth/login",
        credentials,
        {
          withCredentials: true,
        }
      );

      setUser(res.data.user);
      return res.data.user;
    } catch (error) {
      throw error.response?.data?.message || "Login failed";
    }
  }

  // 🚪 LOGOUT
  async function logout() {
    try {
      await API.post("/auth/logout", {}, {
        withCredentials: true,
      });
    } catch (error) {
      console.error("Logout error:", error);
    } finally {
      setUser(null);
    }
  }

  const isAuthenticated = !!user;

  return (
    <AuthContext.Provider
      value={{
        user,
        setUser,
        login,
        logout,
        loading,
        isAuthenticated,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export default AuthProvider;
// src/contexts/AuthContext.jsx
"use client";

import { createContext, useContext, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { fetchCurrentUser } from "@/app/lib/api/authApi";

// Create Context
const AuthContext = createContext(undefined);

// AuthProvider Component
export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  // First useEffect: Check localStorage on mount (runs once)
  useEffect(() => {
    const storedToken = localStorage.getItem("token");

    if (storedToken) {
      // Token found - restore to state
      setToken(storedToken);
      // This will trigger the second useEffect below
    } else {
      // No token found
      setLoading(false);
    }
  }, []);

  // Second useEffect: Fetch user whenever token changes
  useEffect(() => {
    if (token) {
      // Token exists - fetch user from backend
      fetchCurrentUser(token)
        .then((userData) => {
          setUser(userData);
          setLoading(false);
        })
        .catch((error) => {
          // Token invalid/expired - clear it
          console.error("Failed to fetch user:", error);
          localStorage.removeItem("token");
          setToken(null);
          setUser(null);
          setLoading(false);
        });
    } else {
      // No token - clear user
      setUser(null);
      setLoading(false);
    }
  }, [token]); // Runs whenever token changes

  // Login function (just stores token - useEffect handles the rest)
  const login = (data) => {
    setToken(data.access_token);
    localStorage.setItem("token", data.access_token);

    // If user data provided (from signup), store it temporarily
    // The second useEffect will fetch fresh data anyway
    if (data.user) {
      setUser(data.user);
    }
  };

  // Logout function
  const logout = () => {
    setToken(null);
    setUser(null);
    localStorage.removeItem("token");
    router.push("/login");
  };

  // Computed value
  const isAuthenticated = !!token;

  return (
    <AuthContext.Provider
      value={{
        user,
        token,
        isAuthenticated,
        loading,
        login,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook to use AuthContext
export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error("useAuth must be used within AuthProvider");
  }
  return context;
}

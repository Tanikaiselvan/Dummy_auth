// src/app/(protected)/layout.jsx
"use client";

import ProtectedRoute from "@/app/components/ProtectedRoute";

export default function ProtectedLayout({ children }) {
  return <ProtectedRoute>{children}</ProtectedRoute>;
}

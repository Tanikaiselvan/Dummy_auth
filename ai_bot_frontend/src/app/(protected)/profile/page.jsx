// src/app/(protected)/profile/page.jsx
"use client";

import { useAuth } from "@/app/contexts/AuthContext";
import { useRouter } from "next/navigation";

export default function ProfilePage() {
  const { user, logout } = useAuth();
  const router = useRouter();

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navbar */}
      <nav className="bg-white shadow-sm">
        <div className="mx-auto max-w-7xl px-4 py-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              {/* Back Button */}
              <button
                onClick={() => router.push("/dashboard")}
                className="flex items-center gap-2 text-gray-600 transition-colors hover:text-gray-900"
              >
                <svg
                  className="h-5 w-5"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M15 19l-7-7 7-7"
                  />
                </svg>
                <span className="text-sm font-medium">Back to Dashboard</span>
              </button>
            </div>

            <h1 className="text-2xl font-bold text-gray-900">Profile</h1>

            {/* Logout Button */}
            <button
              onClick={logout}
              className="rounded-md bg-red-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2"
            >
              Logout
            </button>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="mx-auto max-w-3xl px-4 py-8 sm:px-6 lg:px-8">
        <div className="overflow-hidden rounded-lg bg-white shadow">
          {/* Profile Header */}
          <div className="bg-linear-to-r from-blue-600 to-blue-700 px-6 py-8 text-center">
            {/* Large Profile Icon */}
            <div className="mx-auto mb-4 flex h-24 w-24 items-center justify-center rounded-full bg-white text-4xl font-bold text-blue-600">
              {user?.username?.charAt(0).toUpperCase() || "U"}
            </div>
            <h2 className="text-2xl font-bold text-white">{user?.username}</h2>
            <p className="mt-1 text-blue-100">{user?.email}</p>
          </div>

          {/* Profile Details */}
          <div className="px-6 py-6">
            <h3 className="mb-4 text-lg font-semibold text-gray-900">
              Account Information
            </h3>

            <div className="space-y-4">
              {/* User ID */}
              <div className="flex items-center justify-between border-b border-gray-200 pb-3">
                <span className="text-sm font-medium text-gray-600">
                  User ID
                </span>
                <span className="text-sm text-gray-900">{user?.id}</span>
              </div>

              {/* Username */}
              <div className="flex items-center justify-between border-b border-gray-200 pb-3">
                <span className="text-sm font-medium text-gray-600">
                  Username
                </span>
                <span className="text-sm text-gray-900">{user?.username}</span>
              </div>

              {/* Email */}
              <div className="flex items-center justify-between border-b border-gray-200 pb-3">
                <span className="text-sm font-medium text-gray-600">Email</span>
                <span className="text-sm text-gray-900">{user?.email}</span>
              </div>

              {/* Account Status */}
              <div className="flex items-center justify-between border-b border-gray-200 pb-3">
                <span className="text-sm font-medium text-gray-600">
                  Account Status
                </span>
                <span
                  className={`inline-flex rounded-full px-3 py-1 text-xs font-semibold ${
                    user?.is_active
                      ? "bg-green-100 text-green-800"
                      : "bg-red-100 text-red-800"
                  }`}
                >
                  {user?.is_active ? "Active" : "Inactive"}
                </span>
              </div>

              {/* Created At */}
              <div className="flex items-center justify-between border-b border-gray-200 pb-3">
                <span className="text-sm font-medium text-gray-600">
                  Member Since
                </span>
                <span className="text-sm text-gray-900">
                  {user?.created_at
                    ? new Date(user.created_at).toLocaleDateString("en-US", {
                        year: "numeric",
                        month: "long",
                        day: "numeric",
                      })
                    : "N/A"}
                </span>
              </div>

              {/* Updated At */}
              <div className="flex items-center justify-between pb-3">
                <span className="text-sm font-medium text-gray-600">
                  Last Updated
                </span>
                <span className="text-sm text-gray-900">
                  {user?.updated_at
                    ? new Date(user.updated_at).toLocaleDateString("en-US", {
                        year: "numeric",
                        month: "long",
                        day: "numeric",
                      })
                    : "N/A"}
                </span>
              </div>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="bg-gray-50 px-6 py-4">
            <div className="flex flex-col gap-3 sm:flex-row sm:justify-between">
              <button
                onClick={() => router.push("/dashboard")}
                className="rounded-md border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 transition-colors hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
              >
                Back to Dashboard
              </button>

              <button
                className="rounded-md bg-gray-300 px-4 py-2 text-sm font-medium text-gray-500 cursor-not-allowed"
                disabled
              >
                Edit Profile (Coming Soon)
              </button>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

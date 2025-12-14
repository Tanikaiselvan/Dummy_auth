// src/app/(protected)/dashboard/page.jsx
"use client";

import { useAuth } from "@/app/contexts/AuthContext";
import { useRouter } from "next/navigation";

export default function DashboardPage() {
  const { user, logout } = useAuth();
  const router = useRouter();

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navbar */}
      <nav className="bg-white shadow-sm">
        <div className="mx-auto max-w-7xl px-4 py-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>

            <div className="flex items-center gap-4">
              {/* Profile Icon with Username */}
              <button
                onClick={() => router.push("/profile")}
                className="flex items-center gap-2 rounded-lg bg-gray-100 px-4 py-2 transition-colors hover:bg-gray-200"
              >
                {/* Profile Icon Circle */}
                <div className="flex h-8 w-8 items-center justify-center rounded-full bg-blue-600 text-sm font-semibold text-white">
                  {user?.username?.charAt(0).toUpperCase() || "U"}
                </div>
                {/* Username */}
                <span className="text-sm font-medium text-gray-700">
                  {user?.username || "User"}
                </span>
              </button>

              {/* Logout Button */}
              <button
                onClick={logout}
                className="rounded-md bg-red-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
        <div className="rounded-lg bg-white p-6 shadow">
          <h2 className="mb-4 text-xl font-semibold text-gray-800">
            Welcome back, {user?.username}!
          </h2>

          <div className="space-y-2 text-gray-600">
            <p>
              <span className="font-medium">Email:</span> {user?.email}
            </p>
            <p>
              <span className="font-medium">User ID:</span> {user?.id}
            </p>
            <p>
              <span className="font-medium">Account Status:</span>{" "}
              <span
                className={user?.is_active ? "text-green-600" : "text-red-600"}
              >
                {user?.is_active ? "Active" : "Inactive"}
              </span>
            </p>
          </div>
        </div>

        {/* Placeholder for Future Features */}
        <div className="mt-6 rounded-lg bg-white p-6 shadow">
          <h3 className="mb-4 text-lg font-semibold text-gray-800">
            Quick Actions
          </h3>
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
            <button
              onClick={() => router.push("/profile")}
              className="rounded-lg border-2 border-gray-200 p-4 text-left transition-colors hover:border-blue-500 hover:bg-blue-50"
            >
              <div className="text-lg font-semibold text-gray-900">Profile</div>
              <div className="text-sm text-gray-600">
                View and edit your profile
              </div>
            </button>

            <div className="rounded-lg border-2 border-gray-200 p-4 text-left opacity-50">
              <div className="text-lg font-semibold text-gray-900">
                Settings
              </div>
              <div className="text-sm text-gray-600">Coming soon...</div>
            </div>

            <div className="rounded-lg border-2 border-gray-200 p-4 text-left opacity-50">
              <div className="text-lg font-semibold text-gray-900">
                AI Tools
              </div>
              <div className="text-sm text-gray-600">Coming soon...</div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

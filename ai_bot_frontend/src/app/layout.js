// src/app/layout.js

import { AuthProvider } from "@/app/contexts/AuthContext";
import { GoogleOAuthProvider } from "@react-oauth/google"; // ← ADD THIS
import "./globals.css";

export const metadata = {
  title: "Auth Learning App",
  description: "Learning authentication flow with Next.js and FastAPI",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="antialiased">
        <GoogleOAuthProvider
          clientId={process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID}
        >
          <AuthProvider>{children}</AuthProvider>
        </GoogleOAuthProvider>
      </body>
    </html>
  );
}

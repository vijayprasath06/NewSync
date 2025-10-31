// Root layout for NEWSYNC
import "../styles/globals.css";
import React from "react";

export const metadata = {
  title: "NEWSYNC",
  description: "Laptop-friendly news aggregator",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <header className="border-b">
          <nav className="max-w-5xl mx-auto p-4 flex gap-4">
            <a href="/" className="font-semibold">Home</a>
            <a href="/student">Student</a>
          </nav>
        </header>
        {children}
      </body>
    </html>
  );
}

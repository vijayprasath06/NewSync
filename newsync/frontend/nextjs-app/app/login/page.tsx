"use client";
import React, { useState } from "react";
import { supabase } from "../../lib/supabaseClient";

export default function LoginPage(){
  const [email, setEmail] = useState("");
  const [status, setStatus] = useState<string>("");
  const signInGoogle = async () => {
    const { error } = await supabase.auth.signInWithOAuth({ provider: "google" });
    if (error) setStatus(error.message);
  };
  const signInEmail = async () => {
    const { error } = await supabase.auth.signInWithOtp({ email });
    if (error) setStatus(error.message); else setStatus("Check your email for a magic link.");
  };
  return (
    <main className="max-w-md mx-auto p-6 space-y-4">
      <h1 className="text-xl font-semibold">Login</h1>
      <button onClick={signInGoogle} className="w-full bg-red-600 text-white rounded px-4 py-2">Continue with Google</button>
      <div className="text-center text-sm text-gray-500">or</div>
      <input value={email} onChange={e=>setEmail(e.target.value)} placeholder="email@example.com" className="w-full border rounded px-3 py-2" />
      <button onClick={signInEmail} className="w-full bg-blue-600 text-white rounded px-4 py-2">Send magic link</button>
      {status && <div className="text-sm text-gray-600">{status}</div>}
    </main>
  );
}

// Simple fetch wrappers for backend API
const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

// Public genres (can override via NEXT_PUBLIC_GENRES=all,tech,...)
export const GENRES =
  (process.env.NEXT_PUBLIC_GENRES
    ?.split(",")
    .map((s) => s.trim())
    .filter(Boolean)) ||
  ["all", "tech", "business", "sports", "politics", "entertainment", "science"];

async function fetchJson(input: string | URL, init?: RequestInit) {
  const res = await fetch(input.toString(), {
    ...(init || {}),
    headers: { "content-type": "application/json", ...(init?.headers || {}) },
  });
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(`Request failed ${res.status}: ${text}`);
  }
  return res.json();
}

export async function getArticles({ genre = "tech", page = 1, per_page = 20 }: { genre?: string; page?: number; per_page?: number }) {
  const url = new URL("/api/articles", API_BASE);
  url.searchParams.set("genre", genre);
  url.searchParams.set("page", String(page));
  url.searchParams.set("per_page", String(per_page));
  return fetchJson(url);
}

export async function getTrending(genre: string | unknown = "all", limit = 10) {
  const g = typeof genre === "string" ? genre : Array.isArray(genre) ? String(genre[0]) : "all";
  const url = new URL("/api/trending", API_BASE);
  url.searchParams.set("genre", g);
  url.searchParams.set("limit", String(limit));
  return fetchJson(url);
}

export async function getStudentFeed(limit = 10) {
  const url = new URL("/api/student-feed", API_BASE);
  url.searchParams.set("limit", String(limit));
  return fetchJson(url);
}

export async function trackClick(id: string) {
  try {
    await fetch(new URL(`/api/articles/${id}/click`, API_BASE).toString(), { method: "POST" });
  } catch {
    // ignore
  }
}

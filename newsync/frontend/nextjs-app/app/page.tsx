"use client";

import { useEffect, useState } from "react";
import { GENRES, getTrending, getArticles } from "../lib/api";
import GenreFilters from "../components/GenreFilters";
import NewsCard from "../components/NewsCard";

export default function HomePage() {
  const [genre, setGenre] = useState<string>("all");
  const [trending, setTrending] = useState<any[]>([]);
  const [latest, setLatest] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    const g = genre === "all" ? "all" : genre;
    const latestGenre = genre === "all" ? "tech" : genre; // pick a concrete genre for latest
    Promise.all([
      getTrending(g, 10).catch((e) => ({ items: [], _err: e })),
      getArticles({ genre: latestGenre, page: 1, per_page: 12 }).catch((e) => ({ items: [], _err: e })),
    ])
      .then(([t, a]) => {
        setTrending(Array.isArray(t?.items) ? t.items : []);
        setLatest(Array.isArray(a?.items) ? a.items : []);
        const err = (t as any)?._err || (a as any)?._err;
        setError(err ? String(err?.message || err) : null);
      })
      .finally(() => setLoading(false));
  }, [genre]);

  return (
    <main className="max-w-5xl mx-auto p-4 space-y-6">
      <h1 className="text-2xl font-bold">Newsync</h1>
      <GenreFilters genres={GENRES} current={genre} onChange={(g) => setGenre(g)} />

      <section className="space-y-3">
        <h2 className="text-xl font-semibold">Trending</h2>
        {loading && trending.length === 0 ? <p>Loading…</p> : null}
        {error ? <p className="text-red-600">Error: {error}</p> : null}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {trending.map((article) => (
            <NewsCard key={article.id} article={article} />
          ))}
        </div>
      </section>

      <section className="space-y-3">
        <h2 className="text-xl font-semibold">Latest in {genre === "all" ? "tech" : genre}</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {latest.map((article) => (
            <NewsCard key={article.id} article={article} />
          ))}
        </div>
      </section>
    </main>
  );
}

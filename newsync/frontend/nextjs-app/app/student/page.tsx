"use client";

import { useEffect, useState } from "react";
import { getStudentFeed } from "../../lib/api";
import NewsCard from "../../components/NewsCard";

export default function StudentPage() {
  const [items, setItems] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    getStudentFeed(12)
      .then((d) => setItems(Array.isArray(d?.items) ? d.items : []))
      .catch((e) => setError(String(e?.message || e)));
  }, []);

  return (
    <main className="max-w-5xl mx-auto p-4 space-y-4">
      <h1 className="text-2xl font-bold">Student Feed</h1>
      {error && <p className="text-red-600">Error: {error}</p>}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {items.map((a) => <NewsCard key={a.id} article={a} />)}
      </div>
    </main>
  );
}

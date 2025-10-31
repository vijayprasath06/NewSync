"use client";
import React, { useEffect, useState } from "react";
import { API_BASE } from "../../../lib/api";
import { useParams } from "next/navigation";

export default function ArticleDetail() {
  const params = useParams() as { id: string };
  const [article, setArticle] = useState<any | null>(null);
  useEffect(() => {
    if (!params?.id) return;
    fetch(`${API_BASE}/api/articles/${params.id}`).then((r) => r.json()).then(setArticle);
  }, [params?.id]);
  if (!article) return <div className="p-4">Loading…</div>;
  return (
    <main className="max-w-3xl mx-auto p-4 space-y-4">
      <h1 className="text-2xl font-bold">{article.title}</h1>
      <ul className="list-disc pl-5 space-y-1">
        {(article.bullets || []).map((b: string, i: number) => <li key={i}>{b}</li>)}
      </ul>
      <a className="text-blue-600 hover:underline" href={article.url} target="_blank" rel="noreferrer">Read original →</a>
    </main>
  );
}

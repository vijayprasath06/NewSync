"use client";

import { useState } from "react";
import { trackClick } from "../lib/api";

type Article = {
  id: string;
  title: string;
  url: string;
  bullets?: string[];
  source?: string | null;
  published_at?: string | Date;
  meta?: { image_url?: string | null } | null;
};

export default function NewsCard({ article }: { article: Article }) {
  const [showAll, setShowAll] = useState(false);
  const bullets = Array.isArray(article.bullets) ? article.bullets : [];
  const shown = showAll ? bullets.slice(0, 6) : bullets.slice(0, 3);

  const onOpen = async () => { try { await trackClick(article.id); } catch {} };
  const published = article.published_at ? new Date(article.published_at as any).toLocaleString() : "";

  const copySummary = async () => {
    try {
      const text = `• ${bullets.slice(0, 6).join("\n• ")}`;
      await navigator.clipboard.writeText(text);
    } catch {}
  };

  return (
    <article className="bg-white rounded-lg border shadow-sm hover:shadow transition p-3 flex flex-col gap-2">
      {article.meta?.image_url ? (
        <img
          src={article.meta.image_url}
          alt=""
          className="w-full h-40 object-cover rounded"
          loading="lazy"
        />
      ) : null}

      <a
        href={article.url}
        target="_blank"
        rel="noreferrer"
        onClick={onOpen}
        className="font-semibold text-base hover:underline"
      >
        {article.title}
      </a>

      {shown.length > 0 && (
        <ul className="list-disc pl-5 text-sm text-gray-700 space-y-1">
          {shown.map((b, i) => <li key={i}>{b}</li>)}
        </ul>
      )}

      <div className="mt-auto flex items-center justify-between text-xs text-gray-500">
        <span>{article.source || ""}</span>
        <span>{published}</span>
      </div>

      {bullets.length > 0 && (
        <div className="flex gap-2">
          <button
            type="button"
            className="text-xs px-2 py-1 rounded border hover:bg-gray-50"
            onClick={() => setShowAll((v) => !v)}
          >
            {showAll ? "Show less" : "Show summary"}
          </button>
          <button
            type="button"
            className="text-xs px-2 py-1 rounded border hover:bg-gray-50"
            onClick={copySummary}
          >
            Copy summary
          </button>
        </div>
      )}
    </article>
  );
}

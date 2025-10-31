"use client";
import React from "react";

export default function TrendingList({ items, onSelect }: { items: any[]; onSelect: (id: string) => void }) {
  return (
    <div className="bg-white rounded-lg shadow p-3">
      <h2 className="font-semibold mb-2">Trending</h2>
      <ol className="list-decimal pl-5 space-y-1 text-sm">
        {items.map((it) => (
          <li key={it.id}>
            <a className="hover:underline" href={it.url} target="_blank" rel="noreferrer">
              {it.title}
            </a>
          </li>
        ))}
      </ol>
    </div>
  );
}

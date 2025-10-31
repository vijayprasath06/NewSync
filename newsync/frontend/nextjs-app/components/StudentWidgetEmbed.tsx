"use client";
import React, { useEffect, useState } from "react";

export default function StudentWidgetEmbed({ apiBase }: { apiBase: string }) {
  const [items, setItems] = useState<any[]>([]);
  useEffect(() => {
    fetch(`${apiBase}/api/student-feed?limit=5`).then((r) => r.json()).then((d) => setItems(d.items || [])).catch(() => setItems([]));
  }, [apiBase]);
  return (
    <div className="space-y-2">
      {items.map((a) => (
        <div key={a.id} className="bg-white rounded border p-3">
          <div className="font-medium text-sm mb-1">{a.title}</div>
          {a.bullets && a.bullets[0] && <div className="text-xs text-gray-600">• {a.bullets[0]}</div>}
          <a className="text-xs text-blue-600 hover:underline" href={a.url} target="_blank" rel="noreferrer">Read more</a>
        </div>
      ))}
    </div>
  );
}

"use client";

import clsx from "clsx";

const defaultGenres = [
  "all",
  "tech",
  "business",
  "sports",
  "politics",
  "entertainment",
  "science",
];

export default function GenreFilters({
  genres = defaultGenres,
  current = "all",
  onChange,
}: {
  genres?: string[];
  current?: string;
  onChange?: (g: string) => void;
}) {
  const list = Array.isArray(genres) && genres.length ? genres : defaultGenres;
  return (
    <div className="flex flex-wrap gap-2">
      {list.map((g) => (
        <button
          key={g}
          className={clsx(
            "px-3 py-1 rounded border",
            g === current
              ? "bg-black text-white border-black"
              : "bg-white text-black hover:bg-gray-100"
          )}
          onClick={() => onChange?.(g)}
          type="button"
        >
          {g}
        </button>
      ))}
    </div>
  );
}

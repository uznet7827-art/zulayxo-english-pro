import React, { useEffect, useState } from "react";
import { BookOpen, FileCheck2, Layers, Search, X } from "lucide-react";
import { api } from "../api/client";
import { useApp } from "../context/AppContext";
import type { SearchResults } from "../types";

export const CommandSearch: React.FC = () => {
  const { searchOpen, setSearchOpen, lang, navigate } = useApp();
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<SearchResults | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!searchOpen) return;
    let active = true;
    const timer = window.setTimeout(async () => {
      setLoading(true);
      try {
        const res = await api.search(query);
        if (active) setResults(res);
      } catch {
        if (active) setResults(null);
      } finally {
        if (active) setLoading(false);
      }
    }, 180);
    return () => {
      active = false;
      window.clearTimeout(timer);
    };
  }, [query, searchOpen]);

  if (!searchOpen) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center bg-slate-950/75 p-4 pt-16 backdrop-blur-sm"
      onClick={() => setSearchOpen(false)}
    >
      <div
        className="ed-card w-full max-w-2xl overflow-hidden rounded-3xl border border-slate-200 bg-white dark:border-white/[0.08] dark:bg-[#14161B]"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center gap-3 border-b border-slate-200 px-4 py-3.5 dark:border-slate-800">
          <Search className="h-5 w-5 text-sky-500" />
          <input
            autoFocus
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder={
              lang === "uz"
                ? "Kurs, unit, grammatika yoki so‘z qidiring..."
                : "Search courses, units, grammar, or vocabulary..."
            }
            className="w-full bg-transparent text-sm text-slate-900 outline-none placeholder:text-slate-400 dark:text-slate-100"
          />
          <button
            onClick={() => setSearchOpen(false)}
            className="rounded-lg p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700 dark:hover:bg-slate-800 dark:hover:text-slate-200"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        <div className="max-h-[65vh] overflow-y-auto p-3 space-y-4">
          {loading && (
            <div className="py-6 text-center text-sm text-slate-400">
              {lang === "uz" ? "Qidirilmoqda..." : "Searching..."}
            </div>
          )}

          {!loading && results && (
            <>
              {results.courses.length > 0 && (
                <div>
                  <div className="mb-1.5 px-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
                    {lang === "uz" ? "Kurslar" : "Courses"}
                  </div>
                  {results.courses.map((c) => (
                    <button
                      key={`c-${c.id}`}
                      onClick={() => {
                        navigate({ page: "courses", courseId: c.id });
                        setSearchOpen(false);
                      }}
                      className="flex w-full items-center justify-between rounded-xl px-3 py-2.5 text-left hover:bg-slate-100 dark:hover:bg-slate-800/80"
                    >
                      <span className="flex items-center gap-2.5 text-sm font-medium text-slate-800 dark:text-slate-100">
                        <BookOpen className="h-4 w-4 text-sky-500" />
                        {lang === "uz" ? c.title_uz : c.title_en}
                      </span>
                      <span className="rounded-md bg-sky-500/10 px-2 py-0.5 text-xs font-semibold text-sky-500">
                        {c.level}
                      </span>
                    </button>
                  ))}
                </div>
              )}

              {results.units.length > 0 && (
                <div>
                  <div className="mb-1.5 px-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
                    {lang === "uz" ? "Dars unitlari" : "Units"}
                  </div>
                  {results.units.map((u) => (
                    <button
                      key={`u-${u.id}`}
                      onClick={() => {
                        navigate({ page: "unit", unitId: u.id });
                        setSearchOpen(false);
                      }}
                      className="flex w-full items-center justify-between rounded-xl px-3 py-2.5 text-left hover:bg-slate-100 dark:hover:bg-slate-800/80"
                    >
                      <span className="flex items-center gap-2.5 text-sm font-medium text-slate-800 dark:text-slate-100">
                        <Layers className="h-4 w-4 text-indigo-400" />
                        Unit {u.unit_number}: {lang === "uz" ? u.title_uz : u.title_en}
                      </span>
                    </button>
                  ))}
                </div>
              )}

              {results.vocabulary.length > 0 && (
                <div>
                  <div className="mb-1.5 px-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
                    {lang === "uz" ? "Lug‘at" : "Vocabulary"}
                  </div>
                  {results.vocabulary.map((v) => (
                    <button
                      key={`v-${v.id}`}
                      onClick={() => {
                        navigate({ page: "unit", unitId: v.unit_id });
                        setSearchOpen(false);
                      }}
                      className="flex w-full items-center justify-between rounded-xl px-3 py-2.5 text-left hover:bg-slate-100 dark:hover:bg-slate-800/80"
                    >
                      <div>
                        <span className="text-sm font-semibold text-slate-900 dark:text-white">{v.word}</span>
                        <span className="ml-2 text-xs text-slate-400">{v.ipa}</span>
                      </div>
                      <span className="text-xs text-emerald-500">{v.translation_uz}</span>
                    </button>
                  ))}
                </div>
              )}

              {results.mocks.length > 0 && (
                <div>
                  <div className="mb-1.5 px-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
                    Mock
                  </div>
                  {results.mocks.map((m) => (
                    <button
                      key={`m-${m.id}`}
                      onClick={() => {
                        navigate({ page: "mocks", mockId: m.id });
                        setSearchOpen(false);
                      }}
                      className="flex w-full items-center justify-between rounded-xl px-3 py-2.5 text-left hover:bg-slate-100 dark:hover:bg-slate-800/80"
                    >
                      <span className="flex items-center gap-2.5 text-sm font-medium text-slate-800 dark:text-slate-100">
                        <FileCheck2 className="h-4 w-4 text-emerald-500" />
                        {lang === "uz" ? m.title_uz : m.title_en}
                      </span>
                      <span className="text-xs text-slate-400">{m.duration_minutes} min</span>
                    </button>
                  ))}
                </div>
              )}

              {results.courses.length === 0 &&
                results.units.length === 0 &&
                results.vocabulary.length === 0 &&
                results.mocks.length === 0 && (
                  <div className="py-8 text-center text-sm text-slate-400">
                    {lang === "uz" ? "Hech narsa topilmadi" : "No matching results found"}
                  </div>
                )}
            </>
          )}
        </div>
      </div>
    </div>
  );
};

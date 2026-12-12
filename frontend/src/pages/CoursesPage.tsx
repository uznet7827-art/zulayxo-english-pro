import React, { useEffect, useState } from "react";
import { ArrowRight, CheckCircle2, Play } from "lucide-react";
import { api } from "../api/client";
import { COURSE_IMAGES } from "../components/BrandLogo";
import { useApp } from "../context/AppContext";
import type { Course } from "../types";

export const CoursesPage: React.FC<{ initialCourseId?: number }> = ({ initialCourseId }) => {
  const { lang, t, navigate, user } = useApp();
  const [courses, setCourses] = useState<Course[]>([]);
  const [selectedCourseId, setSelectedCourseId] = useState<number | null>(initialCourseId ?? null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    (async () => {
      setLoading(true);
      try {
        const res = await api.getCourses();
        if (active) {
          setCourses(res.courses);
          if (!selectedCourseId && res.courses.length > 0) {
            setSelectedCourseId(initialCourseId ?? res.courses[0].id);
          }
        }
      } finally {
        if (active) setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, [user?.id, initialCourseId]);

  const activeCourse = courses.find((c) => c.id === selectedCourseId) || courses[0];

  if (loading) {
    return <div className="py-12 text-center text-sm text-slate-400">Yuklanmoqda...</div>;
  }

  return (
    <div className="reveal space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">
          {t.nav.courses}
        </h1>
        <div className="flex flex-wrap gap-2">
          {courses.map((c) => {
            const active = activeCourse?.id === c.id;
            return (
              <button
                key={c.id}
                onClick={() => setSelectedCourseId(c.id)}
                className={`btn-push rounded-full border px-4 py-2 text-xs font-semibold transition ${
                  active
                    ? "border-slate-900 bg-slate-900 text-white dark:border-white dark:bg-white dark:text-slate-950"
                    : "border-slate-200 bg-white text-slate-600 dark:border-white/10 dark:bg-[#14161B] dark:text-slate-300"
                }`}
              >
                {lang === "uz" ? c.title_uz : c.title_en}
              </button>
            );
          })}
        </div>
      </div>

      {activeCourse && (
        <div key={activeCourse.id} className="animate-fade-scale space-y-5">
          {/* Editorial Photo Header */}
          <div className="ed-card relative h-48 overflow-hidden rounded-3xl border border-slate-200/80 dark:border-white/10">
            <img
              src={COURSE_IMAGES[activeCourse.accent_color] || "/images/course-grammar.jpg"}
              alt={activeCourse.title_en}
              className="h-full w-full object-cover"
            />
            <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-black/45 to-black/20" />
            <div className="absolute inset-x-6 bottom-5 flex flex-wrap items-end justify-between gap-4 text-white">
              <div>
                <span className="rounded-full bg-white/20 px-2.5 py-0.5 font-mono text-[11px] font-bold backdrop-blur">
                  {activeCourse.level}
                </span>
                <h2 className="mt-2 text-2xl font-bold tracking-tight">
                  {lang === "uz" ? activeCourse.title_uz : activeCourse.title_en}
                </h2>
                <p className="mt-0.5 text-xs text-slate-200/90">
                  {lang === "uz" ? activeCourse.subtitle_uz : activeCourse.subtitle_en}
                </p>
              </div>
              <div className="font-mono text-2xl font-bold">
                {activeCourse.completed_units}/{activeCourse.unit_count}
              </div>
            </div>
          </div>

          {/* Learning Path */}
          <div className="relative space-y-3 pl-5 before:absolute before:bottom-6 before:left-8 before:top-6 before:w-0.5 before:bg-slate-200 dark:before:bg-white/10">
            {activeCourse.units.map((u, idx) => {
              const isNext = !u.completed && (idx === 0 || activeCourse.units[idx - 1]?.completed);
              return (
                <div
                  key={u.id}
                  onClick={() => navigate({ page: "unit", unitId: u.id })}
                  className="ed-card btn-push relative flex cursor-pointer items-center justify-between gap-4 rounded-2xl border border-slate-200/90 bg-white p-4 pl-6 transition hover:-translate-y-0.5 dark:border-white/[0.08] dark:bg-[#14161B]"
                >
                  <div
                    className={`absolute -left-2.5 flex h-8 w-8 items-center justify-center rounded-full border-2 font-mono text-xs font-bold ${
                      u.completed
                        ? "border-emerald-500 bg-emerald-500 text-white"
                        : isNext
                          ? "border-slate-900 bg-slate-900 text-white dark:border-white dark:bg-white dark:text-slate-950"
                          : "border-slate-300 bg-white text-slate-500 dark:border-white/15 dark:bg-[#14161B] dark:text-slate-400"
                    }`}
                  >
                    {u.completed ? <CheckCircle2 className="h-4 w-4" /> : u.unit_number}
                  </div>

                  <div className="min-w-0 pl-4">
                    <h3 className="text-sm font-bold text-slate-900 dark:text-white">
                      {lang === "uz" ? u.title_uz : u.title_en}
                    </h3>
                    <p className="mt-0.5 truncate text-xs text-slate-500 dark:text-slate-400">
                      {u.word_count} so‘z · {u.question_count} savol
                    </p>
                  </div>

                  <span
                    className={`inline-flex shrink-0 items-center gap-1.5 rounded-full px-4 py-2 text-xs font-semibold ${
                      isNext
                        ? "bg-slate-900 text-white dark:bg-white dark:text-slate-950"
                        : "bg-slate-100 text-slate-700 dark:bg-white/[0.06] dark:text-slate-200"
                    }`}
                  >
                    {isNext ? (
                      <>
                        <Play className="h-3.5 w-3.5 fill-current" />
                        {lang === "uz" ? "Boshlash" : "Start"}
                      </>
                    ) : (
                      <>
                        {lang === "uz" ? "Ochish" : "Open"}
                        <ArrowRight className="h-3.5 w-3.5" />
                      </>
                    )}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

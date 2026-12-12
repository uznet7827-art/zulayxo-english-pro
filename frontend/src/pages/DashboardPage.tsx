import React, { useEffect, useState } from "react";
import {
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  CheckCircle2,
  Clock,
  Loader2,
  Play,
  Search,
  Volume2,
  XCircle,
} from "lucide-react";
import { api } from "../api/client";
import { COURSE_IMAGES } from "../components/BrandLogo";
import { useApp } from "../context/AppContext";
import type { Course, DictionaryEntry, MockExam } from "../types";

const QUICK_DICT_WORDS = ["mitigate", "resilient", "eloquent", "ubiquitous", "paradigm"];

const MINI_DRILLS = [
  {
    before: "",
    after: " earlier, she would have passed with Band 8.",
    options: ["If she prepared", "Had she prepared", "Were she prepared"],
    correct: 1,
    note_uz: "3-tur inversiya: Had + ega + V3",
    note_en: "3rd conditional inversion: Had + subject + V3",
  },
  {
    before: "Green belts can ",
    after: " urban heat islands.",
    options: ["mitigate", "proliferate", "contradict"],
    correct: 0,
    note_uz: "'Mitigate' — ta'sirni yumshatmoq",
    note_en: "'Mitigate' means to reduce severity",
  },
  {
    before: "He ",
    after: " missed the train — the station was closed.",
    options: ["mustn't have", "can't have", "needn't have"],
    correct: 1,
    note_uz: "O'tgan inkor xulosa: can't have + V3",
    note_en: "Past impossibility: can't have + V3",
  },
];

export const DashboardPage: React.FC = () => {
  const { lang, user, navigate } = useApp();
  const [courses, setCourses] = useState<Course[]>([]);
  const [mocks, setMocks] = useState<MockExam[]>([]);
  const [loading, setLoading] = useState(true);

  const [dictInput, setDictInput] = useState("mitigate");
  const [dictEntry, setDictEntry] = useState<DictionaryEntry | null>(null);
  const [dictLoading, setDictLoading] = useState(false);
  const [dictError, setDictError] = useState("");
  const [playingAudio, setPlayingAudio] = useState(false);

  const [drillIdx, setDrillIdx] = useState(0);
  const [picked, setPicked] = useState<number | null>(null);

  useEffect(() => {
    let active = true;
    (async () => {
      setLoading(true);
      try {
        const [cRes, mRes] = await Promise.all([api.getCourses(), api.getMocks()]);
        if (active) {
          setCourses(cRes.courses);
          setMocks(mRes.mocks);
        }
      } catch {
        // Cached fallback
      } finally {
        if (active) setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, [user?.id]);

  const fetchWord = async (targetWord: string) => {
    const clean = targetWord.trim();
    if (!clean) return;
    setDictLoading(true);
    setDictError("");
    try {
      const res = await api.lookupDictionary(clean);
      setDictEntry(res);
    } catch (err) {
      setDictError(err instanceof Error ? err.message : "Topilmadi");
    } finally {
      setDictLoading(false);
    }
  };

  useEffect(() => {
    void fetchWord("mitigate");
  }, []);

  const playPronunciation = () => {
    if (!dictEntry) return;
    setPlayingAudio(true);
    if (dictEntry.audio_url) {
      const audio = new Audio(dictEntry.audio_url);
      audio.onended = () => setPlayingAudio(false);
      audio.onerror = () => setPlayingAudio(false);
      audio.play().catch(() => {
        setPlayingAudio(false);
        fallbackSpeak(dictEntry.word);
      });
      return;
    }
    fallbackSpeak(dictEntry.word);
  };

  const fallbackSpeak = (text: string) => {
    window.setTimeout(() => setPlayingAudio(false), 1100);
    if (!("speechSynthesis" in window)) return;
    window.speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "en-GB";
    u.rate = 0.92;
    window.speechSynthesis.speak(u);
  };

  const allUnits = courses.flatMap((c) => c.units);
  const nextUnit = allUnits.find((u) => !u.completed) || allUnits[0];
  const cleanTitle = (raw: string) => raw.replace(/\s*\([^)]*\)\s*$/, "");
  const drill = MINI_DRILLS[drillIdx];
  const firstMeaning = dictEntry?.meanings?.[0];
  const firstDef = firstMeaning?.definitions?.[0];

  return (
    <div className="space-y-12">
      {/* Section 1: Frosted Glass Editorial Hero + Deep Shadowed Oxford Photography */}
      <section className="reveal grid items-center gap-9 lg:grid-cols-12">
        <div className="space-y-5 lg:col-span-6">
          <div className="glass-panel inline-flex items-center gap-2 rounded-full px-3.5 py-1 text-[11px] font-bold uppercase tracking-[0.14em] text-amber-600 dark:text-amber-400">
            <span className="h-1.5 w-1.5 rounded-full bg-amber-500" />
            IELTS & CEFR TAYYORLOV
          </div>

          <h1 className="text-3xl font-bold tracking-[-0.03em] text-slate-900 dark:text-white sm:text-[42px] sm:leading-[1.12]">
            {lang === "uz"
              ? "Ingliz tilini aniq tizim bilan o‘rganing."
              : "Master English with clarity and structure."}
          </h1>

          <p className="max-w-md text-[15px] leading-relaxed text-slate-600 dark:text-slate-300">
            {lang === "uz"
              ? "Qisqa grammatika darslari, jonli internet lug‘at va taymerli mock imtihonlar bitta joyda."
              : "Focused grammar lessons, live dictionary audio, and timed IELTS mock exams."}
          </p>

          <div className="flex flex-wrap items-center gap-3 pt-1">
            {nextUnit && (
              <button
                onClick={() => navigate({ page: "unit", unitId: nextUnit.id })}
                className="btn-push glass-shine inline-flex items-center gap-2 rounded-full bg-slate-900 px-6 py-3 text-sm font-semibold text-white shadow-xl shadow-slate-900/25 hover:bg-slate-800 dark:bg-white dark:text-slate-950 dark:shadow-white/15 dark:hover:bg-slate-100"
              >
                <Play className="h-3.5 w-3.5 fill-current" />
                {lang === "uz" ? "Darsni boshlash" : "Start Lesson"}
              </button>
            )}
            <button
              onClick={() => navigate({ page: "mocks" })}
              className="btn-push glass-panel glass-shine inline-flex items-center gap-1.5 rounded-full px-5 py-3 text-sm font-semibold text-slate-800 hover:bg-white dark:text-slate-100"
            >
              {lang === "uz" ? "Mock topshirish" : "Take Mock Exam"}
              <ArrowUpRight className="h-4 w-4" />
            </button>
          </div>

          <div className="glass-panel inline-flex flex-wrap items-center gap-5 rounded-2xl px-4 py-2.5 text-xs text-slate-600 dark:text-slate-300">
            <div>
              <span className="font-mono text-sm font-bold text-slate-900 dark:text-white">
                {courses.length || 3}
              </span>{" "}
              {lang === "uz" ? "yo‘nalish" : "tracks"}
            </div>
            <div className="h-3.5 w-px bg-slate-300/70 dark:bg-white/15" />
            <div>
              <span className="font-mono text-sm font-bold text-slate-900 dark:text-white">
                {allUnits.length || 9}
              </span>{" "}
              {lang === "uz" ? "unit" : "units"}
            </div>
            <div className="h-3.5 w-px bg-slate-300/70 dark:bg-white/15" />
            <div>
              <span className="font-mono text-sm font-bold text-slate-900 dark:text-white">
                {mocks.length || 2}
              </span>{" "}
              {lang === "uz" ? "mock" : "mocks"}
            </div>
          </div>
        </div>

        {/* Right: Deep-Shadowed Oxford Library Photo + Floating Frosted Glass Overlays */}
        <div className="lg:col-span-6">
          <div
            onClick={() => nextUnit && navigate({ page: "unit", unitId: nextUnit.id })}
            className="hero-shadow glass-shine group relative h-[325px] cursor-pointer overflow-hidden rounded-3xl border border-white/60 dark:border-white/15 sm:h-[365px]"
          >
            <img
              src="/images/hero-oxford.jpg"
              alt="Oxford Library"
              className="h-full w-full object-cover transition-transform duration-700 ease-out group-hover:scale-105"
            />
            <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent" />

            {/* Top-Right Gently Bobbing Glass Badge */}
            <div className="animate-bob absolute right-4 top-4 flex items-center gap-2 rounded-full border border-white/25 bg-black/45 px-3.5 py-1.5 text-xs font-semibold text-white shadow-lg backdrop-blur-xl">
              <span className="relative flex h-2 w-2">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75" />
                <span className="relative inline-flex h-2 w-2 rounded-full bg-emerald-400" />
              </span>
              <span>CEFR B2–C1 · Band 8.0+</span>
            </div>

            {nextUnit && (
              <div className="absolute inset-x-4 bottom-4 flex items-center justify-between gap-4 rounded-2xl border border-white/25 bg-black/50 p-4 text-white shadow-2xl backdrop-blur-xl transition-all duration-300 group-hover:-translate-y-0.5 group-hover:bg-black/65">
                <div className="min-w-0">
                  <div className="text-[10px] font-bold uppercase tracking-widest text-amber-300">
                    {lang === "uz" ? "Navbatdagi dars" : "Up Next"} · Unit {nextUnit.unit_number}
                  </div>
                  <div className="mt-0.5 truncate text-sm font-bold">
                    {cleanTitle(lang === "uz" ? nextUnit.title_uz : nextUnit.title_en)}
                  </div>
                </div>
                <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-white text-slate-950 shadow-md transition-transform duration-300 group-hover:translate-x-0.5">
                  <ArrowRight className="h-4 w-4" />
                </span>
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Section 2: Glass Photographic Course Cards with Deep Shadows */}
      <section className="reveal-delay-1 space-y-5">
        <div className="flex items-end justify-between">
          <div>
            <h2 className="text-xl font-bold tracking-tight text-slate-900 dark:text-white">
              {lang === "uz" ? "O‘quv yo‘nalishlari" : "Learning Tracks"}
            </h2>
            <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
              {lang === "uz" ? "Bosqichma-bosqich unitlar va amaliy testlar" : "Step-by-step units and drills"}
            </p>
          </div>
          <button
            onClick={() => navigate({ page: "courses" })}
            className="text-xs font-semibold text-slate-700 hover:underline dark:text-slate-300"
          >
            {lang === "uz" ? "Barchasi →" : "View all →"}
          </button>
        </div>

        {loading ? (
          <div className="grid gap-5 md:grid-cols-3">
            {[1, 2, 3].map((i) => (
              <div key={i} className="glass-panel h-64 animate-pulse rounded-3xl" />
            ))}
          </div>
        ) : (
          <div className="grid gap-6 md:grid-cols-3">
            {courses.map((course) => (
              <article
                key={course.id}
                onClick={() => navigate({ page: "courses", courseId: course.id })}
                className="glass-panel glass-shine group cursor-pointer overflow-hidden rounded-3xl transition-all duration-300 hover:-translate-y-1.5 hover:shadow-[0_28px_60px_-14px_rgba(15,23,42,0.28)] dark:hover:shadow-[0_28px_60px_-14px_rgba(0,0,0,0.95)]"
              >
                <div className="relative h-42 overflow-hidden">
                  <img
                    src={COURSE_IMAGES[course.accent_color] || "/images/course-grammar.jpg"}
                    alt={course.title_en}
                    className="h-full w-full object-cover transition-transform duration-700 ease-out group-hover:scale-105"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                  <span className="absolute left-3.5 top-3.5 rounded-full border border-white/25 bg-black/50 px-3 py-0.5 font-mono text-[10px] font-bold text-white shadow backdrop-blur-md">
                    {course.level}
                  </span>
                </div>

                <div className="p-5">
                  <h3 className="text-[15.5px] font-bold text-slate-900 dark:text-white">
                    {lang === "uz" ? course.title_uz : course.title_en}
                  </h3>
                  <p className="mt-1 line-clamp-1 text-xs text-slate-500 dark:text-slate-400">
                    {lang === "uz" ? course.subtitle_uz : course.subtitle_en}
                  </p>

                  <div className="mt-4 flex items-center justify-between text-[11px] font-medium text-slate-500 dark:text-slate-400">
                    <span className="flex items-center gap-1.5">
                      <BookOpen className="h-3.5 w-3.5" />
                      {course.completed_units}/{course.unit_count} unit
                    </span>
                    <span className="font-mono font-semibold text-slate-800 dark:text-slate-200">
                      {course.progress_percent}%
                    </span>
                  </div>
                  <div className="mt-2 h-1.5 overflow-hidden rounded-full bg-slate-900/10 dark:bg-white/10">
                    <div
                      className="h-full rounded-full bg-slate-900 transition-all duration-500 dark:bg-white"
                      style={{ width: `${Math.max(course.progress_percent, 4)}%` }}
                    />
                  </div>
                </div>
              </article>
            ))}
          </div>
        )}
      </section>

      {/* Section 3: Frosted Glass Live Internet Dictionary + Interactive Drill & Mocks */}
      <section className="reveal-delay-2 grid gap-6 lg:grid-cols-12">
        <div className="glass-panel flex flex-col justify-between rounded-3xl p-6 lg:col-span-6">
          <div>
            <div className="flex items-center justify-between gap-2">
              <span className="inline-flex items-center gap-2 text-[11px] font-bold uppercase tracking-[0.14em] text-amber-600 dark:text-amber-400">
                <span className="relative flex h-2 w-2">
                  <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400 opacity-75" />
                  <span className="relative inline-flex h-2 w-2 rounded-full bg-emerald-500" />
                </span>
                {lang === "uz" ? "Jonli Lug‘at (Internetdan)" : "Live Dictionary"}
              </span>
              <span className="font-mono text-[10px] text-slate-400">dictionaryapi.dev</span>
            </div>

            <form
              onSubmit={(e) => {
                e.preventDefault();
                void fetchWord(dictInput);
              }}
              className="mt-3.5 flex gap-2"
            >
              <div className="relative flex-1">
                <Search className="absolute left-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" />
                <input
                  value={dictInput}
                  onChange={(e) => setDictInput(e.target.value)}
                  placeholder={lang === "uz" ? "Istalgan inglizcha so‘z yozing..." : "Type any English word..."}
                  className="w-full rounded-xl border border-slate-200/80 bg-white/80 py-2.5 pl-10 pr-3 text-sm shadow-inner outline-none backdrop-blur transition focus:border-slate-400 dark:border-white/10 dark:bg-black/30 dark:text-white"
                />
              </div>
              <button
                type="submit"
                disabled={dictLoading}
                className="btn-push glass-shine rounded-xl bg-slate-900 px-4 py-2 text-xs font-semibold text-white shadow-lg shadow-slate-900/20 hover:bg-slate-800 dark:bg-white dark:text-slate-950"
              >
                {dictLoading ? <Loader2 className="h-4 w-4 animate-spin" /> : lang === "uz" ? "Topish" : "Lookup"}
              </button>
            </form>

            <div className="mt-3 flex flex-wrap gap-1.5">
              {QUICK_DICT_WORDS.map((w) => (
                <button
                  key={w}
                  type="button"
                  onClick={() => {
                    setDictInput(w);
                    void fetchWord(w);
                  }}
                  className={`btn-push rounded-full px-3 py-1 text-[11px] font-semibold transition ${
                    dictEntry?.word.toLowerCase() === w
                      ? "bg-slate-900 text-white shadow-md dark:bg-white dark:text-slate-950"
                      : "bg-white/70 text-slate-600 shadow-sm hover:bg-white dark:bg-white/[0.07] dark:text-slate-300"
                  }`}
                >
                  {w}
                </button>
              ))}
            </div>

            {dictError ? (
              <div className="mt-5 rounded-xl bg-rose-500/10 p-3 text-xs text-rose-500">
                {dictError}
              </div>
            ) : dictEntry ? (
              <div key={dictEntry.word} className="animate-fade-scale mt-5 space-y-3 border-t border-slate-200/70 pt-4 dark:border-white/[0.08]">
                <div className="flex items-center justify-between gap-3">
                  <div>
                    <div className="flex items-baseline gap-2.5">
                      <span className="text-2xl font-bold text-slate-900 dark:text-white">
                        {dictEntry.word}
                      </span>
                      <span className="font-mono text-xs text-slate-400">{dictEntry.phonetic}</span>
                    </div>
                    {firstMeaning && (
                      <span className="text-xs font-semibold italic text-amber-600 dark:text-amber-400">
                        {firstMeaning.part_of_speech}
                      </span>
                    )}
                  </div>

                  <button
                    type="button"
                    onClick={playPronunciation}
                    className="btn-push glass-shine flex h-10 items-center gap-2 rounded-full border border-slate-200/80 bg-white/90 px-4 text-xs font-semibold text-slate-800 shadow-md hover:bg-white dark:border-white/15 dark:bg-white/10 dark:text-white"
                  >
                    {playingAudio ? (
                      <span className="flex h-3.5 items-end gap-0.5">
                        <span className="sound-bar-1 h-3 w-0.5 rounded-full bg-current" />
                        <span className="sound-bar-2 h-3 w-0.5 rounded-full bg-current" />
                        <span className="sound-bar-3 h-3 w-0.5 rounded-full bg-current" />
                      </span>
                    ) : (
                      <Volume2 className="h-4 w-4" />
                    )}
                    <span>{dictEntry.audio_url ? "Audio" : lang === "uz" ? "Tinglash" : "Listen"}</span>
                  </button>
                </div>

                {firstDef && (
                  <div className="space-y-1.5 text-xs leading-relaxed">
                    <p className="text-slate-700 dark:text-slate-200">{firstDef.definition}</p>
                    {firstDef.example && (
                      <p className="italic text-slate-500 dark:text-slate-400">
                        “{firstDef.example}”
                      </p>
                    )}
                  </div>
                )}

                {firstMeaning && firstMeaning.synonyms.length > 0 && (
                  <div className="flex flex-wrap items-center gap-1.5 pt-1">
                    <span className="text-[11px] text-slate-400">Synonyms:</span>
                    {firstMeaning.synonyms.map((syn) => (
                      <button
                        key={syn}
                        type="button"
                        onClick={() => {
                          setDictInput(syn);
                          void fetchWord(syn);
                        }}
                        className="rounded-md bg-white/80 px-2 py-0.5 text-[11px] text-slate-600 shadow-sm hover:underline dark:bg-white/[0.08] dark:text-slate-300"
                      >
                        {syn}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            ) : null}
          </div>
        </div>

        <div className="space-y-5 lg:col-span-6">
          <div className="glass-panel rounded-3xl p-6">
            <div className="mb-3 flex items-center justify-between">
              <span className="text-[11px] font-bold uppercase tracking-[0.14em] text-slate-400">
                {lang === "uz" ? "Tezkor mashq" : "Quick Practice"} · {drillIdx + 1}/{MINI_DRILLS.length}
              </span>
              {picked !== null && (
                <button
                  onClick={() => {
                    setPicked(null);
                    setDrillIdx((i) => (i + 1) % MINI_DRILLS.length);
                  }}
                  className="text-xs font-bold text-slate-900 hover:underline dark:text-white"
                >
                  {lang === "uz" ? "Keyingi →" : "Next →"}
                </button>
              )}
            </div>

            <div key={drillIdx} className="animate-fade-scale">
              <p className="text-sm font-semibold leading-relaxed text-slate-900 dark:text-white">
                {drill.before}
                <span
                  className={`mx-1 inline-block rounded-md border px-2 py-0.5 font-mono text-xs transition-all ${
                    picked === null
                      ? "border-dashed border-slate-300 text-slate-400 dark:border-white/25"
                      : picked === drill.correct
                        ? "border-emerald-500/40 bg-emerald-500/15 text-emerald-600 dark:text-emerald-400"
                        : "border-rose-500/40 bg-rose-500/15 text-rose-500"
                  }`}
                >
                  {picked !== null ? drill.options[picked] : "_____"}
                </span>
                {drill.after}
              </p>

              <div className="mt-3.5 grid gap-2 sm:grid-cols-3">
                {drill.options.map((opt, idx) => {
                  const isPicked = picked === idx;
                  const isCorrect = idx === drill.correct;
                  let cls =
                    "border-slate-200/80 bg-white/80 text-slate-700 shadow-sm hover:bg-white dark:border-white/10 dark:bg-white/[0.05] dark:text-slate-200";
                  if (picked !== null) {
                    if (isCorrect) cls = "border-emerald-500 bg-emerald-500/15 text-emerald-600 shadow-sm dark:text-emerald-400";
                    else if (isPicked) cls = "border-rose-500 bg-rose-500/15 text-rose-500 shadow-sm";
                  }
                  return (
                    <button
                      key={idx}
                      onClick={() => picked === null && setPicked(idx)}
                      className={`btn-push rounded-xl border px-3 py-2.5 text-xs font-semibold transition ${cls}`}
                    >
                      {opt}
                    </button>
                  );
                })}
              </div>

              {picked !== null && (
                <div className="animate-fade-scale mt-3 flex items-center gap-2 text-xs text-slate-600 dark:text-slate-300">
                  {picked === drill.correct ? (
                    <CheckCircle2 className="h-4 w-4 shrink-0 text-emerald-500" />
                  ) : (
                    <XCircle className="h-4 w-4 shrink-0 text-rose-500" />
                  )}
                  <span>{lang === "uz" ? drill.note_uz : drill.note_en}</span>
                </div>
              )}
            </div>
          </div>

          <div className="grid gap-3.5 sm:grid-cols-2">
            {mocks.map((m) => (
              <button
                key={m.id}
                onClick={() => navigate({ page: "mocks", mockId: m.id })}
                className="glass-panel glass-shine btn-push flex items-center justify-between gap-3 rounded-2xl p-4 text-left transition-all duration-300 hover:-translate-y-1"
              >
                <div className="min-w-0">
                  <div className="truncate text-xs font-bold text-slate-900 dark:text-white">
                    {lang === "uz" ? m.title_uz : m.title_en}
                  </div>
                  <div className="mt-1 flex items-center gap-2 text-[11px] text-slate-500 dark:text-slate-400">
                    <span>{m.level}</span>
                    <span>•</span>
                    <span className="inline-flex items-center gap-1">
                      <Clock className="h-3 w-3" /> {m.duration_minutes} daq
                    </span>
                  </div>
                </div>
                <ArrowRight className="h-4 w-4 shrink-0 text-slate-400" />
              </button>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
};

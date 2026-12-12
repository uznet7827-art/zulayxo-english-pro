import React, { useEffect, useState } from "react";
import { BookOpen, PlusCircle, Shield, Trash2, Users } from "lucide-react";
import { api } from "../api/client";
import { useApp } from "../context/AppContext";
import type { AdminStats, Course } from "../types";

export const AdminPage: React.FC = () => {
  const { user, notify } = useApp();
  const [stats, setStats] = useState<AdminStats | null>(null);
  const [courses, setCourses] = useState<Course[]>([]);
  const [tab, setTab] = useState<"course" | "unit" | "vocab" | "question">("course");

  // Course form
  const [cSlug, setCSlug] = useState("");
  const [cTitleUz, setCTitleUz] = useState("");
  const [cTitleEn, setCTitleEn] = useState("");
  const [cSubUz, setCSubUz] = useState("");
  const [cLevel, setCLevel] = useState("B2");

  // Unit form
  const [uCourseId, setUCourseId] = useState<number>(1);
  const [uNum, setUNum] = useState(5);
  const [uTitleUz, setUTitleUz] = useState("");
  const [uGrammarTitle, setUGrammarTitle] = useState("");
  const [uMarkdown, setUMarkdown] = useState("");
  const [uMistake, setUMistake] = useState("");

  // Vocab form
  const [vUnitId, setVUnitId] = useState<number>(1);
  const [vWord, setVWord] = useState("");
  const [vIpa, setVIpa] = useState("");
  const [vPos, setVPos] = useState("noun");
  const [vUz, setVUz] = useState("");
  const [vEx, setVEx] = useState("");

  // Question form
  const [qUnitId, setQUnitId] = useState<number>(1);
  const [qPrompt, setQPrompt] = useState("");
  const [qOptA, setQOptA] = useState("");
  const [qOptB, setQOptB] = useState("");
  const [qOptC, setQOptC] = useState("");
  const [qOptD, setQOptD] = useState("");
  const [qCorrect, setQCorrect] = useState(0);
  const [qExp, setQExp] = useState("");

  const loadData = async () => {
    try {
      const [sRes, cRes] = await Promise.all([api.getAdminStats(), api.getCourses()]);
      setStats(sRes);
      setCourses(cRes.courses);
      if (cRes.courses.length > 0) {
        setUCourseId(cRes.courses[0].id);
        const firstUnit = cRes.courses[0].units[0];
        if (firstUnit) {
          setVUnitId(firstUnit.id);
          setQUnitId(firstUnit.id);
        }
      }
    } catch (err) {
      notify(err instanceof Error ? err.message : "Admin yuklanmadi", "error");
    }
  };

  useEffect(() => {
    if (user?.role === "admin") {
      void loadData();
    }
  }, [user?.role]);

  if (!user || user.role !== "admin") {
    return (
      <div className="rounded-2xl border border-rose-500/30 bg-rose-500/10 p-6 text-center text-sm font-semibold text-rose-400">
        Bu bo‘lim faqat Admin huquqiga ega foydalanuvchilar uchun.
      </div>
    );
  }

  const allUnits = courses.flatMap((c) => c.units.map((u) => ({ ...u, courseTitle: c.title_uz })));

  const handleCreateCourse = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.createCourse({
        slug: cSlug,
        title_uz: cTitleUz,
        title_en: cTitleEn || cTitleUz,
        subtitle_uz: cSubUz,
        subtitle_en: cSubUz,
        level: cLevel,
        badge: "YANGI",
        accent_color: "blue",
      });
      notify("Kurs qo‘shildi!", "success");
      setCSlug("");
      setCTitleUz("");
      setCTitleEn("");
      setCSubUz("");
      await loadData();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xato", "error");
    }
  };

  const handleDeleteCourse = async (id: number) => {
    try {
      await api.deleteCourse(id);
      notify("Kurs o‘chirildi", "info");
      await loadData();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xato", "error");
    }
  };

  const handleCreateUnit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.createUnit({
        course_id: uCourseId,
        unit_number: uNum,
        title_uz: uTitleUz,
        title_en: uTitleUz,
        summary_uz: uGrammarTitle,
        summary_en: uGrammarTitle,
        grammar_title: uGrammarTitle,
        grammar_markdown: uMarkdown,
        common_mistake_uz: uMistake,
      });
      notify("Unit yaratildi!", "success");
      setUTitleUz("");
      setUGrammarTitle("");
      setUMarkdown("");
      setUMistake("");
      await loadData();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xato", "error");
    }
  };

  const handleCreateVocab = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.createVocabulary({
        unit_id: vUnitId,
        word: vWord,
        ipa: vIpa,
        part_of_speech: vPos,
        translation_uz: vUz,
        definition_en: vUz,
        example_en: vEx,
        example_uz: vUz,
      });
      notify("So‘z qo‘shildi!", "success");
      setVWord("");
      setVIpa("");
      setVUz("");
      setVEx("");
      await loadData();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xato", "error");
    }
  };

  const handleCreateQuestion = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.createQuestion({
        unit_id: qUnitId,
        mock_id: null,
        prompt: qPrompt,
        options: [qOptA, qOptB, qOptC, qOptD],
        correct_index: qCorrect,
        explanation_uz: qExp,
        explanation_en: qExp,
        topic_tag: "Custom",
      });
      notify("Savol qo‘shildi!", "success");
      setQPrompt("");
      setQOptA("");
      setQOptB("");
      setQOptC("");
      setQOptD("");
      setQExp("");
      await loadData();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xato", "error");
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-3">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-indigo-500/15 text-indigo-400">
          <Shield className="h-5 w-5" />
        </div>
        <div>
          <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white">Admin Panel</h1>
          <p className="text-xs text-slate-400">
            Kurslar, unitlar, lug‘at va test savollarini boshqarish
          </p>
        </div>
      </div>

      {stats && (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          <div className="ed-card rounded-2xl border border-slate-200/90 bg-white p-4 dark:border-white/[0.07] dark:bg-[#14161B]">
            <Users className="h-4 w-4 text-sky-400" />
            <div className="mt-2 font-mono text-2xl font-bold">{stats.counts.users}</div>
            <div className="text-xs text-slate-400">Foydalanuvchilar</div>
          </div>
          <div className="ed-card rounded-2xl border border-slate-200/90 bg-white p-4 dark:border-white/[0.07] dark:bg-[#14161B]">
            <BookOpen className="h-4 w-4 text-emerald-400" />
            <div className="mt-2 font-mono text-2xl font-bold">
              {stats.counts.courses} / {stats.counts.units}
            </div>
            <div className="text-xs text-slate-400">Kurslar / Unitlar</div>
          </div>
          <div className="ed-card rounded-2xl border border-slate-200/90 bg-white p-4 dark:border-white/[0.07] dark:bg-[#14161B]">
            <PlusCircle className="h-4 w-4 text-sky-400" />
            <div className="mt-2 font-mono text-2xl font-bold">
              {stats.counts.vocabulary} / {stats.counts.questions}
            </div>
            <div className="text-xs text-slate-400">So‘zlar / Savollar</div>
          </div>
          <div className="ed-card rounded-2xl border border-slate-200/90 bg-white p-4 dark:border-white/[0.07] dark:bg-[#14161B]">
            <div className="text-xs font-bold text-amber-400">O‘rtacha ball</div>
            <div className="mt-2 font-mono text-2xl font-bold">{stats.counts.avg_score_percent}%</div>
            <div className="text-xs text-slate-400">{stats.counts.attempts} ta urinish</div>
          </div>
        </div>
      )}

      <div className="grid gap-6 lg:grid-cols-5">
        <div className="ed-card rounded-2xl border border-slate-200/90 bg-white p-5 dark:border-white/[0.07] dark:bg-[#14161B] lg:col-span-3">
          <div className="mb-4 flex flex-wrap gap-2">
            {[
              { id: "course" as const, label: "+ Kurs" },
              { id: "unit" as const, label: "+ Unit" },
              { id: "vocab" as const, label: "+ Lug‘at" },
              { id: "question" as const, label: "+ Savol" },
            ].map((tItem) => (
              <button
                key={tItem.id}
                onClick={() => setTab(tItem.id)}
                className={`rounded-xl px-3.5 py-2 text-xs font-bold ${
                  tab === tItem.id
                    ? "bg-sky-500 text-white"
                    : "bg-slate-100 text-slate-600 dark:bg-white/5 dark:text-slate-300"
                }`}
              >
                {tItem.label}
              </button>
            ))}
          </div>

          {tab === "course" && (
            <form onSubmit={handleCreateCourse} className="space-y-3">
              <input
                required
                value={cSlug}
                onChange={(e) => setCSlug(e.target.value)}
                placeholder="Slug (masalan: ielts-speaking-pro)"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={cTitleUz}
                onChange={(e) => setCTitleUz(e.target.value)}
                placeholder="Kurs nomi (UZ)"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                value={cTitleEn}
                onChange={(e) => setCTitleEn(e.target.value)}
                placeholder="Course title (EN)"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={cSubUz}
                onChange={(e) => setCSubUz(e.target.value)}
                placeholder="Qisqa tavsif"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={cLevel}
                onChange={(e) => setCLevel(e.target.value)}
                placeholder="Daraja (B2, C1, IELTS 7.5+)"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <button className="rounded-xl bg-emerald-500 px-5 py-2.5 text-xs font-bold text-white">
                Kursni saqlash
              </button>
            </form>
          )}

          {tab === "unit" && (
            <form onSubmit={handleCreateUnit} className="space-y-3">
              <select
                value={uCourseId}
                onChange={(e) => setUCourseId(Number(e.target.value))}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-slate-900"
              >
                {courses.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.title_uz}
                  </option>
                ))}
              </select>
              <input
                type="number"
                min={1}
                value={uNum}
                onChange={(e) => setUNum(Number(e.target.value))}
                placeholder="Unit raqami"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={uTitleUz}
                onChange={(e) => setUTitleUz(e.target.value)}
                placeholder="Unit sarlavhasi"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={uGrammarTitle}
                onChange={(e) => setUGrammarTitle(e.target.value)}
                placeholder="Grammatika mavzusi"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <textarea
                required
                rows={4}
                value={uMarkdown}
                onChange={(e) => setUMarkdown(e.target.value)}
                placeholder="Nazariya va misollar..."
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={uMistake}
                onChange={(e) => setUMistake(e.target.value)}
                placeholder="Keng tarqalgan xato haqida eslatma"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <button className="rounded-xl bg-emerald-500 px-5 py-2.5 text-xs font-bold text-white">
                Unit qo‘shish
              </button>
            </form>
          )}

          {tab === "vocab" && (
            <form onSubmit={handleCreateVocab} className="space-y-3">
              <select
                value={vUnitId}
                onChange={(e) => setVUnitId(Number(e.target.value))}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-slate-900"
              >
                {allUnits.map((u) => (
                  <option key={u.id} value={u.id}>
                    {u.courseTitle} — Unit {u.unit_number}: {u.title_uz}
                  </option>
                ))}
              </select>
              <div className="grid grid-cols-3 gap-2">
                <input
                  required
                  value={vWord}
                  onChange={(e) => setVWord(e.target.value)}
                  placeholder="Word (resilient)"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
                <input
                  value={vIpa}
                  onChange={(e) => setVIpa(e.target.value)}
                  placeholder="IPA (/rɪˈzɪl.i.ənt/)"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
                <input
                  value={vPos}
                  onChange={(e) => setVPos(e.target.value)}
                  placeholder="adj / verb / noun"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
              </div>
              <input
                required
                value={vUz}
                onChange={(e) => setVUz(e.target.value)}
                placeholder="O‘zbekcha tarjima"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <input
                required
                value={vEx}
                onChange={(e) => setVEx(e.target.value)}
                placeholder="Example sentence in English"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <button className="rounded-xl bg-emerald-500 px-5 py-2.5 text-xs font-bold text-white">
                So‘zni saqlash
              </button>
            </form>
          )}

          {tab === "question" && (
            <form onSubmit={handleCreateQuestion} className="space-y-3">
              <select
                value={qUnitId}
                onChange={(e) => setQUnitId(Number(e.target.value))}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-slate-900"
              >
                {allUnits.map((u) => (
                  <option key={u.id} value={u.id}>
                    {u.courseTitle} — Unit {u.unit_number}
                  </option>
                ))}
              </select>
              <input
                required
                value={qPrompt}
                onChange={(e) => setQPrompt(e.target.value)}
                placeholder="Savol matni"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <div className="grid grid-cols-2 gap-2">
                <input
                  required
                  value={qOptA}
                  onChange={(e) => setQOptA(e.target.value)}
                  placeholder="Variant A"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
                <input
                  required
                  value={qOptB}
                  onChange={(e) => setQOptB(e.target.value)}
                  placeholder="Variant B"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
                <input
                  required
                  value={qOptC}
                  onChange={(e) => setQOptC(e.target.value)}
                  placeholder="Variant C"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
                <input
                  required
                  value={qOptD}
                  onChange={(e) => setQOptD(e.target.value)}
                  placeholder="Variant D"
                  className="rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-sm dark:border-white/10 dark:bg-white/5"
                />
              </div>
              <select
                value={qCorrect}
                onChange={(e) => setQCorrect(Number(e.target.value))}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-slate-900"
              >
                <option value={0}>To‘g‘ri javob: A</option>
                <option value={1}>To‘g‘ri javob: B</option>
                <option value={2}>To‘g‘ri javob: C</option>
                <option value={3}>To‘g‘ri javob: D</option>
              </select>
              <input
                required
                value={qExp}
                onChange={(e) => setQExp(e.target.value)}
                placeholder="Izoh (nima uchun bu javob to‘g‘ri?)"
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-2 text-sm dark:border-white/10 dark:bg-white/5"
              />
              <button className="rounded-xl bg-emerald-500 px-5 py-2.5 text-xs font-bold text-white">
                Savolni qo‘shish
              </button>
            </form>
          )}
        </div>

        {/* Courses Management List */}
        <div className="ed-card space-y-4 rounded-2xl border border-slate-200/90 bg-white p-5 dark:border-white/[0.07] dark:bg-[#14161B] lg:col-span-2">
          <h2 className="text-sm font-bold text-slate-900 dark:text-white">Mavjud kurslar</h2>
          <div className="space-y-2.5">
            {courses.map((c) => (
              <div
                key={c.id}
                className="flex items-center justify-between rounded-xl border border-slate-100 bg-slate-50 px-3.5 py-2.5 dark:border-white/[0.06] dark:bg-white/[0.03]"
              >
                <div>
                  <div className="text-xs font-bold text-slate-900 dark:text-white">{c.title_uz}</div>
                  <div className="text-[11px] text-slate-400">
                    {c.unit_count} unit · {c.level}
                  </div>
                </div>
                <button
                  onClick={() => void handleDeleteCourse(c.id)}
                  className="rounded-lg p-1.5 text-slate-400 hover:bg-rose-500/10 hover:text-rose-400"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

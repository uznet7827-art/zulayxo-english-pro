import React, { useEffect, useRef, useState } from "react";
import {
  ArrowLeft,
  CheckCircle2,
  Clock,
  FileText,
  Flag,
  Play,
  RotateCcw,
  Trophy,
  XCircle,
} from "lucide-react";
import { api } from "../api/client";
import { useApp } from "../context/AppContext";
import type { MockExam, MockSubmitResponse, QuizQuestion } from "../types";

function formatTime(seconds: number): string {
  const m = Math.floor(seconds / 60);
  const s = seconds % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export const MockExamsPage: React.FC<{ initialMockId?: number }> = ({ initialMockId }) => {
  const { lang, t, user, notify, refreshUser } = useApp();
  const [mocks, setMocks] = useState<MockExam[]>([]);
  const [activeMock, setActiveMock] = useState<MockExam | null>(null);
  const [questions, setQuestions] = useState<QuizQuestion[]>([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [flagged, setFlagged] = useState<Record<number, boolean>>({});
  const [secondsLeft, setSecondsLeft] = useState(0);
  const [totalDuration, setTotalDuration] = useState(0);
  const [result, setResult] = useState<MockSubmitResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);

  const answersRef = useRef(answers);
  answersRef.current = answers;

  useEffect(() => {
    let active = true;
    (async () => {
      setLoading(true);
      try {
        const res = await api.getMocks();
        if (active) setMocks(res.mocks);
        if (initialMockId && active) {
          await startMock(initialMockId);
        }
      } finally {
        if (active) setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, [initialMockId]);

  const startMock = async (mockId: number) => {
    try {
      const res = await api.getMockDetail(mockId);
      const m = res.mock;
      setActiveMock(m);
      setQuestions(m.questions || []);
      setCurrentIdx(0);
      setAnswers({});
      setFlagged({});
      setResult(null);
      const secs = (m.duration_minutes || 15) * 60;
      setSecondsLeft(secs);
      setTotalDuration(secs);
    } catch (err) {
      notify(err instanceof Error ? err.message : "Mock yuklanmadi", "error");
    }
  };

  useEffect(() => {
    if (!activeMock || result) return;
    if (secondsLeft <= 0) return;
    const timer = window.setInterval(() => {
      setSecondsLeft((prev) => {
        if (prev <= 1) {
          window.clearInterval(timer);
          void handleSubmit();
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(timer);
  }, [activeMock?.id, result]);

  const handleSubmit = async () => {
    if (!activeMock || submitting) return;
    setSubmitting(true);
    try {
      const elapsed = Math.max(1, totalDuration - secondsLeft);
      const res = await api.submitMock(activeMock.id, answersRef.current, elapsed);
      setResult(res);
      if (res.saved) {
        await refreshUser();
      }
      notify(`${res.estimated_band} • ${res.score}/${res.total}`, "success");
    } catch (err) {
      notify(err instanceof Error ? err.message : "Tekshirishda xato", "error");
    } finally {
      setSubmitting(false);
    }
  };

  const retryWrongOnly = () => {
    if (!result || !activeMock) return;
    const wrongIds = new Set(result.review.filter((r) => !r.is_correct).map((r) => r.question_id));
    const filtered = (activeMock.questions || []).filter((q) => wrongIds.has(q.id));
    if (filtered.length === 0) return;
    setQuestions(filtered);
    setAnswers({});
    setFlagged({});
    setCurrentIdx(0);
    setResult(null);
    const secs = Math.max(180, filtered.length * 90);
    setSecondsLeft(secs);
    setTotalDuration(secs);
  };

  if (loading && !activeMock) {
    return <div className="py-12 text-center text-sm text-slate-400">Yuklanmoqda...</div>;
  }

  if (activeMock && result) {
    const wrongCount = result.review.filter((r) => !r.is_correct).length;
    return (
      <div className="space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <button
            onClick={() => {
              setActiveMock(null);
              setResult(null);
            }}
            className="inline-flex items-center gap-2 rounded-xl border border-slate-200 bg-white px-3.5 py-2 text-xs font-bold text-slate-700 dark:border-white/10 dark:bg-[#14161B] dark:text-slate-200"
          >
            <ArrowLeft className="h-4 w-4" />
            {t.mock.allMocks}
          </button>
          {wrongCount > 0 && (
            <button
              onClick={retryWrongOnly}
              className="inline-flex items-center gap-2 rounded-xl bg-amber-500 px-4 py-2 text-xs font-bold text-slate-950 hover:bg-amber-400"
            >
              <RotateCcw className="h-4 w-4" />
              {t.mock.retryWrongOnly} ({wrongCount})
            </button>
          )}
        </div>

        <div className="ed-card rounded-3xl border border-slate-200/90 bg-white p-6 dark:border-white/[0.08] dark:bg-[#14161B] sm:p-8">
          <div className="flex flex-col justify-between gap-6 sm:flex-row sm:items-center">
            <div>
              <div className="inline-flex items-center gap-2 rounded-full bg-emerald-500/12 px-3 py-1 text-xs font-bold text-emerald-500">
                <Trophy className="h-3.5 w-3.5" />
                {t.mock.reviewTitle}
              </div>
              <h2 className="mt-3 text-3xl font-extrabold tracking-tight text-slate-900 dark:text-white">
                {result.estimated_band}
              </h2>
              <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
                {lang === "uz" ? result.mock_title_uz : result.mock_title_en}
              </p>
              {!user && (
                <p className="mt-2 text-xs font-medium text-amber-500">
                  Eslatma: natijani profilga saqlash uchun tizimga kiring.
                </p>
              )}
            </div>
            <div className="grid grid-cols-3 gap-3 text-center">
              <div className="rounded-2xl border border-slate-200/70 bg-slate-50 px-4 py-3 dark:border-white/[0.06] dark:bg-white/[0.03]">
                <div className="font-mono text-2xl font-extrabold text-emerald-500">
                  {result.score}/{result.total}
                </div>
                <div className="text-[11px] text-slate-400">To‘g‘ri</div>
              </div>
              <div className="rounded-2xl border border-slate-200/70 bg-slate-50 px-4 py-3 dark:border-white/[0.06] dark:bg-white/[0.03]">
                <div className="font-mono text-2xl font-extrabold text-sky-500">
                  {result.percentage}%
                </div>
                <div className="text-[11px] text-slate-400">Foiz</div>
              </div>
              <div className="rounded-2xl border border-slate-200/70 bg-slate-50 px-4 py-3 dark:border-white/[0.06] dark:bg-white/[0.03]">
                <div className="font-mono text-2xl font-extrabold text-amber-500">
                  +{result.xp_earned}
                </div>
                <div className="text-[11px] text-slate-400">XP</div>
              </div>
            </div>
          </div>
        </div>

        <div className="space-y-3.5">
          {result.review.map((item, idx) => (
            <div
              key={item.question_id}
              className={`rounded-2xl border p-5 ${
                item.is_correct
                  ? "border-emerald-500/25 bg-emerald-500/[0.04]"
                  : "border-rose-500/30 bg-rose-500/[0.05]"
              }`}
            >
              <div className="mb-2 flex items-center justify-between">
                <span className="inline-flex items-center gap-2 text-xs font-bold">
                  {item.is_correct ? (
                    <CheckCircle2 className="h-4 w-4 text-emerald-500" />
                  ) : (
                    <XCircle className="h-4 w-4 text-rose-500" />
                  )}
                  Savol #{idx + 1}
                </span>
                <span className="rounded-md bg-slate-200/80 px-2 py-0.5 text-[11px] font-semibold text-slate-700 dark:bg-white/10 dark:text-slate-300">
                  {item.topic_tag}
                </span>
              </div>
              <p className="text-sm font-bold text-slate-900 dark:text-white">{item.prompt}</p>

              <div className="mt-3 grid gap-2 text-xs sm:grid-cols-2">
                <div className="rounded-xl border border-slate-200/80 bg-white/70 p-2.5 dark:border-white/10 dark:bg-black/25">
                  <span className="text-slate-400">{t.mock.yourAnswer}: </span>
                  <span className={item.is_correct ? "font-bold text-emerald-500" : "font-bold text-rose-400"}>
                    {item.selected_index !== null && item.selected_index !== undefined
                      ? item.options[item.selected_index]
                      : t.mock.unanswered}
                  </span>
                </div>
                <div className="rounded-xl border border-emerald-500/25 bg-emerald-500/10 p-2.5">
                  <span className="text-emerald-500">{t.mock.correctAnswer}: </span>
                  <span className="font-bold text-emerald-400">
                    {item.options[item.correct_index]}
                  </span>
                </div>
              </div>

              <div className="mt-3 rounded-xl bg-white/80 p-3 text-xs leading-relaxed text-slate-700 dark:bg-white/[0.04] dark:text-slate-200">
                {lang === "uz" ? item.explanation_uz : item.explanation_en}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (activeMock && questions.length > 0) {
    const q = questions[currentIdx];
    const hasPassage = Boolean(q.passage_text);
    const timePercent = totalDuration > 0 ? Math.round((secondsLeft / totalDuration) * 100) : 100;

    return (
      <div className="space-y-4">
        <div className="ed-card overflow-hidden rounded-2xl border border-slate-200/90 bg-white dark:border-white/[0.08] dark:bg-[#14161B]">
          <div className="flex flex-wrap items-center justify-between gap-3 px-4 py-3.5">
            <div className="flex items-center gap-3">
              <button
                onClick={() => setActiveMock(null)}
                className="rounded-xl border border-slate-200 p-2 text-slate-500 hover:bg-slate-50 dark:border-white/10 dark:hover:bg-white/5"
              >
                <ArrowLeft className="h-4 w-4" />
              </button>
              <div>
                <div className="text-sm font-bold text-slate-900 dark:text-white">
                  {lang === "uz" ? activeMock.title_uz : activeMock.title_en}
                </div>
                <div className="font-mono text-xs text-slate-400">
                  Question {currentIdx + 1} of {questions.length}
                </div>
              </div>
            </div>

            <div className="flex items-center gap-3">
              <div
                className={`flex items-center gap-1.5 rounded-xl px-3.5 py-2 font-mono text-sm font-bold ${
                  secondsLeft < 60
                    ? "bg-rose-500/15 text-rose-400"
                    : "bg-sky-500/12 text-sky-500"
                }`}
              >
                <Clock className="h-4 w-4" />
                {formatTime(secondsLeft)}
              </div>
              <button
                disabled={submitting}
                onClick={handleSubmit}
                className="rounded-xl bg-emerald-500 px-4 py-2 text-xs font-bold text-slate-950 hover:bg-emerald-400"
              >
                {submitting ? "..." : t.mock.submitExam}
              </button>
            </div>
          </div>
          <div className="h-1 bg-slate-100 dark:bg-white/[0.06]">
            <div
              className="h-full bg-gradient-to-r from-sky-500 to-emerald-400 transition-all duration-1000"
              style={{ width: `${timePercent}%` }}
            />
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          {questions.map((item, idx) => {
            const isAnswered = answers[item.id] !== undefined;
            const isFlagged = flagged[item.id];
            const isCurrent = idx === currentIdx;
            return (
              <button
                key={item.id}
                onClick={() => setCurrentIdx(idx)}
                className={`relative flex h-9 w-9 items-center justify-center rounded-xl font-mono text-xs font-bold transition ${
                  isCurrent
                    ? "bg-sky-500 text-slate-950 ring-2 ring-sky-400/40"
                    : isAnswered
                      ? "border border-emerald-500/30 bg-emerald-500/15 text-emerald-400"
                      : "border border-slate-200 bg-white text-slate-600 dark:border-white/10 dark:bg-[#14161B] dark:text-slate-300"
                }`}
              >
                {idx + 1}
                {isFlagged && (
                  <span className="absolute -right-1 -top-1 h-2.5 w-2.5 rounded-full bg-amber-400" />
                )}
              </button>
            );
          })}
        </div>

        <div className={`grid gap-5 ${hasPassage ? "lg:grid-cols-2" : ""}`}>
          {hasPassage && (
            <div className="ed-card max-h-[62vh] overflow-y-auto rounded-2xl border border-slate-200/90 bg-white p-6 dark:border-white/[0.08] dark:bg-[#14161B]">
              <div className="mb-3 flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-sky-500">
                <FileText className="h-4 w-4" />
                {q.passage_title}
              </div>
              <p className="max-w-[65ch] text-[15px] leading-8 text-slate-700 dark:text-slate-200">
                {q.passage_text}
              </p>
            </div>
          )}

          <div className="ed-card flex flex-col justify-between rounded-2xl border border-slate-200/90 bg-white p-6 dark:border-white/[0.08] dark:bg-[#14161B]">
            <div>
              <div className="mb-4 flex items-center justify-between">
                <span className="rounded-lg bg-sky-500/12 px-2.5 py-1 text-xs font-bold text-sky-500">
                  {q.topic_tag}
                </span>
                <button
                  onClick={() => setFlagged((prev) => ({ ...prev, [q.id]: !prev[q.id] }))}
                  className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-1 text-xs font-semibold ${
                    flagged[q.id]
                      ? "bg-amber-500/15 text-amber-400"
                      : "text-slate-400 hover:bg-slate-100 dark:hover:bg-white/5"
                  }`}
                >
                  <Flag className="h-3.5 w-3.5" />
                  {lang === "uz" ? "Belgilash" : "Flag"}
                </button>
              </div>

              <h3 className="mb-5 text-base font-bold leading-relaxed text-slate-900 dark:text-white">
                {currentIdx + 1}. {q.prompt}
              </h3>

              <div className="space-y-2.5">
                {q.options.map((opt, idx) => {
                  const selected = answers[q.id] === idx;
                  return (
                    <button
                      key={idx}
                      onClick={() => setAnswers((prev) => ({ ...prev, [q.id]: idx }))}
                      className={`flex w-full items-center gap-3 rounded-xl border px-4 py-3 text-left text-sm font-semibold transition ${
                        selected
                          ? "border-sky-500 bg-sky-500/12 text-sky-500"
                          : "border-slate-200 text-slate-700 hover:border-slate-300 dark:border-white/10 dark:text-slate-200 dark:hover:bg-white/[0.04]"
                      }`}
                    >
                      <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-lg border border-current font-mono text-xs font-bold">
                        {String.fromCharCode(65 + idx)}
                      </span>
                      <span>{opt}</span>
                    </button>
                  );
                })}
              </div>
            </div>

            <div className="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 dark:border-white/[0.06]">
              <button
                disabled={currentIdx === 0}
                onClick={() => setCurrentIdx((i) => Math.max(0, i - 1))}
                className="rounded-xl border border-slate-200 px-4 py-2 text-xs font-bold disabled:opacity-40 dark:border-white/10"
              >
                ← Oldingi
              </button>
              {currentIdx < questions.length - 1 ? (
                <button
                  onClick={() => setCurrentIdx((i) => i + 1)}
                  className="rounded-xl bg-sky-500 px-5 py-2 text-xs font-bold text-slate-950 hover:bg-sky-400"
                >
                  Keyingi →
                </button>
              ) : (
                <button
                  onClick={handleSubmit}
                  className="rounded-xl bg-emerald-500 px-5 py-2 text-xs font-bold text-slate-950 hover:bg-emerald-400"
                >
                  {t.mock.submitExam}
                </button>
              )}
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-extrabold tracking-tight text-slate-900 dark:text-white">
          {t.mock.title}
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400">{t.mock.subtitle}</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        {mocks.map((m) => (
          <div
            key={m.id}
            className="ed-card flex flex-col justify-between rounded-3xl border border-slate-200/80 bg-white p-6 dark:border-white/[0.05] dark:bg-[#14161B]"
          >
            <div>
              <div className="mb-3 flex items-center justify-between">
                <span className="rounded-full bg-sky-500/12 px-3 py-1 text-xs font-semibold text-sky-500 dark:text-[#8AB4F8]">
                  {m.exam_type} · {m.level}
                </span>
                <span className="flex items-center gap-1.5 font-mono text-xs text-slate-400">
                  <Clock className="h-3.5 w-3.5" /> {m.duration_minutes} {t.mock.minutes}
                </span>
              </div>
              <h2 className="text-lg font-bold tracking-tight text-slate-900 dark:text-white">
                {lang === "uz" ? m.title_uz : m.title_en}
              </h2>
              <p className="mt-1.5 text-xs leading-relaxed text-slate-500 dark:text-[#9AA0A6]">
                {lang === "uz" ? m.description_uz : m.description_en}
              </p>
            </div>
            <div className="mt-6 flex items-center justify-between border-t border-slate-100 pt-4 dark:border-white/[0.06]">
              <span className="font-mono text-xs font-semibold text-slate-500">
                {m.question_count} {t.mock.questions}
              </span>
              <button
                onClick={() => void startMock(m.id)}
                className="inline-flex items-center gap-2 rounded-full bg-slate-900 px-5 py-2.5 text-xs font-semibold text-white transition hover:bg-sky-600 dark:bg-[#8AB4F8] dark:text-[#0B0C0F] dark:hover:bg-[#A8C7FA]"
              >
                <Play className="h-3.5 w-3.5" />
                {t.mock.startExam}
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

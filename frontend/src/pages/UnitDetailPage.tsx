import React, { useEffect, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  BookOpenCheck,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  HelpCircle,
  RotateCcw,
  Sparkles,
  Volume2,
  XCircle,
} from "lucide-react";
import { api } from "../api/client";
import { useApp } from "../context/AppContext";
import type { UnitDetail, VocabularyWord } from "../types";

type UnitTab = "theory" | "vocab" | "quiz";

function speakWord(text: string) {
  if (!("speechSynthesis" in window)) return;
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = "en-GB";
  utter.rate = 0.92;
  window.speechSynthesis.speak(utter);
}

function renderInlineMarkdown(text: string): React.ReactNode[] {
  const tokens = text.split(/(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g);
  return tokens.map((token, idx) => {
    if (token.startsWith("**") && token.endsWith("**")) {
      return (
        <strong key={idx} className="font-bold text-slate-900 dark:text-white">
          {renderInlineMarkdown(token.slice(2, -2))}
        </strong>
      );
    }
    if (token.startsWith("*") && token.endsWith("*")) {
      return (
        <em key={idx} className="italic text-sky-600 dark:text-sky-300">
          {token.slice(1, -1)}
        </em>
      );
    }
    if (token.startsWith("`") && token.endsWith("`")) {
      return (
        <code
          key={idx}
          className="rounded-md bg-slate-100 px-1.5 py-0.5 font-mono text-xs font-semibold text-sky-600 dark:bg-white/10 dark:text-sky-300"
        >
          {token.slice(1, -1)}
        </code>
      );
    }
    return <React.Fragment key={idx}>{token}</React.Fragment>;
  });
}

export const UnitDetailPage: React.FC<{ unitId: number }> = ({ unitId }) => {
  const { t, lang, user, navigate, notify, refreshUser } = useApp();
  const [unit, setUnit] = useState<UnitDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [tab, setTab] = useState<UnitTab>("theory");

  const [cardIndex, setCardIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);

  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [quizResult, setQuizResult] = useState<Awaited<ReturnType<typeof api.submitUnitQuiz>> | null>(null);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    let active = true;
    (async () => {
      setLoading(true);
      setQuizResult(null);
      setAnswers({});
      setCardIndex(0);
      setFlipped(false);
      try {
        const res = await api.getUnit(unitId);
        if (active) setUnit(res.unit);
      } finally {
        if (active) setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, [unitId, user?.id]);

  // Keyboard navigation in Flashcard tab
  useEffect(() => {
    if (tab !== "vocab" || !unit?.vocabulary.length) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      if (e.code === "Space") {
        e.preventDefault();
        setFlipped((f) => !f);
      } else if (e.code === "ArrowRight") {
        setFlipped(false);
        setCardIndex((i) => Math.min(unit.vocabulary.length - 1, i + 1));
      } else if (e.code === "ArrowLeft") {
        setFlipped(false);
        setCardIndex((i) => Math.max(0, i - 1));
      } else if (e.key.toLowerCase() === "s") {
        const w = unit.vocabulary[cardIndex];
        if (w) speakWord(w.word);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [tab, unit, cardIndex]);

  if (loading) {
    return <div className="py-12 text-center text-sm text-slate-400">Unit yuklanmoqda...</div>;
  }
  if (!unit) {
    return <div className="py-12 text-center text-sm text-rose-400">Unit topilmadi</div>;
  }

  const currentWord: VocabularyWord | undefined = unit.vocabulary[cardIndex];

  const handleMastery = async (wordId: number, status: "learning" | "mastered") => {
    setUnit((prev) =>
      prev
        ? {
            ...prev,
            vocabulary: prev.vocabulary.map((w) => (w.id === wordId ? { ...w, mastery: status } : w)),
          }
        : prev
    );
    if (user) {
      try {
        await api.updateWordMastery(wordId, status);
        void refreshUser();
      } catch {
        // Offline safe
      }
    }
    setFlipped(false);
    if (cardIndex < unit.vocabulary.length - 1) {
      setCardIndex((i) => i + 1);
    }
  };

  const handleQuizSubmit = async () => {
    setSubmitting(true);
    try {
      const res = await api.submitUnitQuiz(unit.id, answers);
      setQuizResult(res);
      if (res.saved) {
        await refreshUser();
      }
      notify(
        `${res.score}/${res.total} (${res.percentage}%)`,
        res.percentage >= 60 ? "success" : "info"
      );
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xatolik", "error");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <button
          onClick={() => navigate({ page: "courses", courseId: unit.course_id })}
          className="inline-flex items-center gap-2 rounded-xl border border-slate-200 bg-white px-3.5 py-2 text-xs font-bold text-slate-700 hover:bg-slate-50 dark:border-white/[0.08] dark:bg-[#14161B] dark:text-slate-300"
        >
          <ArrowLeft className="h-4 w-4" />
          {t.unit.backToCourses}
        </button>
        {unit.course && (
          <span className="rounded-lg border border-sky-500/20 bg-sky-500/10 px-3 py-1 font-mono text-xs font-bold text-sky-500">
            {lang === "uz" ? unit.course.title_uz : unit.course.title_en} · Unit {unit.unit_number}
          </span>
        )}
      </div>

      {/* Studio Unit Header + Segmented Tabs */}
      <div className="ed-card rounded-3xl border border-slate-200/80 bg-white p-6 dark:border-white/[0.05] dark:bg-[#14161B]">
        <h1 className="text-2xl font-bold tracking-tight text-slate-900 dark:text-white">
          {lang === "uz" ? unit.title_uz : unit.title_en}
        </h1>
        <p className="mt-1 text-xs text-slate-500 dark:text-[#9AA0A6]">
          {lang === "uz" ? unit.summary_uz : unit.summary_en}
        </p>

        <div className="mt-5 inline-flex flex-wrap gap-1 rounded-full border border-slate-200/80 bg-slate-100/80 p-1 dark:border-white/[0.06] dark:bg-[#0B0C0F]">
          {[
            { id: "theory" as const, label: t.unit.tabTheory, icon: BookOpenCheck },
            { id: "vocab" as const, label: `${t.unit.tabVocab} (${unit.vocabulary.length})`, icon: Sparkles },
            { id: "quiz" as const, label: `${t.unit.tabQuiz} (${unit.questions.length})`, icon: HelpCircle },
          ].map((item) => (
            <button
              key={item.id}
              onClick={() => setTab(item.id)}
              className={`inline-flex items-center gap-2 rounded-full px-4 py-2 text-xs font-semibold transition ${
                tab === item.id
                  ? "bg-white text-sky-600 shadow-sm dark:bg-[#1E293B] dark:text-[#8AB4F8]"
                  : "text-slate-600 hover:text-slate-900 dark:text-[#9AA0A6] dark:hover:text-white"
              }`}
            >
              <item.icon className="h-3.5 w-3.5" />
              {item.label}
            </button>
          ))}
        </div>
      </div>

      {/* Tab 1: Grammar Studio */}
      {tab === "theory" && (
        <div className="grid gap-5 lg:grid-cols-12">
          <div className="ed-card rounded-3xl border border-slate-200/80 bg-white p-6 dark:border-white/[0.05] dark:bg-[#14161B] lg:col-span-8 sm:p-7">
            <div className="mb-4 inline-flex items-center gap-2 rounded-lg bg-sky-500/10 px-2.5 py-1 text-[11px] font-bold uppercase tracking-wider text-sky-500">
              Grammar Focus
            </div>
            <h2 className="mb-5 text-lg font-extrabold tracking-tight text-slate-900 dark:text-white">
              {unit.grammar_title}
            </h2>
            <div className="max-w-[68ch] space-y-3 text-[14.5px] leading-7 text-slate-700 dark:text-slate-300">
              {unit.grammar_markdown.split("\n").map((line, idx) => {
                const trimmed = line.trim();
                if (trimmed.startsWith("### ")) {
                  return (
                    <h3 key={idx} className="pt-3 text-base font-extrabold text-slate-900 dark:text-white">
                      {renderInlineMarkdown(trimmed.slice(4))}
                    </h3>
                  );
                }
                if (trimmed.startsWith("> ")) {
                  return (
                    <blockquote
                      key={idx}
                      className="rounded-r-xl border-l-4 border-sky-500 bg-sky-500/10 px-4 py-3 text-sm text-slate-800 dark:text-slate-200"
                    >
                      {renderInlineMarkdown(trimmed.slice(2))}
                    </blockquote>
                  );
                }
                if (trimmed.startsWith("- ")) {
                  return (
                    <div key={idx} className="flex items-start gap-2.5 pl-2">
                      <span className="mt-2.5 h-1.5 w-1.5 shrink-0 rounded-full bg-sky-400" />
                      <span>{renderInlineMarkdown(trimmed.slice(2))}</span>
                    </div>
                  );
                }
                if (!trimmed) return <div key={idx} className="h-1" />;
                return <p key={idx}>{renderInlineMarkdown(trimmed)}</p>;
              })}
            </div>
          </div>

          <div className="space-y-4 lg:col-span-4">
            <div className="rounded-2xl border border-amber-500/30 bg-amber-500/10 p-5">
              <div className="flex items-start gap-3">
                <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-amber-400" />
                <div>
                  <h3 className="text-sm font-extrabold text-amber-500">{t.unit.commonMistake}</h3>
                  <p className="mt-1.5 text-xs leading-relaxed text-slate-700 dark:text-amber-100/90">
                    {renderInlineMarkdown(unit.common_mistake_uz)}
                  </p>
                </div>
              </div>
            </div>

            <div className="ed-card rounded-2xl border border-slate-200/90 bg-white p-5 dark:border-white/[0.07] dark:bg-[#14161B]">
              <div className="text-xs font-bold uppercase tracking-wider text-slate-400">
                {lang === "uz" ? "Keyingi qadam" : "Next Step"}
              </div>
              <p className="mt-1.5 text-xs leading-relaxed text-slate-500 dark:text-slate-400">
                {lang === "uz"
                  ? "Qoidalarni ko‘rib chiqqaningizdan so‘ng lug‘at kartochkalari va unit testini ishlang."
                  : "Practice the unit flashcards and complete the quiz to earn XP."}
              </p>
              <div className="mt-4 flex gap-2">
                <button
                  onClick={() => setTab("vocab")}
                  className="flex-1 rounded-xl border border-slate-200 py-2 text-xs font-bold text-slate-700 hover:bg-slate-50 dark:border-white/10 dark:text-slate-200"
                >
                  Flashcards
                </button>
                <button
                  onClick={() => setTab("quiz")}
                  className="flex-1 rounded-xl bg-sky-500 py-2 text-xs font-bold text-slate-950 hover:bg-sky-400"
                >
                  Quiz →
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Tab 2: Tactile 3D Flashcards */}
      {tab === "vocab" && (
        <div className="space-y-6">
          {currentWord && (
            <div className="mx-auto max-w-xl space-y-4">
              <div className="flex items-center justify-between text-xs text-slate-400">
                <div className="flex items-center gap-1.5">
                  {unit.vocabulary.map((w, idx) => (
                    <button
                      key={w.id}
                      onClick={() => {
                        setFlipped(false);
                        setCardIndex(idx);
                      }}
                      className={`h-2 rounded-full transition-all ${
                        idx === cardIndex
                          ? "w-6 bg-sky-500"
                          : w.mastery === "mastered"
                            ? "w-2 bg-emerald-500"
                            : "w-2 bg-slate-300 dark:bg-white/15"
                      }`}
                    />
                  ))}
                </div>
                <span
                  className={`rounded-full px-2.5 py-0.5 font-semibold ${
                    currentWord.mastery === "mastered"
                      ? "bg-emerald-500/15 text-emerald-400"
                      : "bg-sky-500/15 text-sky-400"
                  }`}
                >
                  {currentWord.mastery === "mastered" ? t.unit.mastered : t.unit.learning}
                </span>
              </div>

              <div
                onClick={() => setFlipped((f) => !f)}
                className="perspective-1000 h-72 cursor-pointer"
              >
                <div
                  className={`preserve-3d relative h-full w-full transition-transform duration-500 ${
                    flipped ? "rotate-y-180" : ""
                  }`}
                >
                  <div className="ed-card backface-hidden absolute inset-0 flex flex-col items-center justify-center rounded-3xl border border-slate-200/90 bg-white p-6 text-center dark:border-white/[0.08] dark:bg-[#14161B]">
                    <span className="rounded-lg bg-sky-500/12 px-2.5 py-1 font-mono text-xs font-bold text-sky-500">
                      {currentWord.part_of_speech}
                    </span>
                    <h3 className="mt-4 text-3xl font-extrabold tracking-tight text-slate-900 dark:text-white">
                      {currentWord.word}
                    </h3>
                    <div className="mt-1.5 font-mono text-sm text-slate-400">{currentWord.ipa}</div>
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        speakWord(currentWord.word);
                      }}
                      className="mt-4 inline-flex items-center gap-1.5 rounded-xl border border-slate-200 px-3.5 py-1.5 text-xs font-bold text-slate-700 hover:bg-slate-50 dark:border-white/10 dark:text-slate-200 dark:hover:bg-white/[0.06]"
                    >
                      <Volume2 className="h-4 w-4 text-sky-500" />
                      {t.unit.listen} (S)
                    </button>
                    <p className="mt-5 text-[11px] text-slate-400">{t.unit.flipHint} (Space)</p>
                  </div>

                  <div className="ed-card backface-hidden rotate-y-180 absolute inset-0 flex flex-col justify-between rounded-3xl border border-emerald-500/35 bg-white p-6 dark:bg-[#111A24]">
                    <div>
                      <div className="font-mono text-xs font-bold uppercase tracking-wider text-emerald-400">
                        {currentWord.word} ({currentWord.part_of_speech})
                      </div>
                      <div className="mt-2 text-2xl font-extrabold text-slate-900 dark:text-white">
                        {currentWord.translation_uz}
                      </div>
                      <div className="mt-1.5 text-xs text-slate-500 dark:text-slate-400">
                        {currentWord.definition_en}
                      </div>
                    </div>

                    <div className="rounded-2xl border border-slate-200/70 bg-slate-50 p-3.5 dark:border-white/[0.06] dark:bg-white/[0.03]">
                      <div className="text-xs font-semibold text-slate-800 dark:text-slate-100">
                        “{currentWord.example_en}”
                      </div>
                      <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                        {currentWord.example_uz}
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <div className="flex items-center justify-between gap-3">
                <button
                  onClick={() => {
                    setFlipped(false);
                    setCardIndex((i) => Math.max(0, i - 1));
                  }}
                  disabled={cardIndex === 0}
                  className="rounded-xl border border-slate-200 bg-white p-2.5 text-slate-500 disabled:opacity-40 dark:border-white/10 dark:bg-[#14161B]"
                >
                  <ChevronLeft className="h-5 w-5" />
                </button>

                <div className="flex flex-1 gap-2">
                  <button
                    onClick={() => void handleMastery(currentWord.id, "learning")}
                    className="flex-1 rounded-xl border border-amber-500/30 bg-amber-500/10 py-2.5 text-xs font-bold text-amber-500 hover:bg-amber-500/20"
                  >
                    {t.unit.reviewWord}
                  </button>
                  <button
                    onClick={() => void handleMastery(currentWord.id, "mastered")}
                    className="flex-1 rounded-xl bg-emerald-500 py-2.5 text-xs font-bold text-slate-950 hover:bg-emerald-400"
                  >
                    {t.unit.knowWord} ✓
                  </button>
                </div>

                <button
                  onClick={() => {
                    setFlipped(false);
                    setCardIndex((i) => Math.min(unit.vocabulary.length - 1, i + 1));
                  }}
                  disabled={cardIndex === unit.vocabulary.length - 1}
                  className="rounded-xl border border-slate-200 bg-white p-2.5 text-slate-500 disabled:opacity-40 dark:border-white/10 dark:bg-[#14161B]"
                >
                  <ChevronRight className="h-5 w-5" />
                </button>
              </div>
            </div>
          )}

          <div className="grid gap-3 md:grid-cols-2">
            {unit.vocabulary.map((w) => (
              <div
                key={w.id}
                className="ed-card flex items-start justify-between gap-3 rounded-2xl border border-slate-200/90 bg-white p-4 dark:border-white/[0.07] dark:bg-[#14161B]"
              >
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-bold text-slate-900 dark:text-white">{w.word}</span>
                    <span className="font-mono text-xs text-slate-400">{w.ipa}</span>
                  </div>
                  <div className="mt-0.5 text-xs font-semibold text-emerald-500">{w.translation_uz}</div>
                  <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">{w.example_en}</div>
                </div>
                <button
                  onClick={() => speakWord(w.word)}
                  className="rounded-lg p-2 text-sky-500 hover:bg-sky-500/10"
                >
                  <Volume2 className="h-4 w-4" />
                </button>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Tab 3: Unit Quiz */}
      {tab === "quiz" && (
        <div className="space-y-4">
          {!quizResult ? (
            <>
              {unit.questions.map((q, idx) => (
                <div
                  key={q.id}
                  className="ed-card rounded-2xl border border-slate-200/90 bg-white p-5 dark:border-white/[0.07] dark:bg-[#14161B]"
                >
                  <div className="mb-2 flex items-center justify-between text-xs text-slate-400">
                    <span className="font-mono font-bold">SAVOL #{idx + 1}</span>
                    <span className="rounded-md bg-sky-500/10 px-2 py-0.5 font-semibold text-sky-500">
                      {q.topic_tag}
                    </span>
                  </div>
                  <p className="mb-4 text-sm font-bold text-slate-900 dark:text-white">{q.prompt}</p>
                  <div className="grid gap-2.5 sm:grid-cols-2">
                    {q.options.map((opt, optIdx) => {
                      const selected = answers[q.id] === optIdx;
                      return (
                        <button
                          key={optIdx}
                          onClick={() => setAnswers((prev) => ({ ...prev, [q.id]: optIdx }))}
                          className={`flex items-center gap-2.5 rounded-xl border px-4 py-3 text-left text-xs font-semibold transition ${
                            selected
                              ? "border-sky-500 bg-sky-500/12 text-sky-500"
                              : "border-slate-200 text-slate-700 hover:border-slate-300 dark:border-white/[0.08] dark:text-slate-200 dark:hover:bg-white/[0.04]"
                          }`}
                        >
                          <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-lg border border-current font-mono text-[11px] font-bold">
                            {String.fromCharCode(65 + optIdx)}
                          </span>
                          <span>{opt}</span>
                        </button>
                      );
                    })}
                  </div>
                </div>
              ))}
              <button
                disabled={submitting}
                onClick={handleQuizSubmit}
                className="w-full rounded-2xl bg-slate-900 py-3.5 text-sm font-bold text-white transition hover:bg-sky-600 dark:bg-sky-500 dark:text-slate-950 dark:hover:bg-sky-400"
              >
                {submitting ? "..." : t.unit.submitQuiz}
              </button>
            </>
          ) : (
            <div className="space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-emerald-500/30 bg-emerald-500/10 p-6">
                <div>
                  <div className="text-xs font-bold uppercase text-emerald-400">Natija</div>
                  <div className="mt-1 font-mono text-3xl font-extrabold text-slate-900 dark:text-white">
                    {quizResult.score}/{quizResult.total} ({quizResult.percentage}%)
                  </div>
                  {quizResult.xp_earned > 0 && (
                    <div className="mt-1 text-xs font-semibold text-emerald-400">
                      +{quizResult.xp_earned} XP qo‘shildi!
                    </div>
                  )}
                </div>
                <button
                  onClick={() => {
                    setQuizResult(null);
                    setAnswers({});
                  }}
                  className="inline-flex items-center gap-2 rounded-xl bg-white px-4 py-2.5 text-xs font-bold text-slate-900 shadow dark:bg-[#14161B] dark:text-white"
                >
                  <RotateCcw className="h-4 w-4" />
                  {t.unit.retryQuiz}
                </button>
              </div>

              {quizResult.details.map((d, idx) => (
                <div
                  key={d.question_id}
                  className={`rounded-2xl border p-5 ${
                    d.is_correct
                      ? "border-emerald-500/25 bg-emerald-500/5"
                      : "border-rose-500/25 bg-rose-500/5"
                  }`}
                >
                  <div className="flex items-start gap-2.5">
                    {d.is_correct ? (
                      <CheckCircle2 className="mt-0.5 h-5 w-5 shrink-0 text-emerald-500" />
                    ) : (
                      <XCircle className="mt-0.5 h-5 w-5 shrink-0 text-rose-500" />
                    )}
                    <div className="space-y-2 text-sm">
                      <div className="font-bold text-slate-900 dark:text-white">
                        #{idx + 1}. {d.prompt}
                      </div>
                      <div className="text-xs text-slate-600 dark:text-slate-300">
                        <span className="font-semibold">{t.mock.correctAnswer}:</span>{" "}
                        {d.options[d.correct_index]}
                      </div>
                      <div className="rounded-xl bg-white/80 p-3 text-xs text-slate-700 dark:bg-black/25 dark:text-slate-200">
                        {lang === "uz" ? d.explanation_uz : d.explanation_en}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

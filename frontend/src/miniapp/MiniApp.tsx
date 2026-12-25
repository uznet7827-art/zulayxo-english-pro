import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  Award,
  BarChart3,
  BookOpen,
  Brain,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  Crown,
  FileSpreadsheet,
  FileText,
  Flame,
  Gamepad2,
  Layers,
  Moon,
  Play,
  Plus,
  RefreshCw,
  RotateCcw,
  Search,
  Sparkles,
  Sun,
  Trash2,
  Trophy,
  Upload,
  Volume2,
  XCircle,
  Zap,
} from "lucide-react";
import { BrandLogo } from "../components/BrandLogo";
import { useApp } from "../context/AppContext";
import {
  type BootstrapPayload,
  type DictionaryLookupResponse,
  type EnglishCardItem,
  type QuizQuestionItem,
  type QuizSessionPayload,
  type SrsWordItem,
  downloadCertificate,
  fetchPronunciation,
  miniappApi,
  openExternal,
  triggerHaptic,
} from "./miniappApi";

type MiniTab = "home" | "errors" | "vocab" | "studio" | "radar";
type VocabSubTab = "srs" | "dict" | "cards";

const MINI_GAME_FALLBACK_PAIRS: Array<{ id: number; en: string; uz: string }> = [
  { id: 1, en: "achieve", uz: "erishmoq" },
  { id: 2, en: "fluent", uz: "ravon" },
  { id: 3, en: "improve", uz: "yaxshilamoq" },
  { id: 4, en: "consistent", uz: "izchil" },
  { id: 5, en: "courage", uz: "jasorat" },
  { id: 6, en: "clarify", uz: "aniqlashtirmoq" },
  { id: 7, en: "reliable", uz: "ishonchli" },
  { id: 8, en: "inspire", uz: "ilhomlantirmoq" },
  { id: 9, en: "habit", uz: "odat" },
  { id: 10, en: "patient", uz: "sabrli" },
  { id: 11, en: "dedicate", uz: "bag'ishlamoq" },
  { id: 12, en: "milestone", uz: "muhim marra" },
];

const PDF_GUIDES = [
  {
    kind: "idioms_cards",
    title: "C1 Idioms & Nuances",
    subtitle: "24 ta asosiy ibora, phrasal verb va farqlar",
    badge: "PDF",
  },
  {
    kind: "vocab",
    title: "Academic Word List",
    subtitle: "IELTS & CEFR C1 muhim akademik lug'at",
    badge: "PDF",
  },
  {
    kind: "collocations",
    title: "IELTS Collocations",
    subtitle: "Band 7.5+ uchun kuchli so'z birikmalari",
    badge: "PDF",
  },
  {
    kind: "grammar",
    title: "Grammar Formula Sheet",
    subtitle: "Inversion, Conditionals, Cleft Sentences",
    badge: "PDF",
  },
];

function nextTierTarget(xp: number): { label: string; min: number; max: number } {
  if (xp < 100) return { label: "B2 Challenger", min: 0, max: 100 };
  if (xp < 250) return { label: "C1 Scholar", min: 100, max: 250 };
  if (xp < 600) return { label: "IELTS 8.5 Pro", min: 250, max: 600 };
  if (xp < 1200) return { label: "Fluent Legend", min: 600, max: 1200 };
  return { label: "Max Master", min: 1200, max: 1500 };
}

const SoundWave: React.FC<{ active: boolean }> = ({ active }) => {
  if (!active) return <Volume2 className="h-4 w-4" />;
  return (
    <span className="inline-flex h-4 items-end gap-[2px]" aria-hidden="true">
      <span className="sound-bar-1 w-[2.5px] rounded-full bg-current" />
      <span className="sound-bar-2 w-[2.5px] rounded-full bg-current" />
      <span className="sound-bar-3 w-[2.5px] rounded-full bg-current" />
    </span>
  );
};

export const MiniApp: React.FC = () => {
  const { theme, toggleTheme, notify } = useApp();
  const [tab, setTab] = useState<MiniTab>("home");
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState<BootstrapPayload | null>(null);

  // Category expansion
  const [openCatId, setOpenCatId] = useState<number | null>(null);
  const [academyTrack, setAcademyTrack] = useState<"all" | "grammar" | "vocab">("all");
  const [academySearch, setAcademySearch] = useState("");
  const [certBusy, setCertBusy] = useState(false);

  // Active quiz session state
  const [quizSession, setQuizSession] = useState<QuizSessionPayload | null>(null);
  const [showRule, setShowRule] = useState(false);
  const [qIdx, setQIdx] = useState(0);
  const [chosenOpt, setChosenOpt] = useState<number | null>(null);
  const [answerFeedback, setAnswerFeedback] = useState<{
    is_correct: boolean;
    xp_gain: number;
    correct_index: number;
    explanation: string;
  } | null>(null);
  const [quizScore, setQuizScore] = useState(0);
  const [quizXp, setQuizXp] = useState(0);
  const [quizWrongTopics, setQuizWrongTopics] = useState<string[]>([]);
  const [quizFinished, setQuizFinished] = useState(false);

  // 10-question Milestone Word-Match Blitz mini-game
  const [bonusGame, setBonusGame] = useState<{
    milestone: number;
    pairs: Array<{ id: number; en: string; uz: string }>;
    uzShuffled: Array<{ id: number; uz: string }>;
    selectedEn: number | null;
    matchedIds: number[];
    wrongPair: boolean;
    timeLeft: number;
    won: boolean;
    awardedXp: number;
  } | null>(null);

  // Error lab
  const [errorItems, setErrorItems] = useState<QuizQuestionItem[]>([]);
  const [errorsLoading, setErrorsLoading] = useState(false);

  // Vocab / SRS / Dictionary / Cards
  const [vocabSubTab, setVocabSubTab] = useState<VocabSubTab>("srs");
  const [srsWords, setSrsWords] = useState<SrsWordItem[]>([]);
  const [srsIndex, setSrsIndex] = useState(0);
  const [srsFlipped, setSrsFlipped] = useState(false);
  const [cards, setCards] = useState<EnglishCardItem[]>([]);
  const [cardKind, setCardKind] = useState("all");
  const [cardQuery, setCardQuery] = useState("");
  const [dictQuery, setDictQuery] = useState("ubiquitous");
  const [dictResult, setDictResult] = useState<DictionaryLookupResponse | null>(null);
  const [dictLoading, setDictLoading] = useState(false);

  // Studio (custom quiz + pdf)
  const [customTitle, setCustomTitle] = useState("");
  const [customRawText, setCustomRawText] = useState("");
  const [studioBusy, setStudioBusy] = useState(false);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  // Audio playback
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const [speakingKey, setSpeakingKey] = useState<string | null>(null);

  const loadBootstrap = useCallback(async () => {
    try {
      const payload = await miniappApi.bootstrap();
      setData(payload);
      if (payload.categories.length > 0) {
        setOpenCatId((prev) => (prev === null ? payload.categories[0].id : prev));
      }
    } catch (err) {
      notify(err instanceof Error ? err.message : "Ma'lumot yuklanmadi", "error");
    } finally {
      setLoading(false);
    }
  }, [notify]);

  const loadErrors = useCallback(async () => {
    setErrorsLoading(true);
    try {
      const res = await miniappApi.getErrors();
      setErrorItems(res.items);
    } catch {
      // ignore silently
    } finally {
      setErrorsLoading(false);
    }
  }, []);

  const loadCardsAndSrs = useCallback(async (kind: string, q: string) => {
    try {
      const res = await miniappApi.getCards(kind, q);
      setCards(res.cards);
      setSrsWords(res.srs_words);
    } catch {
      // ignore silently
    }
  }, []);

  // Card search: wait until typing pauses instead of one request per keystroke.
  const cardSearchTimer = useRef<number | null>(null);
  const scheduleCardSearch = (kind: string, q: string) => {
    if (cardSearchTimer.current) window.clearTimeout(cardSearchTimer.current);
    cardSearchTimer.current = window.setTimeout(() => void loadCardsAndSrs(kind, q), 350);
  };

  // One-time start-up. It used to list theme and openCatId-dependent callbacks
  // as dependencies, so toggling the theme, opening a section or typing in a
  // search box re-downloaded everything.
  const startedRef = useRef(false);
  useEffect(() => {
    if (startedRef.current) return;
    startedRef.current = true;
    if (!localStorage.getItem("lp_mini_bright_v1")) {
      localStorage.setItem("lp_mini_bright_v1", "1");
      if (theme === "dark") {
        toggleTheme();
      }
    }
    const wa = window.Telegram?.WebApp;
    wa?.ready?.();
    wa?.expand?.();
    void loadBootstrap();
    void loadErrors();
    void loadCardsAndSrs("all", "");
  }, [loadBootstrap, loadErrors, loadCardsAndSrs, theme, toggleTheme]);

  const playAudio = async (text: string, key: string) => {
    const clean = text.trim();
    if (!clean) return;
    triggerHaptic("light");
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current = null;
    }
    setSpeakingKey(key);
    try {
      const blob = await fetchPronunciation(clean);
      const url = URL.createObjectURL(blob);
      const audio = new Audio(url);
      audioRef.current = audio;
      audio.onended = () => {
        setSpeakingKey(null);
        URL.revokeObjectURL(url);
      };
      audio.onerror = () => {
        setSpeakingKey(null);
        URL.revokeObjectURL(url);
        notify("Audio ijro etib bo'lmadi", "error");
      };
      await audio.play();
    } catch (err) {
      setSpeakingKey(null);
      if (err instanceof Error && err.message) notify(err.message, "error");
    }
  };

  const launchQuiz = async (mode: string, sourceId?: number) => {
    triggerHaptic("medium");
    try {
      const session = await miniappApi.startQuiz(mode, sourceId);
      if (!session.locked && !session.questions.length) {
        notify(
          mode === "errors"
            ? "Xatolar daftari bo'sh — ajoyib natija!"
            : "Bu bo'limda hali savollar yo'q.",
          "info"
        );
        return;
      }
      setQuizSession(session);
      setShowRule(false);
      setQIdx(0);
      setChosenOpt(null);
      setAnswerFeedback(null);
      setQuizScore(0);
      setQuizXp(0);
      setQuizWrongTopics([]);
      setQuizFinished(false);
      setBonusGame(null);
    } catch (err) {
      notify(err instanceof Error ? err.message : "Test boshlanmadi", "error");
    }
  };

  useEffect(() => {
    if (!bonusGame || bonusGame.won || bonusGame.timeLeft <= 0) return;
    const t = window.setTimeout(() => {
      setBonusGame((prev) => (prev && !prev.won ? { ...prev, timeLeft: Math.max(0, prev.timeLeft - 1) } : prev));
    }, 1000);
    return () => window.clearTimeout(t);
  }, [bonusGame]);

  const openBonusMiniGame = (milestone: number) => {
    const rawPool =
      cards.length >= 6
        ? cards.map((c, idx) => ({ id: c.id || idx + 1, en: c.term_en, uz: c.short_uz }))
        : MINI_GAME_FALLBACK_PAIRS;
    const offset = ((milestone * 7 + (quizSession?.source_id || 1) * 3) % Math.max(1, rawPool.length - 4));
    const sliced = rawPool.slice(offset, offset + 4);
    const pairs = sliced.length === 4 ? sliced : MINI_GAME_FALLBACK_PAIRS.slice(0, 4);
    const uzShuffled = [...pairs]
      .map((p) => ({ id: p.id, uz: p.uz }))
      .sort((a, b) => a.uz.localeCompare(b.uz));
    setBonusGame({
      milestone,
      pairs,
      uzShuffled,
      selectedEn: null,
      matchedIds: [],
      wrongPair: false,
      timeLeft: 20,
      won: false,
      awardedXp: 0,
    });
    triggerHaptic("light");
  };

  const advanceAfterQuestion = () => {
    if (!quizSession) return;
    setBonusGame(null);
    if (qIdx + 1 >= quizSession.questions.length) {
      setQuizFinished(true);
      void loadErrors();
      void loadBootstrap();
    } else {
      setQIdx((prev) => prev + 1);
      setChosenOpt(null);
      setAnswerFeedback(null);
    }
  };

  const handleBonusUzTap = async (uzId: number) => {
    if (!bonusGame || bonusGame.won || bonusGame.timeLeft <= 0 || bonusGame.matchedIds.includes(uzId)) return;
    if (bonusGame.selectedEn === null) return;
    if (bonusGame.selectedEn === uzId) {
      const nextMatched = [...bonusGame.matchedIds, uzId];
      const isComplete = nextMatched.length >= bonusGame.pairs.length;
      triggerHaptic("success");
      setBonusGame((prev) =>
        prev
          ? { ...prev, matchedIds: nextMatched, selectedEn: null, wrongPair: false, won: isComplete }
          : prev
      );
      if (isComplete) {
        try {
          const milestoneKey = `ma:${quizSession?.mode || "q"}:${quizSession?.source_id || 0}:${bonusGame.milestone}`;
          const res = await miniappApi.awardBonusXp(25, milestoneKey);
          setData((prev) => (prev ? { ...prev, profile: res.profile } : prev));
          if (res.xp_gain > 0) {
            setQuizXp((p) => p + res.xp_gain);
          }
          setBonusGame((prev) => (prev ? { ...prev, awardedXp: res.xp_gain } : prev));
          notify(`🎮 Bonus o'yin g'alabasi! +${res.xp_gain || 25} XP`, "success");
        } catch {
          notify("🎮 Ajoyib! Barcha so'zlar moslandi!", "success");
        }
      }
    } else {
      triggerHaptic("error");
      setBonusGame((prev) => (prev ? { ...prev, selectedEn: null, wrongPair: true } : prev));
    }
  };

  const handleChooseOption = async (optIdx: number) => {
    if (!quizSession || chosenOpt !== null) return;
    const q = quizSession.questions[qIdx];
    setChosenOpt(optIdx);
    try {
      const res = await miniappApi.submitAnswer({
        prompt: q.prompt,
        options: q.options,
        correct_index: q.correct_index,
        chosen_option: optIdx,
        explanation: q.explanation || "",
        topic_label: q.topic_label || quizSession.title,
      });
      setAnswerFeedback({
        is_correct: res.is_correct,
        xp_gain: res.xp_gain,
        correct_index: res.correct_index,
        explanation: res.explanation,
      });
      setQuizXp((prev) => prev + res.xp_gain);
      if (res.is_correct) {
        triggerHaptic("success");
        setQuizScore((prev) => prev + 1);
      } else {
        triggerHaptic("error");
        const topic = q.topic_label || quizSession.title;
        setQuizWrongTopics((prev) => (prev.includes(topic) ? prev : [...prev, topic]));
      }
      setData((prev) => (prev ? { ...prev, profile: res.profile } : prev));
    } catch (err) {
      setChosenOpt(null); // let the learner try again
      notify(err instanceof Error ? err.message : "Javob yuborilmadi", "error");
    }
  };

  const handleNextQuestion = () => {
    if (!quizSession) return;
    const answeredSoFar = qIdx + 1;
    if (answeredSoFar > 0 && answeredSoFar % 10 === 0 && !bonusGame) {
      openBonusMiniGame(answeredSoFar);
      return;
    }
    advanceAfterQuestion();
  };

  const handleClearErrors = async () => {
    try {
      const res = await miniappApi.clearErrors();
      setErrorItems([]);
      setData((prev) => (prev ? { ...prev, profile: res.profile } : prev));
      notify(`${res.cleared} ta xato yechildi deb belgilandi`, "success");
    } catch (err) {
      notify(err instanceof Error ? err.message : "Tozalab bo'lmadi", "error");
    }
  };

  const handleSrsAction = async (remembered: boolean) => {
    const word = srsWords[srsIndex];
    if (!word) return;
    triggerHaptic(remembered ? "success" : "light");
    try {
      const res = await miniappApi.reviewSrs(word.id, remembered);
      setData((prev) => (prev ? { ...prev, profile: res.profile } : prev));
      setSrsWords(res.srs_words);
      setSrsFlipped(false);
      setSrsIndex((prev) => (prev + 1 >= res.srs_words.length ? 0 : prev));
      notify(remembered ? `+${res.review.xp} XP · Eslab qolindi` : "Tez orada qayta chiqadi", "success");
    } catch (err) {
      notify(err instanceof Error ? err.message : "SRS saqlanmadi", "error");
    }
  };

  const handleDictSearch = async (e?: React.FormEvent) => {
    e?.preventDefault();
    if (!dictQuery.trim()) return;
    setDictLoading(true);
    try {
      const res = await miniappApi.lookupDictionary(dictQuery);
      setDictResult(res);
    } catch (err) {
      notify(err instanceof Error ? err.message : "Lug'atdan topilmadi", "error");
    } finally {
      setDictLoading(false);
    }
  };

  const handleCreateCustomFromText = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!customRawText.trim()) return;
    setStudioBusy(true);
    try {
      const res = await miniappApi.createCustomFromText(
        customTitle.trim() || "Shaxsiy Test",
        customRawText
      );
      setData((prev) => (prev ? { ...prev, custom_quizzes: res.custom_quizzes } : prev));
      setCustomTitle("");
      setCustomRawText("");
      notify(`${res.question_count} ta savoldan test yaratildi`, "success");
    } catch (err) {
      notify(err instanceof Error ? err.message : "Test yaratilmadi", "error");
    } finally {
      setStudioBusy(false);
    }
  };

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setStudioBusy(true);
    try {
      const res = await miniappApi.uploadCustomFile(file, customTitle.trim());
      setData((prev) => (prev ? { ...prev, custom_quizzes: res.custom_quizzes } : prev));
      setCustomTitle("");
      notify(`${res.title} · ${res.question_count} ta savol yuklandi`, "success");
    } catch (err) {
      notify(err instanceof Error ? err.message : "Fayl o'qilmadi", "error");
    } finally {
      setStudioBusy(false);
      e.target.value = "";
    }
  };

  const handleDeleteCustomQuiz = async (quizId: number) => {
    try {
      const res = await miniappApi.deleteCustomQuiz(quizId);
      setData((prev) => (prev ? { ...prev, custom_quizzes: res.custom_quizzes } : prev));
      notify("Quiz o'chirildi", "info");
    } catch (err) {
      notify(err instanceof Error ? err.message : "O'chirib bo'lmadi", "error");
    }
  };

  const dueSrsCount = useMemo(() => {
    const now = Math.floor(Date.now() / 1000);
    return srsWords.filter((w) => w.next_review_at <= now).length;
  }, [srsWords]);

  const profile = data?.profile;
  const vipActive = Boolean(profile?.access?.premium);
  useEffect(() => {
    const wa = window.Telegram?.WebApp;
    if (!wa || !profile) return;
    const dark = theme === "dark";
    try {
      if (vipActive) {
        wa.setHeaderColor?.(dark ? "#2A1D05" : "#F59E0B");
        wa.setBackgroundColor?.(dark ? "#140F05" : "#FFF6E5");
        wa.setBottomBarColor?.(dark ? "#140F05" : "#FFF6E5");
      } else {
        wa.setHeaderColor?.("bg_color");
        wa.setBackgroundColor?.("bg_color");
        wa.setBottomBarColor?.("bottom_bar_bg_color");
      }
    } catch {
      // Older Telegram clients do not support these colours.
    }
  }, [vipActive, theme, profile]);
  const tier = nextTierTarget(profile?.xp || 0);
  const tierPct = Math.min(
    100,
    Math.max(4, Math.round((((profile?.xp || 0) - tier.min) / Math.max(1, tier.max - tier.min)) * 100))
  );
  const currentSrs = srsWords[srsIndex];
  const access = profile?.access;
  const subscribeUrl = data?.actor.subscribe_url || "https://t.me/Active_Copywriter";
  // Three looks: VIP = gold, animated; trial = normal colours; no access = grey.
  const isVip = Boolean(access?.premium);
  const hasAccess = Boolean(access?.full_access);

  return (
    <div
      className={`relative min-h-screen overflow-x-hidden pb-28 text-slate-900 transition-colors duration-500 dark:text-slate-100 ${
        isVip ? "bg-[#FFF6E5] dark:bg-[#140F05]" : "bg-[#F4F7FF] dark:bg-[#090B10]"
      }`}
    >
      <div
        className={`pointer-events-none fixed inset-0 overflow-hidden ${
          isVip ? "vip-backdrop" : hasAccess ? "" : "opacity-40 grayscale"
        }`}
        aria-hidden="true"
      >
        {isVip ? (
          <>
            <div className="animate-orb-a absolute -top-32 -left-24 h-[460px] w-[460px] rounded-full bg-amber-400/50 blur-[110px] dark:bg-amber-500/25" />
            <div className="animate-orb-b absolute top-16 -right-28 h-[480px] w-[480px] rounded-full bg-pink-400/40 blur-[120px] dark:bg-pink-500/20" />
            <div className="animate-orb-a absolute bottom-0 left-1/3 h-[380px] w-[380px] rounded-full bg-violet-400/35 blur-[120px] dark:bg-violet-500/20" />
            <div className="vip-shimmer absolute inset-0" />
          </>
        ) : (
          <>
            <div className="animate-orb-a absolute -top-32 -left-24 h-[440px] w-[440px] rounded-full bg-sky-400/35 blur-[110px] dark:bg-sky-500/15" />
            <div className="animate-orb-b absolute top-16 -right-28 h-[460px] w-[460px] rounded-full bg-amber-300/40 blur-[120px] dark:bg-amber-500/12" />
            <div className="animate-orb-a absolute bottom-0 left-1/3 h-[360px] w-[360px] rounded-full bg-emerald-300/30 blur-[120px] dark:bg-indigo-500/12" />
          </>
        )}
      </div>

      {/* Top floating frosted header */}
      <header className="sticky top-0 z-40 px-3 pt-2.5 sm:px-6">
        <div
          className={`glass-panel mx-auto flex max-w-4xl items-center justify-between gap-2 rounded-2xl px-3.5 py-2.5 ${
            isVip ? "ring-2 ring-amber-400/70 shadow-[0_0_24px_rgba(245,158,11,0.35)]" : ""
          }`}
        >
          <div className="flex min-w-0 items-center gap-2.5">
            <BrandLogo size={30} />
            <div className="min-w-0">
              <div className="flex items-center gap-1.5">
                <span className="truncate text-sm font-bold tracking-tight text-slate-950 dark:text-white">
                  Zulayho Teaches English
                </span>
                {isVip && (
                  <span className="vip-badge shrink-0 rounded-full px-2 py-0.5 text-[10px] font-extrabold text-slate-950">
                    👑 VIP
                  </span>
                )}
              </div>
              <p className="truncate text-[11px] font-medium text-slate-500 dark:text-slate-400">
                {profile ? `${profile.cefr} · ${profile.ielts_band}` : "Yuklanmoqda..."}
              </p>
            </div>
          </div>

          <div className="flex shrink-0 items-center gap-1.5">
            {profile && (
              <div className="flex items-center gap-2 rounded-xl border border-slate-900/10 bg-white/75 px-2.5 py-1.5 text-xs font-bold dark:border-white/10 dark:bg-white/[0.06]">
                <span className="inline-flex items-center gap-1 text-amber-600 dark:text-amber-400">
                  <Flame className="h-3.5 w-3.5" />
                  {profile.streak_days}d
                </span>
                <span className="text-slate-300 dark:text-slate-700">|</span>
                <span className="inline-flex items-center gap-1 text-sky-600 dark:text-sky-400">
                  <Sparkles className="h-3.5 w-3.5" />
                  {profile.xp} XP
                </span>
              </div>
            )}

            <button
              type="button"
              onClick={toggleTheme}
              className="btn-push flex h-8 w-8 items-center justify-center rounded-xl border border-slate-900/10 bg-white/75 text-slate-700 hover:bg-white dark:border-white/10 dark:bg-white/[0.06] dark:text-slate-200"
              aria-label="Mavzuni almashtirish"
            >
              {theme === "dark" ? <Sun className="h-4 w-4 text-amber-400" /> : <Moon className="h-4 w-4" />}
            </button>
          </div>
        </div>
      </header>

      <main className="relative z-10 mx-auto max-w-4xl px-3 pt-4 sm:px-6">
        {loading && !data ? (
          <div className="glass-panel mt-6 rounded-3xl p-8 text-center">
            <div className="mx-auto mb-3 h-10 w-10 animate-spin rounded-full border-2 border-amber-500 border-t-transparent" />
            <p className="text-sm font-medium text-slate-500 dark:text-slate-400">
              Zulayxo English Pro tayyorlanmoqda...
            </p>
          </div>
        ) : quizSession ? (
          /* ACTIVE INTERACTIVE QUIZ STAGE */
          <section className="animate-fade-scale space-y-4">
            <div className="glass-panel rounded-3xl p-4 sm:p-6">
              <div className="mb-4 flex items-center justify-between gap-2">
                <button
                  type="button"
                  onClick={() => {
                    setQuizSession(null);
                    void loadBootstrap();
                    void loadErrors();
                  }}
                  className="btn-push inline-flex items-center gap-1.5 rounded-xl border border-slate-900/10 bg-white/80 px-3 py-1.5 text-xs font-semibold dark:border-white/10 dark:bg-white/[0.06]"
                >
                  <ArrowLeft className="h-3.5 w-3.5" />
                  Chiqish
                </button>
                <span className="truncate text-xs font-bold text-slate-600 dark:text-slate-300">
                  {quizSession.title}
                </span>
                <span className="rounded-lg bg-slate-950 px-2.5 py-1 text-xs font-bold text-white dark:bg-white dark:text-slate-950">
                  {quizFinished
                    ? `${quizScore}/${quizSession.questions.length}`
                    : `${qIdx + 1}/${quizSession.questions.length}`}
                </span>
              </div>

              {quizSession.locked ? (
                <div className="space-y-4 py-4 text-center">
                  <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-amber-400 to-orange-500 text-white shadow-lg">
                    <Crown className="h-8 w-8" />
                  </div>
                  <h2 className="text-xl font-extrabold text-slate-950 dark:text-white">
                    Premium Dars · Qulfda
                  </h2>
                  <p className="mx-auto max-w-md text-xs leading-relaxed text-slate-600 dark:text-slate-300 sm:text-sm">
                    Har bir darajaning dastlabki <b>3 ta darsi mutlaqo bepul</b> (har birida 100 ta test). Qolgan barcha A1–C1 darslarini ochish uchun VIP obunani faollashtiring!
                  </p>
                  <div className="mx-auto max-w-sm rounded-2xl border border-amber-400/40 bg-amber-50/90 p-3.5 text-left text-xs text-slate-700 dark:bg-amber-500/10 dark:text-slate-200">
                    <p className="font-bold text-amber-700 dark:text-amber-300">👑 Premium imkoniyatlari:</p>
                    <p className="mt-1">• Barcha A1–C1 va Listening darslari to‘liq ochiq</p>
                    <p>• Har bir mavzu bo‘yicha batafsil qoida + izohli testlar</p>
                    <p>• Cheksiz PDF qo‘llanmalar va shaxsiy quiz studiyasi</p>
                  </div>
                  <div className="flex flex-wrap justify-center gap-2.5 pt-1">
                    <a
                      href={subscribeUrl}
                      target="_blank"
                      rel="noreferrer"
                      onClick={(e) => {
                        e.preventDefault();
                        openExternal(subscribeUrl);
                      }}
                      className="btn-push inline-flex items-center gap-2 rounded-2xl bg-gradient-to-r from-amber-500 to-orange-500 px-5 py-3 text-xs font-bold text-white shadow-md"
                    >
                      <Crown className="h-4 w-4" />
                      💎 Premium obuna olish
                    </a>
                    <button
                      type="button"
                      onClick={() => setQuizSession(null)}
                      className="btn-push rounded-2xl border border-slate-900/10 bg-white px-4 py-3 text-xs font-bold text-slate-700 dark:border-white/10 dark:bg-white/10 dark:text-white"
                    >
                      Orqaga
                    </button>
                  </div>
                </div>
              ) : bonusGame ? (
                /* 10-QUESTION MILESTONE WORD-MATCH BLITZ MINI-GAME */
                <div className="space-y-4 py-2">
                  <div className="flex items-center justify-between gap-2">
                    <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/30 bg-emerald-500/15 px-3 py-1 text-xs font-extrabold text-emerald-700 dark:text-emerald-300">
                      <Gamepad2 className="h-4 w-4" />
                      {bonusGame.milestone}-Savol Bonus O'yini · +25 XP
                    </span>
                    <span
                      className={`rounded-full px-2.5 py-1 text-xs font-extrabold ${
                        bonusGame.timeLeft <= 5
                          ? "bg-rose-500/15 text-rose-600 dark:text-rose-300"
                          : "bg-slate-900/5 text-slate-700 dark:bg-white/10 dark:text-slate-200"
                      }`}
                    >
                      ⏱ {bonusGame.timeLeft}s
                    </span>
                  </div>

                  <div>
                    <h3 className="text-base font-extrabold text-slate-950 dark:text-white sm:text-lg">
                      Word-Match Blitz: Juftliklarni moslang ({bonusGame.matchedIds.length}/4)
                    </h3>
                    <p className="mt-0.5 text-xs text-slate-500 dark:text-slate-400">
                      Chapdan inglizcha so'zni, o'ngdan o'zbekcha tarjimasini bosing!
                    </p>
                  </div>

                  {bonusGame.wrongPair && (
                    <p className="rounded-xl bg-rose-500/10 px-3 py-1.5 text-xs font-semibold text-rose-600 dark:text-rose-300">
                      Mos kelmadi — boshqa juftlikni sinab ko'ring!
                    </p>
                  )}

                  {!bonusGame.won && bonusGame.timeLeft > 0 ? (
                    <div className="grid grid-cols-2 gap-2.5">
                      <div className="space-y-2">
                        {bonusGame.pairs.map((p) => {
                          const matched = bonusGame.matchedIds.includes(p.id);
                          const selected = bonusGame.selectedEn === p.id;
                          return (
                            <button
                              key={`en-${p.id}`}
                              type="button"
                              disabled={matched}
                              onClick={() =>
                                setBonusGame((prev) =>
                                  prev ? { ...prev, selectedEn: p.id, wrongPair: false } : prev
                                )
                              }
                              className={`btn-push w-full rounded-2xl border px-3 py-3 text-left text-xs font-bold transition sm:text-sm ${
                                matched
                                  ? "border-emerald-500/50 bg-emerald-500/15 text-emerald-700 opacity-70 dark:text-emerald-300"
                                  : selected
                                    ? "border-sky-500 bg-sky-500/15 text-sky-900 shadow-sm dark:text-white"
                                    : "border-slate-900/10 bg-white/85 text-slate-900 dark:border-white/10 dark:bg-white/[0.05] dark:text-white"
                              }`}
                            >
                              {matched ? `✅ ${p.en}` : p.en}
                            </button>
                          );
                        })}
                      </div>
                      <div className="space-y-2">
                        {bonusGame.uzShuffled.map((item) => {
                          const matched = bonusGame.matchedIds.includes(item.id);
                          return (
                            <button
                              key={`uz-${item.id}`}
                              type="button"
                              disabled={matched || bonusGame.selectedEn === null}
                              onClick={() => void handleBonusUzTap(item.id)}
                              className={`btn-push w-full rounded-2xl border px-3 py-3 text-left text-xs font-semibold transition sm:text-sm ${
                                matched
                                  ? "border-emerald-500/50 bg-emerald-500/15 text-emerald-700 opacity-70 dark:text-emerald-300"
                                  : bonusGame.selectedEn !== null
                                    ? "border-amber-500/40 bg-amber-50/80 text-slate-900 hover:border-amber-500 dark:border-amber-500/30 dark:bg-amber-500/10 dark:text-white"
                                    : "border-slate-900/10 bg-white/60 text-slate-600 dark:border-white/10 dark:bg-white/[0.03] dark:text-slate-300"
                              }`}
                            >
                              {matched ? `✅ ${item.uz}` : item.uz}
                            </button>
                          );
                        })}
                      </div>
                    </div>
                  ) : (
                    <div
                      className={`rounded-2xl border p-4 text-center ${
                        bonusGame.won
                          ? "border-emerald-500/35 bg-emerald-500/15"
                          : "border-amber-500/35 bg-amber-500/10"
                      }`}
                    >
                      <p className="text-base font-extrabold text-slate-950 dark:text-white">
                        {bonusGame.won
                          ? `🏆 Tabriklaymiz! +${bonusGame.awardedXp || 25} Bonus XP olindi!`
                          : "⏱ Vaqt tugadi — testni davom ettiring!"}
                      </p>
                    </div>
                  )}

                  <button
                    type="button"
                    onClick={advanceAfterQuestion}
                    className="btn-push flex w-full items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-bold text-white dark:bg-white dark:text-slate-950"
                  >
                    {bonusGame.won || bonusGame.timeLeft <= 0
                      ? qIdx + 1 >= quizSession.questions.length
                        ? "Natijani ko'rish"
                        : "Testni davom ettirish"
                      : "O'tkazib yuborish"}
                    <ChevronRight className="h-4 w-4" />
                  </button>
                </div>
              ) : !quizFinished ? (
                <>
                  {/* Inline Topic Rule & Explanation directly above the test */}
                  {quizSession.rule_uz && (
                    <div className="mb-4 rounded-2xl border border-sky-400/35 bg-gradient-to-br from-sky-50 to-indigo-50/80 p-3.5 dark:border-sky-500/25 dark:from-sky-500/10 dark:to-indigo-500/10">
                      <div className="mb-1.5 flex items-center justify-between gap-2">
                        <span className="inline-flex items-center gap-1.5 text-xs font-extrabold text-sky-700 dark:text-sky-300">
                          <BookOpen className="h-3.5 w-3.5" />
                          Mavzu Qoidasi va Tushuntirish
                        </span>
                        <div className="flex items-center gap-1.5">
                          <button
                            type="button"
                            onClick={() => playAudio(quizSession.rule_uz || "", "rule-audio")}
                            className="btn-push inline-flex items-center gap-1 rounded-lg bg-white/90 px-2 py-1 text-[11px] font-bold text-sky-700 shadow-sm dark:bg-white/10 dark:text-sky-300"
                          >
                            <SoundWave active={speakingKey === "rule-audio"} />
                            Eshitish
                          </button>
                          <button
                            type="button"
                            onClick={() => setShowRule((r) => !r)}
                            className="rounded-lg px-2 py-1 text-[11px] font-bold text-slate-500 hover:text-slate-900 dark:text-slate-400"
                          >
                            {showRule ? "Yig'ish" : "Yoyish"}
                          </button>
                        </div>
                      </div>
                      {!showRule ? (
                        <p className="text-xs leading-relaxed whitespace-pre-line text-slate-700 dark:text-slate-200">
                          {quizSession.rule_uz}
                        </p>
                      ) : (
                        <p className="line-clamp-2 text-xs text-slate-600 dark:text-slate-300">
                          {quizSession.rule_uz}
                        </p>
                      )}
                    </div>
                  )}
                  {/* Progress track */}
                  <div className="mb-5 h-2 overflow-hidden rounded-full bg-slate-200/80 dark:bg-white/10">
                    <div
                      className="h-full rounded-full bg-gradient-to-r from-amber-500 to-sky-500 transition-all duration-300"
                      style={{
                        width: `${Math.round(((qIdx + (chosenOpt !== null ? 1 : 0)) / quizSession.questions.length) * 100)}%`,
                      }}
                    />
                  </div>

                  {(() => {
                    const q = quizSession.questions[qIdx];
                    return (
                      <div className="space-y-4">
                        <div className="flex items-center justify-between gap-2">
                          <span className="inline-flex items-center gap-1 rounded-full border border-sky-500/20 bg-sky-500/10 px-2.5 py-1 text-[11px] font-semibold text-sky-700 dark:text-sky-300">
                            {q.topic_label || "C1 Practice"}
                          </span>
                          <button
                            type="button"
                            onClick={() => playAudio(q.prompt, `q-${qIdx}`)}
                            className="btn-push inline-flex items-center gap-1.5 rounded-xl border border-slate-900/10 bg-white/80 px-3 py-1.5 text-xs font-semibold text-slate-700 dark:border-white/10 dark:bg-white/[0.08] dark:text-slate-200"
                          >
                            <SoundWave active={speakingKey === `q-${qIdx}`} />
                            Eshitish
                          </button>
                        </div>

                        <h2 className="text-lg leading-relaxed font-bold text-slate-950 dark:text-white sm:text-xl">
                          {q.prompt}
                        </h2>

                        <div className="grid gap-2.5">
                          {q.options.map((opt, idx) => {
                            const letter = ["A", "B", "C", "D"][idx] || String(idx + 1);
                            const isPicked = chosenOpt === idx;
                            const isCorrectOpt = answerFeedback?.correct_index === idx;
                            let stateClass =
                              "border-slate-900/10 bg-white/85 hover:border-amber-500/40 dark:border-white/10 dark:bg-white/[0.04] dark:hover:border-white/25";
                            if (answerFeedback) {
                              if (isCorrectOpt) {
                                stateClass =
                                  "border-emerald-500/60 bg-emerald-500/15 text-emerald-900 dark:text-emerald-200";
                              } else if (isPicked && !answerFeedback.is_correct) {
                                stateClass =
                                  "border-rose-500/60 bg-rose-500/15 text-rose-900 dark:text-rose-200";
                              } else {
                                stateClass =
                                  "border-slate-900/5 bg-white/40 opacity-60 dark:border-white/5 dark:bg-white/[0.02]";
                              }
                            }

                            return (
                              <button
                                key={idx}
                                type="button"
                                disabled={chosenOpt !== null}
                                onClick={() => handleChooseOption(idx)}
                                className={`btn-push flex w-full items-center justify-between gap-3 rounded-2xl border p-3.5 text-left transition ${stateClass}`}
                              >
                                <div className="flex items-center gap-3">
                                  <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-slate-900/5 text-xs font-bold dark:bg-white/10">
                                    {letter}
                                  </span>
                                  <span className="text-sm font-medium sm:text-base">{opt}</span>
                                </div>
                                {answerFeedback && isCorrectOpt && (
                                  <CheckCircle2 className="h-5 w-5 shrink-0 text-emerald-500" />
                                )}
                                {answerFeedback && isPicked && !answerFeedback.is_correct && (
                                  <XCircle className="h-5 w-5 shrink-0 text-rose-500" />
                                )}
                              </button>
                            );
                          })}
                        </div>

                        {answerFeedback && (
                          <div
                            className={`animate-fade-scale rounded-2xl border p-4 ${
                              answerFeedback.is_correct
                                ? "border-emerald-500/30 bg-emerald-500/10"
                                : "border-amber-500/30 bg-amber-500/10"
                            }`}
                          >
                            <div className="mb-1.5 flex items-center justify-between text-xs font-bold">
                              <span
                                className={
                                  answerFeedback.is_correct
                                    ? "text-emerald-700 dark:text-emerald-300"
                                    : "text-amber-700 dark:text-amber-300"
                                }
                              >
                                {answerFeedback.is_correct
                                  ? "To'g'ri javob!"
                                  : "Xato — xatolar daftariga qo'shildi"}
                              </span>
                              <span className="rounded-full bg-white/80 px-2 py-0.5 text-slate-900 dark:bg-black/30 dark:text-white">
                                +{answerFeedback.xp_gain} XP
                              </span>
                            </div>
                            {answerFeedback.explanation && (
                              <p className="text-xs leading-relaxed text-slate-700 dark:text-slate-300 sm:text-sm">
                                {answerFeedback.explanation}
                              </p>
                            )}
                            <button
                              type="button"
                              onClick={handleNextQuestion}
                              className="btn-push mt-3 flex w-full items-center justify-center gap-2 rounded-xl bg-slate-950 px-4 py-2.5 text-sm font-bold text-white dark:bg-white dark:text-slate-950"
                            >
                              {qIdx + 1 >= quizSession.questions.length
                                ? "Natijani ko'rish"
                                : "Keyingi savol"}
                              <ChevronRight className="h-4 w-4" />
                            </button>
                          </div>
                        )}
                      </div>
                    );
                  })()}
                </>
              ) : (
                /* QUIZ SUMMARY */
                <div className="space-y-5 py-4 text-center">
                  <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-amber-500/20 to-sky-500/20 text-amber-500">
                    <Trophy className="h-8 w-8" />
                  </div>
                  <div>
                    <h2 className="text-2xl font-bold text-slate-950 dark:text-white">
                      {quizScore} / {quizSession.questions.length} to'g'ri
                    </h2>
                    <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
                      Aniqlik: {Math.round((quizScore / quizSession.questions.length) * 100)}% · +{quizXp} XP olindi
                    </p>
                  </div>

                  {profile && (
                    <div className="mx-auto grid max-w-md grid-cols-2 gap-3 text-left">
                      <div className="ed-card rounded-2xl p-3.5">
                        <span className="text-[11px] font-semibold text-slate-500">CEFR Baho</span>
                        <p className="mt-0.5 text-sm font-bold text-slate-950 dark:text-white">
                          {profile.cefr}
                        </p>
                      </div>
                      <div className="ed-card rounded-2xl p-3.5">
                        <span className="text-[11px] font-semibold text-slate-500">Taxminiy IELTS</span>
                        <p className="mt-0.5 text-sm font-bold text-sky-600 dark:text-sky-400">
                          {profile.ielts_band}
                        </p>
                      </div>
                    </div>
                  )}

                  {quizWrongTopics.length > 0 && (
                    <div className="mx-auto max-w-md rounded-2xl border border-amber-500/25 bg-amber-500/10 p-3.5 text-left text-xs">
                      <p className="font-bold text-amber-700 dark:text-amber-300">
                        Kuchaytirish kerak bo'lgan mavzular:
                      </p>
                      <p className="mt-1 text-slate-700 dark:text-slate-300">
                        {quizWrongTopics.join(" · ")}
                      </p>
                    </div>
                  )}

                  <div className="mx-auto max-w-md rounded-2xl border border-amber-400/35 bg-gradient-to-r from-amber-50 to-yellow-50 p-3.5 text-left dark:bg-amber-500/10">
                    <div className="flex items-center justify-between gap-2">
                      <div>
                        <p className="text-xs font-extrabold text-amber-800 dark:text-amber-300">
                          📜 Mavzu Sertifikati Tayyor!
                        </p>
                        <p className="mt-0.5 line-clamp-1 text-[11px] text-slate-600 dark:text-slate-300">
                          {quizSession.title} · {quizScore}/{quizSession.questions.length}
                        </p>
                      </div>
                      <button
                        type="button"
                        disabled={certBusy}
                        onClick={async () => {
                          setCertBusy(true);
                          try {
                            const blob = await downloadCertificate(
                              quizSession.title,
                              quizScore,
                              quizSession.questions.length
                            );
                            const url = URL.createObjectURL(blob);
                            const a = document.createElement("a");
                            a.href = url;
                            a.download = "Zulayho_Sertifikat.pdf";
                            document.body.appendChild(a);
                            a.click();
                            a.remove();
                            window.setTimeout(() => URL.revokeObjectURL(url), 4000);
                            notify("Sertifikat yuklandi!", "success");
                          } catch (err) {
                            notify(err instanceof Error ? err.message : "Sertifikat yuklanmadi", "error");
                          } finally {
                            setCertBusy(false);
                          }
                        }}
                        className="btn-push shrink-0 rounded-xl bg-amber-500 px-3 py-2 text-xs font-extrabold text-slate-950 shadow-sm disabled:opacity-50"
                      >
                        {certBusy ? "Tayyorlanmoqda..." : "📥 PDF Yuklash"}
                      </button>
                    </div>
                  </div>

                  <div className="mx-auto flex max-w-md flex-wrap gap-2.5">
                    <button
                      type="button"
                      onClick={() => {
                        const pct = Math.round((quizScore / quizSession.questions.length) * 100);
                        const targetSlug =
                          pct >= 85
                            ? "advanced-c1"
                            : pct >= 70
                              ? "upper-intermediate-b2"
                              : pct >= 50
                                ? "intermediate-b1"
                                : pct >= 30
                                  ? "pre-intermediate-a2"
                                  : "elementary-a1";
                        const matched = data?.categories.find((c) => c.slug === targetSlug);
                        if (matched) setOpenCatId(matched.id);
                        setQuizSession(null);
                        setTab("home");
                      }}
                      className="btn-push flex-1 rounded-2xl bg-gradient-to-r from-sky-600 to-indigo-600 px-4 py-3 text-xs font-bold text-white shadow-sm"
                    >
                      Darajam bo‘yicha bo‘limga kirish →
                    </button>
                    <button
                      type="button"
                      onClick={() => launchQuiz("errors")}
                      className="btn-push rounded-2xl border border-rose-500/30 bg-rose-500/10 px-4 py-3 text-xs font-bold text-rose-700 dark:text-rose-300"
                    >
                      Xatolarni yechish
                    </button>
                    <button
                      type="button"
                      onClick={() => setQuizSession(null)}
                      className="btn-push rounded-2xl bg-slate-950 px-4 py-3 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                    >
                      Bosh menyu
                    </button>
                  </div>
                </div>
              )}
            </div>
          </section>
        ) : (
          /* MAIN MINI APP TABS */
          <>
            {tab === "home" && data && profile && (
              <div className="space-y-4">
                {/* Subscription status */}
                {access?.premium && (
                  <section className="vip-badge rounded-3xl p-4 text-slate-950 shadow-[0_8px_30px_rgba(245,158,11,0.35)]">
                    <p className="text-base font-extrabold">👑 VIP obuna faol</p>
                    <p className="mt-1 text-xs font-semibold text-slate-900/80">
                      AI Ustoz, {data.stats.total_questions}+ savol va talaffuz cheksiz · Reytingda Top 50
                    </p>
                  </section>
                )}
                {data.actor.is_telegram && access && !access.premium && (
                  <section
                    className={`rounded-3xl p-4 text-white shadow-md ${
                      access.trial_active
                        ? "bg-gradient-to-r from-sky-600 via-indigo-600 to-fuchsia-600"
                        : "bg-gradient-to-r from-slate-800 to-slate-700"
                    }`}
                  >
                    <div className="flex flex-wrap items-center justify-between gap-3">
                      <div className="min-w-0 flex-1">
                        <p className="text-sm font-extrabold">
                          {access.trial_active
                            ? `⏳ Bepul sinov: ${access.trial_days_left} kun qoldi`
                            : "🔒 Bepul sinov tugadi"}
                        </p>
                        <p className="mt-0.5 text-[11px] text-white/80">
                          {access.trial_active
                            ? `${access.trial_ends_at} gacha AI Ustoz va Premium darslar ochiq.`
                            : "AI Ustoz, Premium darslar va Top 50 reyting obuna bilan ochiladi."}
                        </p>
                      </div>
                      <button
                        type="button"
                        onClick={() => openExternal(subscribeUrl)}
                        className="btn-push shrink-0 rounded-2xl bg-white px-4 py-2.5 text-xs font-extrabold text-emerald-700 shadow"
                      >
                        💎 Obuna olish
                      </button>
                    </div>
                  </section>
                )}

                {/* Opened without Telegram identity: results go to a shared guest account */}
                {!data.actor.is_telegram && (
                  <section className="rounded-2xl border border-amber-400/60 bg-amber-100/80 p-3 text-xs font-semibold text-amber-900 dark:bg-amber-500/15 dark:text-amber-200">
                    Siz mehmon rejimidasiz — natijalaringiz saqlanmaydi. Mini App'ni @{data.actor.bot_username} botidagi
                    “Mini App” tugmasi orqali oching.
                  </section>
                )}

                {/* 10-Question Placement Test Banner for new learners */}
                {profile.answered_count === 0 && (
                  <section className="glass-panel rounded-3xl border-2 border-sky-400/50 bg-gradient-to-r from-sky-500/15 via-indigo-500/10 to-emerald-500/15 p-5">
                    <div className="flex flex-wrap items-center justify-between gap-3">
                      <div className="min-w-0 flex-1">
                        <span className="inline-flex items-center gap-1 rounded-full bg-sky-600 px-2.5 py-0.5 text-[10px] font-bold text-white">
                          🎯 Boshlang‘ich Diagnostika
                        </span>
                        <h2 className="mt-1.5 text-base font-extrabold text-slate-950 dark:text-white">
                          10 talik aralash test bilan darajangizni aniqlang!
                        </h2>
                        <p className="mt-0.5 text-xs text-slate-600 dark:text-slate-300">
                          Testdan so‘ng tizim sizni avtomatik o‘zingizning darajangizga mos bo‘limga yo‘naltiradi.
                        </p>
                      </div>
                      <button
                        type="button"
                        onClick={() => launchQuiz("daily10")}
                        className="btn-push shrink-0 rounded-2xl bg-gradient-to-r from-sky-600 to-indigo-600 px-5 py-3 text-xs font-bold text-white shadow-md"
                      >
                        10 talik Testni Boshlash →
                      </button>
                    </div>
                  </section>
                )}

                {/* Hero Profile Glass Card */}
                <section className="glass-panel glass-shine relative overflow-hidden rounded-3xl p-5 sm:p-6">
                  <div className="flex flex-wrap items-start justify-between gap-4">
                    <div>
                      <div className="inline-flex items-center gap-1.5 rounded-full border border-slate-900/10 bg-white/80 px-2.5 py-1 text-[11px] font-bold text-slate-700 dark:border-white/10 dark:bg-white/10 dark:text-slate-200">
                        <Crown className="h-3.5 w-3.5 text-amber-500" />
                        {profile.rank_badge}
                      </div>
                      <h1 className="mt-2.5 text-2xl font-bold tracking-tight text-slate-950 dark:text-white">
                        Salom, {profile.first_name}!
                      </h1>
                      <p className="mt-1 text-xs font-medium text-slate-500 dark:text-slate-400">
                        Reyting #{profile.rank_pos} / {profile.total_users} · {data.stats.total_questions} ta savol (A1–C1)
                      </p>
                    </div>

                    <div className="rounded-2xl border border-sky-500/20 bg-sky-500/10 px-3.5 py-2 text-right">
                      <span className="text-[10px] font-bold tracking-wider uppercase text-sky-700 dark:text-sky-300">
                        Taxminiy Natija
                      </span>
                      <p className="text-base font-extrabold text-slate-950 dark:text-white">
                        {profile.ielts_band}
                      </p>
                      <p className="text-[11px] font-medium text-slate-600 dark:text-slate-300">
                        {profile.cefr}
                      </p>
                    </div>
                  </div>

                  {/* XP tier bar */}
                  <div className="mt-4">
                    <div className="mb-1.5 flex items-center justify-between text-[11px] font-semibold text-slate-600 dark:text-slate-400">
                      <span>Keyingi daraja: {tier.label}</span>
                      <span>
                        {profile.xp} / {tier.max} XP
                      </span>
                    </div>
                    <div className="h-2 overflow-hidden rounded-full bg-slate-900/10 dark:bg-white/10">
                      <div
                        className="h-full rounded-full bg-gradient-to-r from-amber-500 via-orange-400 to-sky-500 transition-all duration-500"
                        style={{ width: `${tierPct}%` }}
                      />
                    </div>
                  </div>

                  {/* Stat pills */}
                  <div className="mt-4 grid grid-cols-3 gap-2.5">
                    <div className="ed-card rounded-2xl p-3">
                      <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">Aniqlik</p>
                      <p className="mt-0.5 text-base font-bold">{profile.accuracy_pct}%</p>
                    </div>
                    <div className="ed-card rounded-2xl p-3">
                      <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">Xatolar</p>
                      <p className="mt-0.5 text-base font-bold text-rose-500">
                        {profile.pending_errors} ta
                      </p>
                    </div>
                    <div className="ed-card rounded-2xl p-3">
                      <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400">SRS So'zlar</p>
                      <p className="mt-0.5 text-base font-bold text-emerald-500">
                        {profile.srs_mastered}/{data.stats.srs_total}
                      </p>
                    </div>
                  </div>
                </section>

                {/* 4 Sprint Modes */}
                <section className="grid grid-cols-2 gap-3">
                  <button
                    type="button"
                    onClick={() => launchQuiz("smart")}
                    className="glass-panel btn-push group rounded-3xl p-4 text-left transition hover:-translate-y-0.5"
                  >
                    <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-sky-500/15 text-sky-500">
                      <Brain className="h-5 w-5" />
                    </div>
                    <h3 className="mt-3 text-sm font-bold text-slate-950 dark:text-white">
                      Smart Adaptive
                    </h3>
                    <p className="mt-0.5 text-[11px] leading-snug text-slate-500 dark:text-slate-400">
                      Zaif mavzu va xatolarga mos 10 savol
                    </p>
                  </button>

                  <button
                    type="button"
                    onClick={() => launchQuiz("daily10")}
                    className="glass-panel btn-push group rounded-3xl p-4 text-left transition hover:-translate-y-0.5"
                  >
                    <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-amber-500/15 text-amber-500">
                      <Zap className="h-5 w-5" />
                    </div>
                    <h3 className="mt-3 text-sm font-bold text-slate-950 dark:text-white">
                      Kunlik 10 Sprint
                    </h3>
                    <p className="mt-0.5 text-[11px] leading-snug text-slate-500 dark:text-slate-400">
                      3 daqiqalik tezkor grammatika & C1
                    </p>
                  </button>

                  <button
                    type="button"
                    onClick={() => launchQuiz("diag20")}
                    className="glass-panel btn-push group rounded-3xl p-4 text-left transition hover:-translate-y-0.5"
                  >
                    <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-emerald-500/15 text-emerald-500">
                      <Award className="h-5 w-5" />
                    </div>
                    <h3 className="mt-3 text-sm font-bold text-slate-950 dark:text-white">
                      Diagnostic 20
                    </h3>
                    <p className="mt-0.5 text-[11px] leading-snug text-slate-500 dark:text-slate-400">
                      CEFR va IELTS Band aniqlash testi
                    </p>
                  </button>

                  <button
                    type="button"
                    onClick={() => launchQuiz("marathon50")}
                    className="glass-panel btn-push group rounded-3xl p-4 text-left transition hover:-translate-y-0.5"
                  >
                    <div className="flex h-10 w-10 items-center justify-center rounded-2xl bg-indigo-500/15 text-indigo-500">
                      <Trophy className="h-5 w-5" />
                    </div>
                    <h3 className="mt-3 text-sm font-bold text-slate-950 dark:text-white">
                      Marafon 50
                    </h3>
                    <p className="mt-0.5 text-[11px] leading-snug text-slate-500 dark:text-slate-400">
                      Katta imtihon chidamlilik sinovi
                    </p>
                  </button>
                </section>

                {/* 6 English Skill Tracks + Units */}
                <section className="space-y-2.5">
                  <div className="flex items-center justify-between px-1">
                    <h2 className="text-sm font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                      Yo'nalishlar & Modullar
                    </h2>
                    <span className="text-xs font-semibold text-slate-500">
                      {data.categories.length} ta bo'lim
                    </span>
                  </div>

                  {data.categories.map((cat) => {
                    const isOpen = openCatId === cat.id;
                    return (
                      <div key={cat.id} className="glass-panel overflow-hidden rounded-3xl">
                        <button
                          type="button"
                          onClick={() => setOpenCatId(isOpen ? null : cat.id)}
                          className="flex w-full items-center justify-between gap-3 p-4 text-left"
                        >
                          <div className="min-w-0">
                            <h3 className="truncate text-sm font-bold text-slate-950 dark:text-white">
                              {cat.title}
                            </h3>
                            <p className="mt-0.5 line-clamp-1 text-xs text-slate-500 dark:text-slate-400">
                              {cat.description}
                            </p>
                          </div>
                          <div className="flex shrink-0 items-center gap-2">
                            <span className="rounded-xl bg-slate-900/5 px-2.5 py-1 text-[11px] font-bold dark:bg-white/10">
                              {cat.q_count} savol
                            </span>
                            <ChevronDown
                              className={`h-4 w-4 text-slate-400 transition-transform ${
                                isOpen ? "rotate-180" : ""
                              }`}
                            />
                          </div>
                        </button>

                        {isOpen && (() => {
                          const trackOf = (num: number) =>
                            num > 100 && num < 200 ? "grammar" : "vocab";
                          const hasTracks = cat.units.length > 10;
                          const gCnt = cat.units.filter((u) => trackOf(u.unit_number) === "grammar").length;
                          const vCnt = cat.units.filter((u) => trackOf(u.unit_number) === "vocab").length;
                          const qLower = academySearch.trim().toLowerCase();
                          const visibleUnits = cat.units.filter((u) => {
                            if (hasTracks && academyTrack !== "all" && trackOf(u.unit_number) !== academyTrack) {
                              return false;
                            }
                            if (qLower && !u.title.toLowerCase().includes(qLower)) return false;
                            return true;
                          });
                          return (
                            <div className="space-y-2 border-t border-slate-900/10 px-4 pt-3 pb-4 dark:border-white/10">
                              {hasTracks && (
                                <div className="space-y-2 pb-1">
                                  <div className="flex flex-wrap gap-1.5">
                                    {[
                                      { id: "all" as const, label: `Barchasi (${cat.units.length})` },
                                      ...(gCnt ? [{ id: "grammar" as const, label: `📘 Grammar (${gCnt})` }] : []),
                                      ...(vCnt ? [{ id: "vocab" as const, label: `📚 Vocabulary (${vCnt})` }] : []),
                                    ].map((pill) => (
                                      <button
                                        key={pill.id}
                                        type="button"
                                        onClick={() => setAcademyTrack(pill.id)}
                                        className={`rounded-full px-2.5 py-1 text-[11px] font-bold transition ${
                                          academyTrack === pill.id
                                            ? "bg-slate-950 text-white dark:bg-white dark:text-slate-950"
                                            : "bg-slate-900/5 text-slate-600 dark:bg-white/10 dark:text-slate-300"
                                        }`}
                                      >
                                        {pill.label}
                                      </button>
                                    ))}
                                  </div>
                                  <input
                                    type="search"
                                    value={academySearch}
                                    onChange={(e) => setAcademySearch(e.target.value)}
                                    placeholder="Mavzu nomidan qidirish..."
                                    className="w-full rounded-xl border border-slate-900/10 bg-white/80 px-3 py-1.5 text-xs outline-none focus:border-sky-500 dark:border-white/10 dark:bg-white/5"
                                  />
                                </div>
                              )}
                              {visibleUnits.map((u) => (
                                <div
                                  key={u.id}
                                  className="ed-card flex items-center justify-between gap-3 rounded-2xl p-3"
                                >
                                  <div className="min-w-0">
                                    <p className="truncate text-xs font-bold text-slate-900 dark:text-white sm:text-sm">
                                      {u.unit_number >= 100 || u.title.startsWith("Unit")
                                        ? u.title
                                        : `Unit ${u.unit_number} · ${u.title}`}
                                    </p>
                                    <p className="text-[11px] text-slate-500">
                                      {u.q_count} ta savol ·{" "}
                                      <span
                                        className={
                                          u.is_free === 0
                                            ? "font-bold text-[#D4A843]"
                                            : "font-semibold text-emerald-600 dark:text-emerald-400"
                                        }
                                      >
                                        {u.is_free === 0 ? "🔒 Premium" : "Bepul"}
                                      </span>
                                    </p>
                                  </div>
                                  <button
                                    type="button"
                                    onClick={() => launchQuiz("unit", u.id)}
                                    className="btn-push inline-flex shrink-0 items-center gap-1.5 rounded-xl bg-slate-950 px-3 py-1.5 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                                  >
                                    <Play className="h-3 w-3" />
                                    Yechish
                                  </button>
                                </div>
                              ))}
                              {visibleUnits.length === 0 && (
                                <p className="py-3 text-center text-xs text-slate-500">
                                  Mos mavzu topilmadi.
                                </p>
                              )}
                            </div>
                          );
                        })()}
                      </div>
                    );
                  })}
                </section>
              </div>
            )}

            {tab === "errors" && (
              <section className="space-y-4">
                <div className="glass-panel rounded-3xl p-5">
                  <div className="flex flex-wrap items-center justify-between gap-3">
                    <div>
                      <h2 className="text-lg font-bold text-slate-950 dark:text-white">
                        Xatolar Laboratoriyasi
                      </h2>
                      <p className="text-xs text-slate-500 dark:text-slate-400">
                        Testda xato qilgan savollaringiz avtomatik shu yerda to'planadi. Qayta to'g'ri yechsangiz, o'chiriladi.
                      </p>
                    </div>
                    <div className="flex items-center gap-2">
                      <button
                        type="button"
                        disabled={!errorItems.length}
                        onClick={() => launchQuiz("errors")}
                        className="btn-push inline-flex items-center gap-1.5 rounded-2xl bg-rose-600 px-3.5 py-2 text-xs font-bold text-white disabled:opacity-40"
                      >
                        <Play className="h-3.5 w-3.5" />
                        Xatolarni yechish ({errorItems.length})
                      </button>
                      {errorItems.length > 0 && (
                        <button
                          type="button"
                          onClick={handleClearErrors}
                          className="btn-push rounded-2xl border border-slate-900/10 bg-white/75 px-3 py-2 text-xs font-semibold text-slate-600 dark:border-white/10 dark:bg-white/[0.06] dark:text-slate-300"
                        >
                          Tozalash
                        </button>
                      )}
                    </div>
                  </div>
                </div>

                {errorsLoading ? (
                  <div className="glass-panel rounded-3xl p-8 text-center text-xs text-slate-500">
                    Xatolar yuklanmoqda...
                  </div>
                ) : errorItems.length === 0 ? (
                  <div className="glass-panel rounded-3xl p-8 text-center">
                    <CheckCircle2 className="mx-auto h-10 w-10 text-emerald-500" />
                    <h3 className="mt-2 text-base font-bold">Xatolar daftari toza!</h3>
                    <p className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                      Hozircha qayta ishlashga muhtoj xato topilmadi.
                    </p>
                  </div>
                ) : (
                  <div className="space-y-3">
                    {errorItems.map((item, idx) => (
                      <div key={item.id ?? idx} className="glass-panel rounded-3xl p-4">
                        <div className="mb-2 flex items-center justify-between gap-2 text-[11px] font-bold">
                          <span className="rounded-full bg-rose-500/10 px-2.5 py-0.5 text-rose-600 dark:text-rose-300">
                            {item.topic_label || "Grammar"}
                          </span>
                          <span className="text-slate-500">{item.wrong_count || 1} marta xato</span>
                        </div>
                        <p className="text-sm font-semibold text-slate-950 dark:text-white">
                          {item.prompt}
                        </p>
                        <p className="mt-2 text-xs font-semibold text-emerald-600 dark:text-emerald-400">
                          To'g'ri javob: {item.options[item.correct_index]}
                        </p>
                        {item.explanation && (
                          <p className="mt-1 text-xs text-slate-600 dark:text-slate-400">
                            {item.explanation}
                          </p>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </section>
            )}

            {tab === "vocab" && (
              <section className="space-y-4">
                {/* Sub-tabs */}
                <div className="glass-panel flex gap-1.5 rounded-2xl p-1.5">
                  <button
                    type="button"
                    onClick={() => setVocabSubTab("srs")}
                    className={`flex-1 rounded-xl px-3 py-2 text-xs font-bold transition ${
                      vocabSubTab === "srs"
                        ? "bg-slate-950 text-white dark:bg-white dark:text-slate-950"
                        : "text-slate-600 dark:text-slate-300"
                    }`}
                  >
                    SRS Karta ({dueSrsCount})
                  </button>
                  <button
                    type="button"
                    onClick={() => setVocabSubTab("dict")}
                    className={`flex-1 rounded-xl px-3 py-2 text-xs font-bold transition ${
                      vocabSubTab === "dict"
                        ? "bg-slate-950 text-white dark:bg-white dark:text-slate-950"
                        : "text-slate-600 dark:text-slate-300"
                    }`}
                  >
                    Jonli Lug'at
                  </button>
                  <button
                    type="button"
                    onClick={() => setVocabSubTab("cards")}
                    className={`flex-1 rounded-xl px-3 py-2 text-xs font-bold transition ${
                      vocabSubTab === "cards"
                        ? "bg-slate-950 text-white dark:bg-white dark:text-slate-950"
                        : "text-slate-600 dark:text-slate-300"
                    }`}
                  >
                    Idioms ({cards.length})
                  </button>
                </div>

                {vocabSubTab === "srs" && currentSrs && (
                  <div className="space-y-4">
                    <div className="perspective-1000">
                      <div
                        role="button"
                        tabIndex={0}
                        onClick={() => setSrsFlipped((f) => !f)}
                        onKeyDown={(e) => e.key === "Enter" && setSrsFlipped((f) => !f)}
                        className={`preserve-3d relative min-h-[260px] w-full cursor-pointer transition-transform duration-500 ${
                          srsFlipped ? "rotate-y-180" : ""
                        }`}
                      >
                        {/* Front of SRS card */}
                        <div className="backface-hidden glass-panel absolute inset-0 flex flex-col justify-between rounded-3xl p-6">
                          <div className="flex items-center justify-between text-xs font-semibold text-slate-500">
                            <span>{currentSrs.unit_title}</span>
                            <span>
                              Karta {srsIndex + 1}/{srsWords.length} · Mastery {currentSrs.mastery_level}/4
                            </span>
                          </div>
                          <div className="my-auto text-center">
                            <span className="rounded-full bg-amber-500/15 px-2.5 py-0.5 text-[11px] font-bold text-amber-600 dark:text-amber-400">
                              {currentSrs.part_of_speech}
                            </span>
                            <h3 className="mt-2 text-3xl font-extrabold tracking-tight text-slate-950 dark:text-white">
                              {currentSrs.word}
                            </h3>
                            <p className="mt-1 font-mono text-sm text-sky-600 dark:text-sky-400">
                              {currentSrs.ipa}
                            </p>
                          </div>
                          <div className="flex items-center justify-between">
                            <span className="text-[11px] text-slate-400">
                              Tarjimani ko'rish uchun bosing
                            </span>
                            <button
                              type="button"
                              onClick={(e) => {
                                e.stopPropagation();
                                void playAudio(currentSrs.word, `srs-${currentSrs.id}`);
                              }}
                              className="btn-push inline-flex items-center gap-1.5 rounded-xl bg-slate-950 px-3 py-1.5 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                            >
                              <SoundWave active={speakingKey === `srs-${currentSrs.id}`} />
                              Talaffuz
                            </button>
                          </div>
                        </div>

                        {/* Back of SRS card */}
                        <div className="backface-hidden rotate-y-180 glass-panel absolute inset-0 flex flex-col justify-between rounded-3xl p-6">
                          <div className="flex items-center justify-between text-xs font-bold text-emerald-600 dark:text-emerald-400">
                            <span>O'zbekcha ma'nosi</span>
                            <RotateCcw className="h-4 w-4" />
                          </div>
                          <div className="space-y-2.5">
                            <h3 className="text-2xl font-bold text-slate-950 dark:text-white">
                              {currentSrs.translation_uz}
                            </h3>
                            <p className="text-xs leading-relaxed text-slate-600 dark:text-slate-300">
                              {currentSrs.definition_en}
                            </p>
                            <div className="ed-card rounded-2xl p-3 text-xs">
                              <p className="font-semibold text-slate-900 dark:text-white">
                                "{currentSrs.example_en}"
                              </p>
                              <p className="mt-1 text-slate-500">{currentSrs.example_uz}</p>
                            </div>
                          </div>
                          <div className="flex justify-end">
                            <button
                              type="button"
                              onClick={(e) => {
                                e.stopPropagation();
                                void playAudio(currentSrs.example_en, `ex-${currentSrs.id}`);
                              }}
                              className="btn-push inline-flex items-center gap-1.5 rounded-xl border border-slate-900/10 bg-white/80 px-3 py-1.5 text-xs font-semibold dark:border-white/10 dark:bg-white/10"
                            >
                              <SoundWave active={speakingKey === `ex-${currentSrs.id}`} />
                              Misolni eshitish
                            </button>
                          </div>
                        </div>
                      </div>
                    </div>

                    <div className="grid grid-cols-2 gap-3">
                      <button
                        type="button"
                        onClick={() => handleSrsAction(false)}
                        className="btn-push glass-panel flex items-center justify-center gap-2 rounded-2xl py-3.5 text-xs font-bold text-amber-600 dark:text-amber-400"
                      >
                        <RefreshCw className="h-4 w-4" />
                        Qayta ko'raman (+3 XP)
                      </button>
                      <button
                        type="button"
                        onClick={() => handleSrsAction(true)}
                        className="btn-push flex items-center justify-center gap-2 rounded-2xl bg-emerald-600 py-3.5 text-xs font-bold text-white"
                      >
                        <CheckCircle2 className="h-4 w-4" />
                        Yodladim (+10 XP)
                      </button>
                    </div>
                  </div>
                )}

                {vocabSubTab === "dict" && (
                  <div className="space-y-3">
                    <form onSubmit={handleDictSearch} className="glass-panel flex gap-2 rounded-2xl p-2">
                      <input
                        type="text"
                        value={dictQuery}
                        onChange={(e) => setDictQuery(e.target.value)}
                        placeholder="So'z kiriting (masalan: ubiquitous, resilient)..."
                        className="min-w-0 flex-1 bg-transparent px-3 py-2 text-sm outline-none"
                      />
                      <button
                        type="submit"
                        disabled={dictLoading}
                        className="btn-push inline-flex items-center gap-1.5 rounded-xl bg-slate-950 px-4 py-2 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                      >
                        <Search className="h-3.5 w-3.5" />
                        {dictLoading ? "Qidirilmoqda..." : "Qidirish"}
                      </button>
                    </form>

                    {dictResult && (
                      <div className="glass-panel space-y-3 rounded-3xl p-5">
                        <div className="flex items-center justify-between gap-2">
                          <div>
                            <h3 className="text-xl font-extrabold text-slate-950 dark:text-white">
                              {dictResult.lookup.word}
                            </h3>
                            {dictResult.lookup.ipa && (
                              <p className="font-mono text-xs text-sky-600 dark:text-sky-400">
                                {dictResult.lookup.ipa}
                              </p>
                            )}
                          </div>
                          <button
                            type="button"
                            onClick={() => playAudio(dictResult.lookup.word, "dict-main")}
                            className="btn-push inline-flex items-center gap-1.5 rounded-xl bg-sky-600 px-3.5 py-2 text-xs font-bold text-white"
                          >
                            <SoundWave active={speakingKey === "dict-main"} />
                            UK Audio
                          </button>
                        </div>

                        {dictResult.lookup.found && dictResult.lookup.meanings?.length ? (
                          <div className="space-y-2">
                            {dictResult.lookup.meanings.map((m, i) => (
                              <div key={i} className="ed-card rounded-2xl p-3 text-xs">
                                <span className="font-bold uppercase text-amber-600 dark:text-amber-400">
                                  {m.pos}
                                </span>
                                <p className="mt-1 text-slate-800 dark:text-slate-200">{m.definition}</p>
                                {m.example && (
                                  <p className="mt-1 italic text-slate-500">"{m.example}"</p>
                                )}
                              </div>
                            ))}
                          </div>
                        ) : (
                          <p className="text-xs text-slate-500">
                            Onlayn lug'atdan aniq ta'rif topilmadi, lekin talaffuz audio tayyor.
                          </p>
                        )}
                      </div>
                    )}
                  </div>
                )}

                {vocabSubTab === "cards" && (
                  <div className="space-y-3">
                    <div className="glass-panel space-y-2.5 rounded-2xl p-3">
                      <div className="flex flex-wrap gap-1.5">
                        {[
                          { id: "all", label: "Barchasi" },
                          { id: "idiom", label: "Idioms" },
                          { id: "phrasal", label: "Phrasal Verbs" },
                          { id: "nuance", label: "So'z farqlari" },
                        ].map((f) => (
                          <button
                            key={f.id}
                            type="button"
                            onClick={() => {
                              setCardKind(f.id);
                              void loadCardsAndSrs(f.id, cardQuery);
                            }}
                            className={`rounded-xl px-3 py-1.5 text-xs font-bold transition ${
                              cardKind === f.id
                                ? "bg-amber-500 text-slate-950"
                                : "bg-slate-900/5 text-slate-600 dark:bg-white/10 dark:text-slate-300"
                            }`}
                          >
                            {f.label}
                          </button>
                        ))}
                      </div>
                      <input
                        type="text"
                        value={cardQuery}
                        onChange={(e) => {
                          setCardQuery(e.target.value);
                          scheduleCardSearch(cardKind, e.target.value);
                        }}
                        placeholder="Ibora yoki tarjima qidiring..."
                        className="w-full rounded-xl border border-slate-900/10 bg-white/70 px-3 py-2 text-xs outline-none dark:border-white/10 dark:bg-white/[0.05]"
                      />
                    </div>

                    <div className="grid gap-3 sm:grid-cols-2">
                      {cards.map((c) => (
                        <div key={c.id} className="glass-panel flex flex-col justify-between rounded-3xl p-4">
                          <div>
                            <div className="flex items-start justify-between gap-2">
                              <div>
                                <span className="text-[10px] font-bold uppercase tracking-wider text-amber-600 dark:text-amber-400">
                                  {c.kind}
                                </span>
                                <h4 className="mt-0.5 text-sm font-bold text-slate-950 dark:text-white">
                                  {c.term_en}
                                </h4>
                              </div>
                              <button
                                type="button"
                                onClick={() => playAudio(c.term_en, `card-${c.id}`)}
                                className="btn-push flex h-8 w-8 shrink-0 items-center justify-center rounded-xl bg-slate-900/5 text-slate-700 dark:bg-white/10 dark:text-slate-200"
                              >
                                <SoundWave active={speakingKey === `card-${c.id}`} />
                              </button>
                            </div>
                            <p className="mt-1.5 text-xs font-semibold text-sky-600 dark:text-sky-400">
                              {c.short_uz}
                            </p>
                            <p className="mt-1 text-xs leading-relaxed text-slate-600 dark:text-slate-300">
                              {c.explanation_uz}
                            </p>
                          </div>
                          {c.example_en && (
                            <p className="mt-2.5 border-t border-slate-900/5 pt-2 text-[11px] italic text-slate-500 dark:border-white/10">
                              "{c.example_en}"
                            </p>
                          )}
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </section>
            )}

            {tab === "studio" && data && (
              <section className="space-y-4">
                {/* PDF Guides */}
                <div className="glass-panel rounded-3xl p-5">
                  <div className="mb-3 flex items-center gap-2">
                    <FileText className="h-5 w-5 text-amber-500" />
                    <h2 className="text-base font-bold text-slate-950 dark:text-white">
                      PDF Qo'llanmalar Kutubxonasi
                    </h2>
                  </div>
                  <div className="grid gap-2.5 sm:grid-cols-2">
                    {PDF_GUIDES.map((g) => (
                      <a
                        key={g.kind}
                        href={`/api/miniapp/pdf/${g.kind}`}
                        target="_blank"
                        rel="noreferrer"
                        onClick={(e) => {
                          e.preventDefault();
                          openExternal(`/api/miniapp/pdf/${g.kind}`);
                        }}
                        className="ed-card btn-push flex items-center justify-between gap-3 rounded-2xl p-3.5 transition hover:border-amber-500/40"
                      >
                        <div className="min-w-0">
                          <p className="truncate text-xs font-bold text-slate-950 dark:text-white sm:text-sm">
                            {g.title}
                          </p>
                          <p className="mt-0.5 truncate text-[11px] text-slate-500">{g.subtitle}</p>
                        </div>
                        <span className="shrink-0 rounded-xl bg-amber-500/15 px-2.5 py-1 text-[11px] font-bold text-amber-600 dark:text-amber-400">
                          {g.badge} ⬇
                        </span>
                      </a>
                    ))}
                  </div>
                </div>

                {/* Custom Quiz Creator */}
                <div className="glass-panel space-y-4 rounded-3xl p-5">
                  <div className="flex items-center justify-between gap-2">
                    <div className="flex items-center gap-2">
                      <FileSpreadsheet className="h-5 w-5 text-sky-500" />
                      <h2 className="text-base font-bold text-slate-950 dark:text-white">
                        Test Yaratish Studiyasi
                      </h2>
                    </div>
                    <input
                      ref={fileInputRef}
                      type="file"
                      accept=".docx,.xlsx,.txt,.csv,.pdf"
                      className="hidden"
                      onChange={handleFileUpload}
                    />
                    <button
                      type="button"
                      disabled={studioBusy}
                      onClick={() => fileInputRef.current?.click()}
                      className="btn-push inline-flex items-center gap-1.5 rounded-xl bg-sky-600 px-3 py-1.5 text-xs font-bold text-white"
                    >
                      <Upload className="h-3.5 w-3.5" />
                      Word/Excel/PDF
                    </button>
                  </div>

                  <form onSubmit={handleCreateCustomFromText} className="space-y-2.5">
                    <input
                      type="text"
                      value={customTitle}
                      onChange={(e) => setCustomTitle(e.target.value)}
                      placeholder="Test nomi (masalan: Unit 7 Irregular Verbs)"
                      className="w-full rounded-2xl border border-slate-900/10 bg-white/75 px-3.5 py-2.5 text-xs outline-none dark:border-white/10 dark:bg-white/[0.05]"
                    />
                    <textarea
                      rows={4}
                      value={customRawText}
                      onChange={(e) => setCustomRawText(e.target.value)}
                      placeholder={`Matndan tez test yasash:\nHad I known, I ___ earlier. | would come | would have come* | came | will come\nHardly ___ arrived when it rained. | did he | had he* | he had | was he`}
                      className="w-full rounded-2xl border border-slate-900/10 bg-white/75 p-3.5 text-xs outline-none dark:border-white/10 dark:bg-white/[0.05]"
                    />
                    <button
                      type="submit"
                      disabled={studioBusy || !customRawText.trim()}
                      className="btn-push flex w-full items-center justify-center gap-2 rounded-2xl bg-slate-950 py-3 text-xs font-bold text-white disabled:opacity-40 dark:bg-white dark:text-slate-950"
                    >
                      <Plus className="h-4 w-4" />
                      {studioBusy ? "Yaratilmoqda..." : "Matndan Quiz Yaratish"}
                    </button>
                  </form>

                  {/* Saved Custom Quizzes */}
                  <div className="space-y-2 pt-2">
                    <h3 className="text-xs font-bold uppercase tracking-wider text-slate-500">
                      Mening Testlarim ({data.custom_quizzes.length})
                    </h3>
                    {data.custom_quizzes.length === 0 ? (
                      <p className="text-xs text-slate-500">
                        Hali shaxsiy test yaratilmagan. Yuqoridan fayl yuklang yoki savol matnini kiriting.
                      </p>
                    ) : (
                      data.custom_quizzes.map((qz) => (
                        <div
                          key={qz.id}
                          className="ed-card flex items-center justify-between gap-2 rounded-2xl p-3"
                        >
                          <div className="min-w-0">
                            <p className="truncate text-xs font-bold text-slate-950 dark:text-white">
                              {qz.title}
                            </p>
                            <p className="text-[11px] text-slate-500">{qz.question_count} ta savol</p>
                          </div>
                          <div className="flex shrink-0 items-center gap-1.5">
                            <button
                              type="button"
                              onClick={() => launchQuiz("custom", qz.id)}
                              className="btn-push rounded-xl bg-slate-950 px-3 py-1.5 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                            >
                              Yechish
                            </button>
                            <button
                              type="button"
                              onClick={() => handleDeleteCustomQuiz(qz.id)}
                              className="btn-push rounded-xl border border-rose-500/20 bg-rose-500/10 p-1.5 text-rose-500"
                              aria-label="O'chirish"
                            >
                              <Trash2 className="h-3.5 w-3.5" />
                            </button>
                          </div>
                        </div>
                      ))
                    )}
                  </div>
                </div>
              </section>
            )}

            {tab === "radar" && data && profile && (
              <section className="space-y-4">
                {/* Topic Radar */}
                <div className="glass-panel rounded-3xl p-5">
                  <div className="mb-3 flex items-center justify-between gap-2">
                    <div>
                      <h2 className="text-base font-bold text-slate-950 dark:text-white">
                        Mavzular Radari
                      </h2>
                      <p className="text-xs text-slate-500 dark:text-slate-400">
                        Eng past foizli mavzudan yuqoriga tartiblangan
                      </p>
                    </div>
                    <button
                      type="button"
                      onClick={() => launchQuiz("smart")}
                      className="btn-push rounded-xl bg-sky-600 px-3 py-1.5 text-xs font-bold text-white"
                    >
                      Smart Mashq
                    </button>
                  </div>

                  {profile.topic_radar.length === 0 ? (
                    <p className="rounded-2xl bg-slate-900/5 p-4 text-xs text-slate-500 dark:bg-white/5">
                      Hali statistika yig'ilmadi. Birinchi testni yeching!
                    </p>
                  ) : (
                    <div className="space-y-3">
                      {profile.topic_radar.map((tr) => {
                        const barColor =
                          tr.pct >= 75
                            ? "bg-emerald-500"
                            : tr.pct >= 55
                              ? "bg-amber-500"
                              : "bg-rose-500";
                        return (
                          <div key={tr.topic_label} className="space-y-1">
                            <div className="flex items-center justify-between text-xs font-semibold">
                              <span className="truncate pr-2">{tr.topic_label}</span>
                              <span>
                                {tr.pct}% ({tr.correct_cnt}/{tr.total_cnt})
                              </span>
                            </div>
                            <div className="h-2 overflow-hidden rounded-full bg-slate-900/10 dark:bg-white/10">
                              <div
                                className={`h-full rounded-full ${barColor}`}
                                style={{ width: `${Math.max(5, tr.pct)}%` }}
                              />
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  )}
                </div>

                {/* Top 10 Leaderboard */}
                <div className="glass-panel rounded-3xl p-5">
                  <div className="mb-3 flex items-center gap-2">
                    <Trophy className="h-5 w-5 text-amber-500" />
                    <h2 className="text-base font-bold text-slate-950 dark:text-white">
                      Top {access?.leaderboard_limit ?? data.leaderboard.length} Reyting
                    </h2>
                  </div>
                  {access && !access.premium && (
                    <button
                      type="button"
                      onClick={() => openExternal(subscribeUrl)}
                      className="mb-3 w-full rounded-2xl bg-gradient-to-r from-emerald-500 to-teal-500 px-3 py-2 text-xs font-bold text-white"
                    >
                      💎 Top 50 ni ko‘rish uchun obuna oling
                    </button>
                  )}
                  <div className="space-y-2">
                    {data.leaderboard.map((row) => (
                      <div
                        key={row.tg_id}
                        className={`ed-card flex items-center justify-between gap-3 rounded-2xl p-3 ${
                          row.is_me ? "border-amber-500/50 bg-amber-500/10" : ""
                        }`}
                      >
                        <div className="flex min-w-0 items-center gap-3">
                          <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-xl bg-slate-900/5 text-xs font-extrabold dark:bg-white/10">
                            {row.rank <= 3 ? ["🥇", "🥈", "🥉"][row.rank - 1] : row.rank}
                          </span>
                          <div className="min-w-0">
                            <p className="truncate text-xs font-bold text-slate-950 dark:text-white">
                              {row.first_name} {row.is_me ? "(Siz)" : ""}
                            </p>
                            <p className="truncate text-[11px] text-slate-500">
                              {row.rank_badge} · {row.ielts_band}
                            </p>
                          </div>
                        </div>
                        <div className="shrink-0 text-right">
                          <p className="text-xs font-extrabold text-amber-600 dark:text-amber-400">
                            {row.is_me ? profile.xp : row.xp} XP
                          </p>
                          <p className="text-[10px] text-slate-500">🔥 {row.streak_days}d</p>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </section>
            )}
          </>
        )}
      </main>

      {/* Bottom Floating Glass Navigation Dock */}
      {!quizSession && (
        <nav className="fixed inset-x-0 bottom-3 z-40 px-3">
          <div className="glass-panel mx-auto flex max-w-md items-center justify-between gap-1 rounded-3xl p-1.5">
            {[
              { id: "home" as MiniTab, label: "Mashq", icon: Layers },
              {
                id: "errors" as MiniTab,
                label: "Xatolar",
                icon: AlertTriangle,
                badge: profile?.pending_errors || 0,
              },
              { id: "vocab" as MiniTab, label: "Lug'at", icon: BookOpen },
              { id: "studio" as MiniTab, label: "Yaratish", icon: FileText },
              { id: "radar" as MiniTab, label: "Radar", icon: BarChart3 },
            ].map((item) => {
              const Icon = item.icon;
              const active = tab === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => {
                    triggerHaptic("light");
                    setTab(item.id);
                  }}
                  className={`relative flex flex-1 flex-col items-center gap-0.5 rounded-2xl px-2 py-2 text-[11px] font-bold transition ${
                    active
                      ? "bg-slate-950 text-white shadow-sm dark:bg-white dark:text-slate-950"
                      : "text-slate-600 hover:text-slate-950 dark:text-slate-400 dark:hover:text-white"
                  }`}
                >
                  <Icon className="h-4 w-4" />
                  <span>{item.label}</span>
                  {Boolean(item.badge) && (
                    <span className="absolute top-1 right-2 flex h-4 min-w-[16px] items-center justify-center rounded-full bg-rose-500 px-1 text-[9px] font-extrabold text-white">
                      {item.badge}
                    </span>
                  )}
                </button>
              );
            })}
          </div>
        </nav>
      )}
    </div>
  );
};

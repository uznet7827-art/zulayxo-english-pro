export interface MiniAppProfile {
  tg_id: number;
  username: string | null;
  first_name: string;
  xp: number;
  streak_days: number;
  answered_count: number;
  correct_count: number;
  accuracy_pct: number;
  cefr: string;
  ielts_band: string;
  rank_badge: string;
  rank_pos: number;
  total_users: number;
  pending_errors: number;
  srs_mastered: number;
  is_premium?: boolean;
  access?: {
    premium: boolean;
    trial_active: boolean;
    trial_days_left: number;
    trial_ends_at: string;
    full_access: boolean;
    leaderboard_limit: number;
  };
  topic_radar: Array<{
    topic_label: string;
    total_cnt: number;
    correct_cnt: number;
    pct: number;
  }>;
}

export interface BotUnitItem {
  id: number;
  category_id: number;
  unit_number: number;
  title: string;
  is_free: number;
  rule_uz?: string;
  q_count: number;
}

export interface BotCategoryItem {
  id: number;
  slug: string;
  title: string;
  description: string;
  q_count: number;
  units: BotUnitItem[];
}

export interface CustomQuizItem {
  id: number;
  owner_tg_id: number;
  title: string;
  question_count: number;
  created_at?: string;
}

export interface LeaderboardEntry {
  rank: number;
  tg_id: number;
  first_name: string;
  username: string | null;
  xp: number;
  streak_days: number;
  accuracy_pct: number;
  ielts_band: string;
  cefr: string;
  rank_badge: string;
  is_me: boolean;
}

export interface BootstrapPayload {
  actor: {
    is_telegram: boolean;
    bot_username: string;
    subscribe_url?: string;
    brand_title: string;
  };
  profile: MiniAppProfile;
  categories: BotCategoryItem[];
  custom_quizzes: CustomQuizItem[];
  leaderboard: LeaderboardEntry[];
  stats: {
    cards_total: number;
    srs_total: number;
    total_questions: number;
  };
}

export interface QuizQuestionItem {
  id?: number;
  prompt: string;
  options: string[];
  correct_index: number;
  explanation?: string;
  topic_label?: string;
  wrong_count?: number;
}

export interface QuizSessionPayload {
  mode: string;
  source_id: number | null;
  title: string;
  rule_uz?: string;
  is_free?: number;
  locked?: boolean;
  questions: QuizQuestionItem[];
}

export interface EnglishCardItem {
  id: number;
  kind: string;
  term_en: string;
  short_uz: string;
  explanation_uz: string;
  example_en?: string;
}

export interface SrsWordItem {
  id: number;
  word: string;
  ipa: string;
  part_of_speech: string;
  translation_uz: string;
  definition_en: string;
  example_en: string;
  example_uz: string;
  unit_title: string;
  mastery_level: number;
  next_review_at: number;
}

export interface DictionaryLookupResponse {
  lookup: {
    found: boolean;
    word: string;
    ipa?: string;
    meanings?: Array<{ pos: string; definition: string; example?: string }>;
  };
  cards: EnglishCardItem[];
  audio_url: string;
}

declare global {
  interface Window {
    Telegram?: {
      WebApp?: {
        initData?: string;
        ready?: () => void;
        openLink?: (url: string) => void;
        showConfirm?: (message: string, callback: (ok: boolean) => void) => void;
        openTelegramLink?: (url: string) => void;
        expand?: () => void;
        setHeaderColor?: (color: string) => void;
        setBackgroundColor?: (color: string) => void;
        setBottomBarColor?: (color: string) => void;
        colorScheme?: "light" | "dark";
        HapticFeedback?: {
          impactOccurred?: (style: "light" | "medium" | "heavy") => void;
          notificationOccurred?: (type: "error" | "success" | "warning") => void;
          selectionChanged?: () => void;
        };
      };
    };
  }
}

export function getTelegramInitData(): string {
  return window.Telegram?.WebApp?.initData || "";
}

/**
 * Open a link from inside Telegram. A plain <a target="_blank"> is ignored or
 * opens badly in the Telegram in-app webview (PDFs, t.me links), so use the
 * WebApp API there and fall back to window.open in a normal browser.
 */
export function openExternal(url: string): void {
  const absolute = new URL(url, window.location.href).toString();
  const wa = window.Telegram?.WebApp;
  try {
    if (absolute.startsWith("https://t.me/") && wa?.openTelegramLink) {
      wa.openTelegramLink(absolute);
      return;
    }
    if (wa?.openLink && getTelegramInitData()) {
      wa.openLink(absolute);
      return;
    }
  } catch {
    // fall through to the browser
  }
  window.open(absolute, "_blank", "noopener,noreferrer");
}

/** Yes/no question that also works inside Telegram (window.confirm may be blocked there). */
export function confirmAction(message: string): Promise<boolean> {
  const wa = window.Telegram?.WebApp;
  if (wa?.showConfirm && getTelegramInitData()) {
    return new Promise((resolve) => {
      try {
        wa.showConfirm?.(message, (ok) => resolve(Boolean(ok)));
      } catch {
        resolve(window.confirm(message));
      }
    });
  }
  return Promise.resolve(window.confirm(message));
}

/** Pronunciation MP3 for a word. Sent with the user's Telegram data so the
 * daily limit (60 for non-subscribers) is counted for the right person. */
export async function fetchPronunciation(text: string): Promise<Blob> {
  const headers = new Headers({ "ngrok-skip-browser-warning": "1" });
  const initData = getTelegramInitData();
  if (initData) headers.set("X-Telegram-Init-Data", initData);
  const res = await fetch(`/api/miniapp/pronounce?text=${encodeURIComponent(text)}`, { headers });
  if (!res.ok) {
    let msg = `Audio yuklanmadi (${res.status})`;
    try {
      const err = await res.json();
      if (err?.detail) msg = String(err.detail);
    } catch {
      // keep the status message
    }
    throw new Error(msg);
  }
  return res.blob();
}

export async function downloadCertificate(title: string, score: number, total: number): Promise<Blob> {
  const headers = new Headers({ "ngrok-skip-browser-warning": "1" });
  const initData = getTelegramInitData();
  if (initData) headers.set("X-Telegram-Init-Data", initData);
  const qs = `title=${encodeURIComponent(title)}&score=${encodeURIComponent(String(score))}&total=${encodeURIComponent(String(total))}`;
  const res = await fetch(`/api/miniapp/certificate?${qs}`, { headers });
  if (!res.ok) {
    throw new Error(`Sertifikat yuklanmadi (${res.status})`);
  }
  return res.blob();
}

export function triggerHaptic(type: "light" | "medium" | "success" | "error") {
  const hf = window.Telegram?.WebApp?.HapticFeedback;
  if (!hf) return;
  try {
    if (type === "success" || type === "error") {
      hf.notificationOccurred?.(type);
    } else {
      hf.impactOccurred?.(type);
    }
  } catch {
    // Ignore unsupported Telegram WebApp clients
  }
}

async function miniRequest<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers || {});
  headers.set("ngrok-skip-browser-warning", "1");
  const initData = getTelegramInitData();
  if (initData) {
    headers.set("X-Telegram-Init-Data", initData);
  }
  if (!(init.body instanceof FormData) && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const res = await fetch(path, { ...init, headers });
  if (!res.ok) {
    let msg = `So'rovda xatolik (${res.status})`;
    try {
      const err = await res.json();
      if (err?.detail) msg = String(err.detail);
    } catch {
      // Fallback status message
    }
    throw new Error(msg);
  }
  return res.json() as Promise<T>;
}

export const miniappApi = {
  bootstrap: () => miniRequest<BootstrapPayload>("/api/miniapp/bootstrap"),
  startQuiz: (mode: string, sourceId?: number) => {
    const qs = new URLSearchParams({ mode });
    if (sourceId !== undefined) qs.set("source_id", String(sourceId));
    return miniRequest<QuizSessionPayload>(`/api/miniapp/quiz?${qs.toString()}`);
  },
  submitAnswer: (body: {
    prompt: string;
    options: string[];
    correct_index: number;
    chosen_option: number;
    explanation?: string;
    topic_label?: string;
  }) =>
    miniRequest<{
      is_correct: boolean;
      xp_gain: number;
      correct_index: number;
      explanation: string;
      profile: MiniAppProfile;
    }>("/api/miniapp/quiz/answer", {
      method: "POST",
      body: JSON.stringify(body),
    }),
  getErrors: () => miniRequest<{ items: QuizQuestionItem[] }>("/api/miniapp/errors"),
  clearErrors: () =>
    miniRequest<{ cleared: number; profile: MiniAppProfile }>("/api/miniapp/errors/clear", {
      method: "POST",
    }),
  getCards: (kind = "all", q = "") => {
    const qs = new URLSearchParams({ kind });
    if (q.trim()) qs.set("q", q.trim());
    return miniRequest<{ cards: EnglishCardItem[]; srs_words: SrsWordItem[] }>(
      `/api/miniapp/cards?${qs.toString()}`
    );
  },
  reviewSrs: (wordId: number, remembered: boolean) =>
    miniRequest<{
      review: { mastery_level: number; xp: number };
      profile: MiniAppProfile;
      srs_words: SrsWordItem[];
    }>("/api/miniapp/srs/review", {
      method: "POST",
      body: JSON.stringify({ word_id: wordId, remembered }),
    }),
  lookupDictionary: (word: string) =>
    miniRequest<DictionaryLookupResponse>(
      `/api/miniapp/dictionary?word=${encodeURIComponent(word.trim())}`
    ),
  createCustomFromText: (title: string, rawText: string) =>
    miniRequest<{
      quiz_id: number;
      title: string;
      question_count: number;
      custom_quizzes: CustomQuizItem[];
    }>("/api/miniapp/custom-quizzes/parse-text", {
      method: "POST",
      body: JSON.stringify({ title, raw_text: rawText }),
    }),
  uploadCustomFile: (file: File, title: string) => {
    const fd = new FormData();
    fd.append("file", file);
    fd.append("title", title);
    return miniRequest<{
      quiz_id: number;
      title: string;
      question_count: number;
      custom_quizzes: CustomQuizItem[];
    }>("/api/miniapp/custom-quizzes/upload", {
      method: "POST",
      body: fd,
    });
  },
  deleteCustomQuiz: (quizId: number) =>
    miniRequest<{ deleted: boolean; custom_quizzes: CustomQuizItem[] }>(
      `/api/miniapp/custom-quizzes/${quizId}`,
      { method: "DELETE" }
    ),
  awardBonusXp: (amount: number, milestoneKey: string) =>
    miniRequest<{
      awarded: boolean;
      xp_gain: number;
      profile: MiniAppProfile;
    }>("/api/miniapp/bonus-xp", {
      method: "POST",
      body: JSON.stringify({ amount, milestone_key: milestoneKey }),
    }),
};

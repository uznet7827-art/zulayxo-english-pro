import type {
  AdminStats,
  AttemptHistoryItem,
  Course,
  DictionaryEntry,
  LoginResponse,
  MockExam,
  MockSubmitResponse,
  SearchResults,
  SecurityLogItem,
  UnitDetail,
  User,
  UserSessionItem,
} from "../types";

const API_BASE = (import.meta.env.VITE_API_BASE_URL as string | undefined)?.replace(/\/$/, "") || "";
const TOKEN_KEY = "linguapeak_token";
const REFRESH_KEY = "linguapeak_refresh_token";
const CACHE_PREFIX = "linguapeak_cache_";

export function getStoredToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function getStoredRefreshToken(): string | null {
  return localStorage.getItem(REFRESH_KEY);
}

export function setStoredTokens(accessToken: string | null, refreshToken?: string | null): void {
  if (accessToken) {
    localStorage.setItem(TOKEN_KEY, accessToken);
  } else {
    localStorage.removeItem(TOKEN_KEY);
  }
  if (refreshToken !== undefined) {
    if (refreshToken) {
      localStorage.setItem(REFRESH_KEY, refreshToken);
    } else {
      localStorage.removeItem(REFRESH_KEY);
    }
  }
}

let refreshPromise: Promise<boolean> | null = null;

async function tryRefreshSession(): Promise<boolean> {
  const refresh = getStoredRefreshToken();
  if (!refresh) return false;
  if (refreshPromise) return refreshPromise;

  refreshPromise = (async () => {
    try {
      const res = await fetch(`${API_BASE}/api/auth/refresh`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh_token: refresh }),
      });
      if (!res.ok) {
        setStoredTokens(null, null);
        return false;
      }
      const data = await res.json();
      setStoredTokens(data.access_token, data.refresh_token);
      return true;
    } catch {
      return false;
    } finally {
      refreshPromise = null;
    }
  })();

  return refreshPromise;
}

async function request<T>(
  path: string,
  options: RequestInit = {},
  cacheKey?: string,
  allowRefresh = true
): Promise<T> {
  const token = getStoredToken();
  const headers = new Headers(options.headers || {});
  if (!headers.has("Content-Type") && options.body) {
    headers.set("Content-Type", "application/json");
  }
  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  try {
    const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
    if (res.status === 401 && allowRefresh && !path.startsWith("/api/auth/login") && !path.startsWith("/api/auth/refresh")) {
      const refreshed = await tryRefreshSession();
      if (refreshed) {
        return request<T>(path, options, cacheKey, false);
      }
    }
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      throw new Error(data.detail || `Server xatosi (${res.status})`);
    }
    if (cacheKey) {
      try {
        localStorage.setItem(`${CACHE_PREFIX}${cacheKey}`, JSON.stringify(data));
      } catch {
        // Ignore storage quota errors
      }
    }
    return data as T;
  } catch (err) {
    if (cacheKey && (!options.method || options.method === "GET")) {
      const cached = localStorage.getItem(`${CACHE_PREFIX}${cacheKey}`);
      if (cached) {
        return JSON.parse(cached) as T;
      }
    }
    throw err;
  }
}

export const api = {
  login: (username: string, password: string) =>
    request<LoginResponse>("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ username, password }),
    }),

  verify2faLogin: (challenge_token: string, code: string) =>
    request<{ access_token: string; refresh_token: string; user: User }>("/api/auth/login/2fa", {
      method: "POST",
      body: JSON.stringify({ challenge_token, code }),
    }),

  register: (payload: { username: string; full_name: string; password: string; target_level: string }) =>
    request<{ access_token: string; refresh_token: string; user: User }>("/api/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  logout: () => request<{ logged_out: boolean }>("/api/auth/logout", { method: "POST" }),

  logoutAll: () => request<{ logged_out_all: boolean }>("/api/auth/logout-all", { method: "POST" }),

  getSessions: () =>
    request<{ sessions: UserSessionItem[]; security_logs: SecurityLogItem[] }>("/api/auth/sessions"),

  revokeSession: (sessionId: number) =>
    request<{ revoked: boolean; id: number }>(`/api/auth/sessions/${sessionId}`, { method: "DELETE" }),

  changePassword: (current_password: string, new_password: string) =>
    request<{ changed: boolean }>("/api/auth/change-password", {
      method: "POST",
      body: JSON.stringify({ current_password, new_password }),
    }),

  setup2fa: () => request<{ secret: string; otpauth_uri: string }>("/api/auth/2fa/setup", { method: "POST" }),

  enable2fa: (code: string) =>
    request<{ totp_enabled: boolean; recovery_codes: string[] }>("/api/auth/2fa/enable", {
      method: "POST",
      body: JSON.stringify({ code }),
    }),

  disable2fa: (password: string, code: string) =>
    request<{ totp_enabled: boolean }>("/api/auth/2fa/disable", {
      method: "POST",
      body: JSON.stringify({ password, code }),
    }),

  requestTelegramOtp: (telegram_handle: string, full_name: string) =>
    request<{ message: string; telegram_handle: string; demo_code?: string; expires_in_seconds: number }>(
      "/api/auth/telegram/request",
      { method: "POST", body: JSON.stringify({ telegram_handle, full_name }) }
    ),

  verifyTelegramOtp: (telegram_handle: string, code: string) =>
    request<{ access_token: string; refresh_token: string; user: User }>("/api/auth/telegram/verify", {
      method: "POST",
      body: JSON.stringify({ telegram_handle, code }),
    }),

  verifyTelegramMagic: (token: string) =>
    request<{ access_token: string; refresh_token: string; user: User }>("/api/auth/telegram/magic", {
      method: "POST",
      body: JSON.stringify({ token }),
    }),

  verifyTelegramWebApp: (init_data: string) =>
    request<{ access_token: string; refresh_token: string; user: User }>("/api/auth/telegram/webapp", {
      method: "POST",
      body: JSON.stringify({ init_data }),
    }),

  getMe: () => request<{ user: User }>("/api/auth/me"),

  getCourses: () => request<{ courses: Course[] }>("/api/courses", {}, "courses"),

  getUnit: (unitId: number) => request<{ unit: UnitDetail }>(`/api/units/${unitId}`, {}, `unit_${unitId}`),

  submitUnitQuiz: (unitId: number, answers: Record<number, number>) =>
    request<{
      unit_id: number;
      score: number;
      total: number;
      percentage: number;
      completed: boolean;
      xp_earned: number;
      saved: boolean;
      details: Array<{
        question_id: number;
        prompt: string;
        options: string[];
        selected_index: number | null;
        correct_index: number;
        is_correct: boolean;
        explanation_uz: string;
        explanation_en: string;
        topic_tag: string;
      }>;
    }>(`/api/units/${unitId}/submit`, {
      method: "POST",
      body: JSON.stringify({ answers }),
    }),

  updateWordMastery: (word_id: number, status: "learning" | "mastered") =>
    request<{ word_id: number; status: string }>("/api/flashcards/mastery", {
      method: "POST",
      body: JSON.stringify({ word_id, status }),
    }),

  getMocks: () => request<{ mocks: MockExam[] }>("/api/mocks", {}, "mocks"),

  getMockDetail: (mockId: number) => request<{ mock: MockExam }>(`/api/mocks/${mockId}`, {}, `mock_${mockId}`),

  submitMock: (mockId: number, answers: Record<number, number>, duration_seconds: number) =>
    request<MockSubmitResponse>(`/api/mocks/${mockId}/submit`, {
      method: "POST",
      body: JSON.stringify({ answers, duration_seconds }),
    }),

  getAttempts: () =>
    request<{
      attempts: AttemptHistoryItem[];
      stats: { mastered_words: number; completed_units: number; total_attempts: number };
    }>("/api/attempts"),

  search: (q: string) => request<SearchResults>(`/api/search?q=${encodeURIComponent(q)}`),

  lookupDictionary: (word: string) =>
    request<DictionaryEntry>(`/api/dictionary/${encodeURIComponent(word)}`, {}, `dict_${word.toLowerCase()}`),

  // Admin
  getAdminStats: () => request<AdminStats>("/api/admin/stats"),
  createCourse: (payload: {
    slug: string;
    title_uz: string;
    title_en: string;
    subtitle_uz: string;
    subtitle_en: string;
    level: string;
    badge: string;
    accent_color: string;
  }) => request("/api/admin/courses", { method: "POST", body: JSON.stringify(payload) }),
  deleteCourse: (courseId: number) => request(`/api/admin/courses/${courseId}`, { method: "DELETE" }),
  createUnit: (payload: {
    course_id: number;
    unit_number: number;
    title_uz: string;
    title_en: string;
    summary_uz: string;
    summary_en: string;
    grammar_title: string;
    grammar_markdown: string;
    common_mistake_uz: string;
  }) => request("/api/admin/units", { method: "POST", body: JSON.stringify(payload) }),
  createVocabulary: (payload: {
    unit_id: number;
    word: string;
    ipa: string;
    part_of_speech: string;
    translation_uz: string;
    definition_en: string;
    example_en: string;
    example_uz: string;
  }) => request("/api/admin/vocabulary", { method: "POST", body: JSON.stringify(payload) }),
  createQuestion: (payload: {
    unit_id: number | null;
    mock_id: number | null;
    prompt: string;
    options: string[];
    correct_index: number;
    explanation_uz: string;
    explanation_en: string;
    topic_tag: string;
  }) => request("/api/admin/questions", { method: "POST", body: JSON.stringify(payload) }),
};

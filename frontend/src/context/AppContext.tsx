import React, { createContext, useCallback, useContext, useEffect, useState } from "react";
import { api, getStoredRefreshToken, getStoredToken, setStoredTokens } from "../api/client";
import { translations } from "../i18n/translations";
import type { FontScale, Language, Theme, User } from "../types";

export type RouteState =
  | { page: "dashboard" }
  | { page: "courses"; courseId?: number }
  | { page: "unit"; unitId: number }
  | { page: "mocks"; mockId?: number }
  | { page: "profile" }
  | { page: "admin" };

interface ToastMessage {
  id: number;
  text: string;
  type: "success" | "error" | "info";
}

interface AppContextValue {
  theme: Theme;
  toggleTheme: () => void;
  lang: Language;
  toggleLang: () => void;
  fontScale: FontScale;
  cycleFontScale: () => void;
  t: (typeof translations)["uz"] | (typeof translations)["en"];
  user: User | null;
  authLoading: boolean;
  setAuthSession: (token: string, user: User, refreshToken?: string | null) => void;
  refreshUser: () => Promise<void>;
  logout: () => void;
  route: RouteState;
  navigate: (next: RouteState) => void;
  searchOpen: boolean;
  setSearchOpen: (open: boolean) => void;
  authModalOpen: boolean;
  setAuthModalOpen: (open: boolean) => void;
  isOnline: boolean;
  notify: (text: string, type?: ToastMessage["type"]) => void;
}

const AppContext = createContext<AppContextValue | null>(null);

export const AppProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [theme, setTheme] = useState<Theme>(() => (localStorage.getItem("lp_theme") as Theme) || "dark");
  const [lang, setLang] = useState<Language>(() => (localStorage.getItem("lp_lang") as Language) || "uz");
  const [fontScale, setFontScale] = useState<FontScale>(() => (localStorage.getItem("lp_font") as FontScale) || "md");
  const [user, setUser] = useState<User | null>(null);
  const [authLoading, setAuthLoading] = useState<boolean>(true);
  const [route, setRoute] = useState<RouteState>({ page: "dashboard" });
  const [searchOpen, setSearchOpen] = useState(false);
  const [authModalOpen, setAuthModalOpen] = useState(false);
  const [isOnline, setIsOnline] = useState<boolean>(navigator.onLine);
  const [toasts, setToasts] = useState<ToastMessage[]>([]);

  const notify = useCallback((text: string, type: ToastMessage["type"] = "info") => {
    const id = Date.now() + Math.floor(Math.random() * 1000);
    setToasts((prev) => [...prev, { id, text, type }]);
    window.setTimeout(() => {
      setToasts((prev) => prev.filter((m) => m.id !== id));
    }, 3400);
  }, []);

  useEffect(() => {
    const html = document.documentElement;
    html.classList.toggle("dark", theme === "dark");
    html.classList.remove("font-sm", "font-md", "font-lg");
    html.classList.add(`font-${fontScale}`);
    localStorage.setItem("lp_theme", theme);
    localStorage.setItem("lp_font", fontScale);
    localStorage.setItem("lp_lang", lang);
  }, [theme, fontScale, lang]);

  useEffect(() => {
    const onOnline = () => setIsOnline(true);
    const onOffline = () => setIsOnline(false);
    window.addEventListener("online", onOnline);
    window.addEventListener("offline", onOffline);
    return () => {
      window.removeEventListener("online", onOnline);
      window.removeEventListener("offline", onOffline);
    };
  }, []);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setSearchOpen((prev) => !prev);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  const refreshUser = useCallback(async () => {
    const params = new URLSearchParams(window.location.search);
    const magicToken = params.get("kod") || params.get("tg_token");
    if (magicToken) {
      window.history.replaceState({}, "", window.location.pathname + window.location.hash);
      try {
        const res = await api.verifyTelegramMagic(magicToken);
        setStoredTokens(res.access_token, res.refresh_token);
        setUser(res.user);
        setAuthLoading(false);
        notify(lang === "uz" ? "Telegram orqali tizimga kirdingiz!" : "Signed in via Telegram!", "success");
        return;
      } catch {
        notify(lang === "uz" ? "Telegram kirish havolasi eskirgan" : "Telegram link expired", "error");
      }
    }

    const tgWebApp = (window as unknown as { Telegram?: { WebApp?: { initData?: string; ready?: () => void; expand?: () => void } } }).Telegram?.WebApp;
    if (!getStoredToken() && tgWebApp?.initData) {
      tgWebApp.ready?.();
      tgWebApp.expand?.();
      try {
        const res = await api.verifyTelegramWebApp(tgWebApp.initData);
        setStoredTokens(res.access_token, res.refresh_token);
        setUser(res.user);
        setAuthLoading(false);
        return;
      } catch {
        // Fall back to stored tokens or unauthenticated
      }
    }

    const token = getStoredToken();
    const refresh = getStoredRefreshToken();
    if (!token && !refresh) {
      setUser(null);
      setAuthLoading(false);
      return;
    }
    try {
      const res = await api.getMe();
      setUser(res.user);
    } catch {
      setStoredTokens(null, null);
      setUser(null);
    } finally {
      setAuthLoading(false);
    }
  }, [lang, notify]);

  useEffect(() => {
    void refreshUser();
  }, [refreshUser]);

  const setAuthSession = useCallback((token: string, nextUser: User, refreshToken?: string | null) => {
    setStoredTokens(token, refreshToken);
    setUser(nextUser);
    setAuthModalOpen(false);
  }, []);

  const logout = useCallback(() => {
    void api.logout().catch(() => undefined);
    setStoredTokens(null, null);
    setUser(null);
    setRoute({ page: "dashboard" });
    notify(lang === "uz" ? "Hisobdan chiqdingiz" : "Signed out", "info");
  }, [lang, notify]);

  const navigate = useCallback((next: RouteState) => {
    setRoute(next);
    window.scrollTo({ top: 0, behavior: "smooth" });
  }, []);

  const toggleTheme = () => setTheme((prev) => (prev === "dark" ? "light" : "dark"));
  const toggleLang = () => setLang((prev) => (prev === "uz" ? "en" : "uz"));
  const cycleFontScale = () =>
    setFontScale((prev) => (prev === "md" ? "lg" : prev === "lg" ? "sm" : "md"));

  return (
    <AppContext.Provider
      value={{
        theme,
        toggleTheme,
        lang,
        toggleLang,
        fontScale,
        cycleFontScale,
        t: translations[lang],
        user,
        authLoading,
        setAuthSession,
        refreshUser,
        logout,
        route,
        navigate,
        searchOpen,
        setSearchOpen,
        authModalOpen,
        setAuthModalOpen,
        isOnline,
        notify,
      }}
    >
      {children}
      <div className="fixed bottom-20 right-4 z-50 flex flex-col gap-2 md:bottom-5">
        {toasts.map((toast) => (
          <div
            key={toast.id}
            className={`rounded-xl border px-4 py-3 text-sm font-medium shadow-xl backdrop-blur-md transition-all ${
              toast.type === "success"
                ? "border-emerald-500/30 bg-emerald-950/90 text-emerald-100"
                : toast.type === "error"
                  ? "border-rose-500/30 bg-rose-950/90 text-rose-100"
                  : "border-slate-700/60 bg-slate-900/90 text-slate-100"
            }`}
          >
            {toast.text}
          </div>
        ))}
      </div>
    </AppContext.Provider>
  );
};

export function useApp(): AppContextValue {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error("useApp must be used inside AppProvider");
  return ctx;
}

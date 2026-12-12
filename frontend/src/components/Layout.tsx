import React from "react";
import {
  Award,
  BookOpen,
  FileCheck2,
  Flame,
  Globe,
  Home,
  LogIn,
  LogOut,
  Moon,
  Search,
  Shield,
  Sun,
  WifiOff,
} from "lucide-react";
import { useApp } from "../context/AppContext";
import { BrandLogo } from "./BrandLogo";

export const Layout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const {
    theme,
    toggleTheme,
    lang,
    toggleLang,
    t,
    user,
    logout,
    route,
    navigate,
    setSearchOpen,
    setAuthModalOpen,
    isOnline,
  } = useApp();

  const navItems = [
    { id: "dashboard" as const, label: lang === "uz" ? "Asosiy" : "Home", icon: Home },
    { id: "courses" as const, label: t.nav.courses, icon: BookOpen },
    { id: "mocks" as const, label: t.nav.mocks, icon: FileCheck2 },
    { id: "profile" as const, label: t.nav.profile, icon: Award },
    ...(user?.role === "admin"
      ? [{ id: "admin" as const, label: t.nav.admin, icon: Shield }]
      : []),
  ];

  const isNavActive = (id: string) =>
    route.page === id || (id === "courses" && route.page === "unit");

  return (
    <div className="relative min-h-screen overflow-x-clip bg-[#F3F4F8] text-slate-900 transition-colors duration-200 dark:bg-[#090B10] dark:text-slate-100">
      {/* Subtle Ambient Orbs Behind Glass Panels */}
      <div className="pointer-events-none fixed inset-0 z-0 overflow-hidden">
        <div className="animate-orb-a absolute -left-24 -top-24 h-[460px] w-[460px] rounded-full bg-amber-300/30 blur-[110px] dark:bg-amber-500/12" />
        <div className="animate-orb-b absolute -right-24 top-16 h-[440px] w-[440px] rounded-full bg-sky-300/35 blur-[110px] dark:bg-sky-500/14" />
        <div className="animate-orb-a absolute bottom-0 left-1/3 h-[380px] w-[380px] rounded-full bg-indigo-200/30 blur-[110px] dark:bg-indigo-500/10" />
      </div>

      {/* Floating Frosted Glass Header */}
      <div className="sticky top-0 z-30 px-3 pt-3 sm:px-6">
        <header className="glass-panel mx-auto flex h-15 max-w-6xl items-center justify-between gap-4 rounded-2xl px-4 sm:px-5">
          <div className="flex items-center gap-7">
            <button
              onClick={() => navigate({ page: "dashboard" })}
              className="flex items-center gap-2.5 text-left"
            >
              <BrandLogo size={30} />
              <span className="text-[15.5px] font-bold tracking-tight text-slate-900 dark:text-white">
                {t.appName}
              </span>
            </button>

            <nav className="hidden items-center gap-1 rounded-xl bg-slate-900/[0.04] p-1 dark:bg-white/[0.05] md:flex">
              {navItems.map((item) => {
                const active = isNavActive(item.id);
                return (
                  <button
                    key={item.id}
                    onClick={() => navigate({ page: item.id })}
                    className={`rounded-lg px-3.5 py-1.5 text-[13px] font-semibold transition-all ${
                      active
                        ? "bg-white text-slate-950 shadow-sm dark:bg-white/15 dark:text-white"
                        : "text-slate-600 hover:text-slate-950 dark:text-slate-400 dark:hover:text-white"
                    }`}
                  >
                    {item.label}
                  </button>
                );
              })}
            </nav>
          </div>

          <div className="flex items-center gap-2">
            {user && (
              <div className="hidden items-center gap-1.5 rounded-full border border-white/60 bg-white/70 px-3 py-1 text-xs font-semibold text-slate-700 shadow-sm backdrop-blur-md dark:border-white/10 dark:bg-white/[0.08] dark:text-slate-200 sm:flex">
                <Flame className="h-3.5 w-3.5 text-amber-500" />
                <span className="font-mono">{user.streak_days}</span>
                <span className="text-slate-300 dark:text-white/15">|</span>
                <span className="font-mono">{user.xp} XP</span>
              </div>
            )}

            <button
              onClick={() => setSearchOpen(true)}
              title="Ctrl + K"
              className="flex items-center gap-2 rounded-full border border-slate-200/80 bg-white/70 px-3 py-1.5 text-xs font-medium text-slate-600 shadow-sm backdrop-blur-md transition hover:bg-white dark:border-white/10 dark:bg-white/[0.06] dark:text-slate-300"
            >
              <Search className="h-3.5 w-3.5" />
              <span className="hidden lg:inline">{lang === "uz" ? "Qidiruv" : "Search"}</span>
              <kbd className="hidden font-mono text-[10px] text-slate-400 lg:inline">Ctrl K</kbd>
            </button>

            <button
              onClick={toggleLang}
              className="flex items-center gap-1 rounded-full border border-slate-200/80 bg-white/70 px-2.5 py-1.5 text-xs font-semibold text-slate-700 shadow-sm backdrop-blur-md hover:bg-white dark:border-white/10 dark:bg-white/[0.06] dark:text-slate-200"
            >
              <Globe className="h-3.5 w-3.5 text-slate-400" />
              <span>{lang.toUpperCase()}</span>
            </button>

            <button
              onClick={toggleTheme}
              title="Mavzu"
              className="rounded-full border border-slate-200/80 bg-white/70 p-1.5 text-slate-700 shadow-sm backdrop-blur-md hover:bg-white dark:border-white/10 dark:bg-white/[0.06] dark:text-slate-200"
            >
              {theme === "dark" ? (
                <Sun className="h-4 w-4 text-amber-400" />
              ) : (
                <Moon className="h-4 w-4 text-slate-700" />
              )}
            </button>

            {user ? (
              <div className="flex items-center gap-1.5">
                <button
                  onClick={() => navigate({ page: "profile" })}
                  className="flex items-center gap-2 rounded-full border border-slate-200/80 bg-white/80 px-2.5 py-1 text-xs font-semibold text-slate-800 shadow-sm dark:border-white/10 dark:bg-white/10 dark:text-white"
                >
                  <span className="flex h-5 w-5 items-center justify-center rounded-full bg-slate-900 text-[10px] font-bold text-white dark:bg-white dark:text-slate-950">
                    {user.full_name.slice(0, 1).toUpperCase()}
                  </span>
                  <span className="hidden max-w-20 truncate sm:inline">
                    {user.full_name.split(" ")[0]}
                  </span>
                </button>
                <button
                  onClick={logout}
                  title={t.logout}
                  className="hidden rounded-full border border-slate-200/80 bg-white/70 p-1.5 text-slate-400 hover:text-rose-500 dark:border-white/10 dark:bg-white/[0.06] sm:block"
                >
                  <LogOut className="h-3.5 w-3.5" />
                </button>
              </div>
            ) : (
              <button
                onClick={() => setAuthModalOpen(true)}
                className="btn-push glass-shine inline-flex items-center gap-1.5 rounded-full bg-slate-900 px-4 py-1.5 text-xs font-semibold text-white shadow-md shadow-slate-900/20 hover:bg-slate-800 dark:bg-white dark:text-slate-950 dark:shadow-white/10"
              >
                <LogIn className="h-3.5 w-3.5" />
                <span>{t.login}</span>
              </button>
            )}
          </div>
        </header>
      </div>

      {!isOnline && (
        <div className="relative z-10 mx-auto mt-3 max-w-md rounded-full bg-amber-500/15 px-4 py-1.5 text-center text-xs font-semibold text-amber-500 backdrop-blur">
          <WifiOff className="mr-1.5 inline h-3.5 w-3.5" />
          {t.offlineNotice}
        </div>
      )}

      <main className="relative z-10 mx-auto w-full max-w-6xl px-4 pb-24 pt-7 sm:px-6 md:pb-14">
        {children}
      </main>

      <nav className="glass-panel fixed inset-x-3 bottom-3 z-30 flex items-center justify-around rounded-2xl py-2 md:hidden">
        {navItems.slice(0, 4).map((item) => {
          const active = isNavActive(item.id);
          return (
            <button
              key={item.id}
              onClick={() => navigate({ page: item.id })}
              className={`flex flex-col items-center gap-0.5 px-3 py-1 text-[11px] font-semibold ${
                active ? "text-slate-950 dark:text-white" : "text-slate-400"
              }`}
            >
              <item.icon className="h-5 w-5" />
              <span>{item.label}</span>
            </button>
          );
        })}
      </nav>
    </div>
  );
};

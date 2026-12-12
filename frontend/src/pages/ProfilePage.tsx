import React, { useEffect, useState } from "react";
import QRCode from "qrcode";
import {
  Award,
  BookCheck,
  CheckCircle2,
  Copy,
  Flame,
  History,
  KeyRound,
  Laptop,
  Lock,
  LogIn,
  LogOut,
  Shield,
  ShieldAlert,
  ShieldCheck,
  Sparkles,
  Trash2,
  Trophy,
} from "lucide-react";
import { api } from "../api/client";
import { useApp } from "../context/AppContext";
import type { AttemptHistoryItem, SecurityLogItem, UserSessionItem } from "../types";

export const ProfilePage: React.FC = () => {
  const { user, t, lang, setAuthModalOpen, refreshUser, logout, notify } = useApp();
  const [activeTab, setActiveTab] = useState<"stats" | "security">("stats");

  const [attempts, setAttempts] = useState<AttemptHistoryItem[]>([]);
  const [stats, setStats] = useState({ mastered_words: 0, completed_units: 0, total_attempts: 0 });
  const [loading, setLoading] = useState(false);

  // Security states
  const [sessions, setSessions] = useState<UserSessionItem[]>([]);
  const [logs, setLogs] = useState<SecurityLogItem[]>([]);
  const [currPw, setCurrPw] = useState("");
  const [newPw, setNewPw] = useState("");
  const [pwBusy, setPwBusy] = useState(false);

  // 2FA setup states
  const [totpSecret, setTotpSecret] = useState("");
  const [totpQrDataUrl, setTotpQrDataUrl] = useState("");
  const [totpVerifyCode, setTotpVerifyCode] = useState("");
  const [recoveryCodes, setRecoveryCodes] = useState<string[]>([]);
  const [disablePw, setDisablePw] = useState("");
  const [disableCode, setDisableCode] = useState("");

  const loadAttempts = async () => {
    setLoading(true);
    try {
      const res = await api.getAttempts();
      setAttempts(res.attempts);
      setStats(res.stats);
    } finally {
      setLoading(false);
    }
  };

  const loadSecurity = async () => {
    try {
      const res = await api.getSessions();
      setSessions(res.sessions);
      setLogs(res.security_logs);
    } catch {
      // Ignore if unauthenticated
    }
  };

  useEffect(() => {
    if (!user) return;
    void loadAttempts();
    void loadSecurity();
  }, [user?.id]);

  const handleChangePassword = async (e: React.FormEvent) => {
    e.preventDefault();
    setPwBusy(true);
    try {
      await api.changePassword(currPw, newPw);
      setCurrPw("");
      setNewPw("");
      notify("Parol yangilandi va boshqa sessiyalar yopildi!", "success");
      await loadSecurity();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Parol yangilanmadi", "error");
    } finally {
      setPwBusy(false);
    }
  };

  const handleStart2fa = async () => {
    try {
      const res = await api.setup2fa();
      setTotpSecret(res.secret);
      const qr = await QRCode.toDataURL(res.otpauth_uri, { width: 180, margin: 1 });
      setTotpQrDataUrl(qr);
      setRecoveryCodes([]);
    } catch (err) {
      notify(err instanceof Error ? err.message : "2FA sozlashda xato", "error");
    }
  };

  const handleEnable2fa = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await api.enable2fa(totpVerifyCode);
      setRecoveryCodes(res.recovery_codes);
      setTotpSecret("");
      setTotpQrDataUrl("");
      setTotpVerifyCode("");
      await refreshUser();
      await loadSecurity();
      notify("2FA muvaffaqiyatli yoqildi!", "success");
    } catch (err) {
      notify(err instanceof Error ? err.message : "Kod noto‘g‘ri", "error");
    }
  };

  const handleDisable2fa = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.disable2fa(disablePw, disableCode);
      setDisablePw("");
      setDisableCode("");
      await refreshUser();
      await loadSecurity();
      notify("2FA o‘chirildi", "info");
    } catch (err) {
      notify(err instanceof Error ? err.message : "Tasdiqlash xatosi", "error");
    }
  };

  const handleRevokeSession = async (id: number) => {
    try {
      await api.revokeSession(id);
      notify("Qurilma sessiyasi yopildi", "info");
      await loadSecurity();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xatolik", "error");
    }
  };

  const handleLogoutAll = async () => {
    try {
      await api.logoutAll();
      logout();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xatolik", "error");
    }
  };

  if (!user) {
    return (
      <div className="glass-panel mx-auto max-w-md rounded-3xl p-8 text-center">
        <Award className="mx-auto h-12 w-12 text-amber-500" />
        <h2 className="mt-4 text-xl font-bold text-slate-900 dark:text-white">{t.profile.title}</h2>
        <p className="mt-2 text-sm text-slate-500 dark:text-slate-400">{t.profile.loginPrompt}</p>
        <button
          onClick={() => setAuthModalOpen(true)}
          className="btn-push mt-5 inline-flex items-center gap-2 rounded-full bg-slate-900 px-6 py-2.5 text-sm font-semibold text-white dark:bg-white dark:text-slate-950"
        >
          <LogIn className="h-4 w-4" />
          {t.login}
        </button>
      </div>
    );
  }

  return (
    <div className="reveal space-y-6">
      {/* Header Card */}
      <div className="glass-panel flex flex-wrap items-center justify-between gap-4 rounded-3xl p-6">
        <div>
          <div className="flex flex-wrap items-center gap-2">
            <span className="rounded-full bg-slate-900/5 px-3 py-1 font-mono text-xs font-bold text-slate-700 dark:bg-white/10 dark:text-slate-200">
              @{user.username} · {user.role.toUpperCase()}
            </span>
            {user.totp_enabled ? (
              <span className="inline-flex items-center gap-1 rounded-full bg-emerald-500/15 px-2.5 py-1 text-xs font-bold text-emerald-500">
                <ShieldCheck className="h-3.5 w-3.5" /> 2FA Himoya
              </span>
            ) : (
              <span className="inline-flex items-center gap-1 rounded-full bg-amber-500/15 px-2.5 py-1 text-xs font-bold text-amber-500">
                <ShieldAlert className="h-3.5 w-3.5" /> 2FA O‘chiq
              </span>
            )}
          </div>
          <h1 className="mt-2 text-2xl font-bold tracking-tight text-slate-900 dark:text-white">
            {user.full_name}
          </h1>
          <p className="text-xs text-slate-500 dark:text-slate-400">
            {t.dashboard.target}: {user.target_level}
          </p>
        </div>

        <div className="flex items-center gap-3">
          <div className="rounded-2xl border border-amber-500/20 bg-amber-500/10 px-4 py-3 text-center">
            <Flame className="mx-auto h-5 w-5 text-amber-500" />
            <div className="mt-1 font-mono text-lg font-bold text-amber-500">{user.streak_days}d</div>
          </div>
          <div className="rounded-2xl border border-sky-500/20 bg-sky-500/10 px-4 py-3 text-center">
            <Sparkles className="mx-auto h-5 w-5 text-sky-500" />
            <div className="mt-1 font-mono text-lg font-bold text-sky-500">{user.xp} XP</div>
          </div>
        </div>
      </div>

      {/* Sub-navigation Tabs */}
      <div className="inline-flex gap-1 rounded-2xl bg-slate-900/5 p-1 dark:bg-white/[0.05]">
        <button
          onClick={() => setActiveTab("stats")}
          className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-bold transition ${
            activeTab === "stats"
              ? "bg-white text-slate-950 shadow-sm dark:bg-white/15 dark:text-white"
              : "text-slate-500 hover:text-slate-800 dark:text-slate-400"
          }`}
        >
          <Trophy className="h-4 w-4" />
          {lang === "uz" ? "Natijalar" : "Progress"}
        </button>
        <button
          onClick={() => setActiveTab("security")}
          className={`inline-flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-bold transition ${
            activeTab === "security"
              ? "bg-white text-slate-950 shadow-sm dark:bg-white/15 dark:text-white"
              : "text-slate-500 hover:text-slate-800 dark:text-slate-400"
          }`}
        >
          <Shield className="h-4 w-4 text-emerald-500" />
          {lang === "uz" ? "Xavfsizlik Markazi" : "Security Center"}
        </button>
      </div>

      {activeTab === "stats" ? (
        <div className="animate-fade-scale space-y-5">
          <div className="grid gap-4 sm:grid-cols-3">
            <div className="glass-panel rounded-2xl p-5">
              <CheckCircle2 className="h-5 w-5 text-emerald-500" />
              <div className="mt-2 font-mono text-2xl font-bold text-slate-900 dark:text-white">
                {stats.completed_units}
              </div>
              <div className="text-xs text-slate-400">{t.profile.completedUnits}</div>
            </div>
            <div className="glass-panel rounded-2xl p-5">
              <BookCheck className="h-5 w-5 text-sky-500" />
              <div className="mt-2 font-mono text-2xl font-bold text-slate-900 dark:text-white">
                {stats.mastered_words}
              </div>
              <div className="text-xs text-slate-400">{t.profile.masteredWords}</div>
            </div>
            <div className="glass-panel rounded-2xl p-5">
              <Trophy className="h-5 w-5 text-amber-500" />
              <div className="mt-2 font-mono text-2xl font-bold text-slate-900 dark:text-white">
                {stats.total_attempts}
              </div>
              <div className="text-xs text-slate-400">{t.profile.mockAttempts}</div>
            </div>
          </div>

          <div className="glass-panel rounded-3xl p-6">
            <h2 className="mb-4 text-lg font-bold text-slate-900 dark:text-white">
              {t.profile.historyTitle}
            </h2>
            {loading ? (
              <div className="py-6 text-center text-sm text-slate-400">...</div>
            ) : attempts.length === 0 ? (
              <div className="py-6 text-center text-sm text-slate-400">{t.profile.noAttempts}</div>
            ) : (
              <div className="space-y-2.5">
                {attempts.map((a) => (
                  <div
                    key={a.id}
                    className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-slate-200/70 bg-white/60 px-4 py-3 dark:border-white/[0.06] dark:bg-white/[0.03]"
                  >
                    <div>
                      <div className="text-sm font-bold text-slate-900 dark:text-white">
                        {lang === "uz" ? a.title_uz : a.title_en}
                      </div>
                      <div className="text-xs text-slate-400">{a.created_at}</div>
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="rounded-full bg-emerald-500/15 px-3 py-1 font-mono text-xs font-bold text-emerald-500">
                        {a.estimated_band}
                      </span>
                      <span className="font-mono text-sm font-bold text-slate-700 dark:text-slate-200">
                        {a.score}/{a.total} ({a.percentage}%)
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      ) : (
        <div className="animate-fade-scale grid gap-6 lg:grid-cols-12">
          {/* Left: 2FA + Change Password */}
          <div className="space-y-6 lg:col-span-6">
            {/* 2FA Card */}
            <div className="glass-panel rounded-3xl p-6">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2.5">
                  <KeyRound className="h-5 w-5 text-emerald-500" />
                  <h2 className="text-base font-bold text-slate-900 dark:text-white">
                    2-Bosqichli Himoya (TOTP 2FA)
                  </h2>
                </div>
                <span
                  className={`rounded-full px-2.5 py-0.5 text-[11px] font-bold ${
                    user.totp_enabled
                      ? "bg-emerald-500/15 text-emerald-500"
                      : "bg-slate-200 text-slate-600 dark:bg-white/10 dark:text-slate-300"
                  }`}
                >
                  {user.totp_enabled ? "Yoqilgan" : "O‘chiq"}
                </span>
              </div>

              <p className="mt-2 text-xs leading-relaxed text-slate-500 dark:text-slate-400">
                Google Authenticator yoki Authy ilovasi orqali hisobingizni parol o‘g‘irlanishidan himoya qiling.
              </p>

              {recoveryCodes.length > 0 && (
                <div className="mt-4 rounded-2xl border border-amber-500/30 bg-amber-500/10 p-4">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-bold text-amber-600 dark:text-amber-300">
                      Zaxira tiklash kodlari (saqlab qo‘ying!):
                    </span>
                    <button
                      onClick={() => {
                        void navigator.clipboard.writeText(recoveryCodes.join("\n"));
                        notify("Kodlar nusxalandi!", "success");
                      }}
                      className="inline-flex items-center gap-1 text-xs font-bold text-amber-500 hover:underline"
                    >
                      <Copy className="h-3.5 w-3.5" /> Nusxalash
                    </button>
                  </div>
                  <div className="mt-2 grid grid-cols-2 gap-1.5 font-mono text-xs font-bold text-slate-800 dark:text-white">
                    {recoveryCodes.map((c) => (
                      <div key={c} className="rounded-lg bg-white/70 px-2.5 py-1 dark:bg-black/30">
                        {c}
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {!user.totp_enabled ? (
                totpQrDataUrl ? (
                  <form onSubmit={handleEnable2fa} className="mt-4 space-y-3">
                    <div className="flex flex-col items-center gap-3 rounded-2xl bg-white p-4 dark:bg-black/30 sm:flex-row">
                      <img src={totpQrDataUrl} alt="2FA QR" className="h-36 w-36 rounded-xl bg-white p-1" />
                      <div className="min-w-0 flex-1 space-y-2 text-xs">
                        <div className="font-semibold text-slate-700 dark:text-slate-200">
                          1. Authenticator ilovasida QR-kodni skanerlang
                        </div>
                        <div className="break-all rounded-lg bg-slate-100 p-2 font-mono text-[11px] dark:bg-white/10">
                          {totpSecret}
                        </div>
                      </div>
                    </div>
                    <div className="flex gap-2">
                      <input
                        required
                        value={totpVerifyCode}
                        onChange={(e) => setTotpVerifyCode(e.target.value)}
                        placeholder="6 xonali kod"
                        className="flex-1 rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2 text-center font-mono text-sm tracking-widest dark:border-white/10 dark:bg-black/30 dark:text-white"
                      />
                      <button className="btn-push rounded-xl bg-emerald-600 px-4 py-2 text-xs font-bold text-white">
                        Yoqish
                      </button>
                    </div>
                  </form>
                ) : (
                  <button
                    onClick={handleStart2fa}
                    className="btn-push mt-4 rounded-xl bg-slate-900 px-4 py-2.5 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                  >
                    2FA ni sozlash
                  </button>
                )
              ) : (
                <form onSubmit={handleDisable2fa} className="mt-4 space-y-2.5 border-t border-slate-200/70 pt-4 dark:border-white/10">
                  <div className="text-xs font-semibold text-slate-500">2FA ni o‘chirish uchun tasdiqlang:</div>
                  <div className="grid gap-2 sm:grid-cols-2">
                    <input
                      required
                      type="password"
                      value={disablePw}
                      onChange={(e) => setDisablePw(e.target.value)}
                      placeholder="Joriy parol"
                      className="rounded-xl border border-slate-200 bg-white/80 px-3 py-2 text-xs dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                    <input
                      required
                      value={disableCode}
                      onChange={(e) => setDisableCode(e.target.value)}
                      placeholder="2FA / Tiklash kodi"
                      className="rounded-xl border border-slate-200 bg-white/80 px-3 py-2 font-mono text-xs dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                  </div>
                  <button className="rounded-xl border border-rose-500/30 bg-rose-500/10 px-4 py-2 text-xs font-bold text-rose-500 hover:bg-rose-500/20">
                    2FA ni o‘chirish
                  </button>
                </form>
              )}
            </div>

            {/* Change Password Card */}
            <div className="glass-panel rounded-3xl p-6">
              <div className="mb-3 flex items-center gap-2">
                <Lock className="h-5 w-5 text-sky-500" />
                <h2 className="text-base font-bold text-slate-900 dark:text-white">Parolni yangilash</h2>
              </div>
              <form onSubmit={handleChangePassword} className="space-y-3">
                <input
                  required
                  type="password"
                  value={currPw}
                  onChange={(e) => setCurrPw(e.target.value)}
                  placeholder="Joriy parol"
                  className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm dark:border-white/10 dark:bg-black/30 dark:text-white"
                />
                <input
                  required
                  type="password"
                  minLength={8}
                  value={newPw}
                  onChange={(e) => setNewPw(e.target.value)}
                  placeholder="Yangi kuchli parol (8+ belgi, harf + raqam)"
                  className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm dark:border-white/10 dark:bg-black/30 dark:text-white"
                />
                <button
                  disabled={pwBusy}
                  className="btn-push rounded-xl bg-slate-900 px-5 py-2.5 text-xs font-bold text-white dark:bg-white dark:text-slate-950"
                >
                  {pwBusy ? "..." : "Parolni almashtirish"}
                </button>
              </form>
            </div>
          </div>

          {/* Right: Active Sessions + Security Log */}
          <div className="space-y-6 lg:col-span-6">
            <div className="glass-panel rounded-3xl p-6">
              <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-2">
                  <Laptop className="h-5 w-5 text-amber-500" />
                  <h2 className="text-base font-bold text-slate-900 dark:text-white">
                    Faol qurilmalar ({sessions.length})
                  </h2>
                </div>
                <button
                  onClick={handleLogoutAll}
                  className="inline-flex items-center gap-1 rounded-xl border border-rose-500/30 bg-rose-500/10 px-3 py-1.5 text-xs font-bold text-rose-500 hover:bg-rose-500/20"
                >
                  <LogOut className="h-3.5 w-3.5" /> Barchasidan chiqish
                </button>
              </div>
              <div className="space-y-2.5">
                {sessions.map((s) => (
                  <div
                    key={s.id}
                    className="flex items-center justify-between gap-3 rounded-2xl border border-slate-200/70 bg-white/60 px-4 py-3 dark:border-white/[0.06] dark:bg-white/[0.03]"
                  >
                    <div className="min-w-0">
                      <div className="flex items-center gap-2 text-xs font-bold text-slate-900 dark:text-white">
                        <span>{s.device_label}</span>
                        {s.is_current && (
                          <span className="rounded-full bg-emerald-500/15 px-2 py-0.5 text-[10px] text-emerald-500">
                            Joriy
                          </span>
                        )}
                      </div>
                      <div className="mt-0.5 font-mono text-[11px] text-slate-400">
                        IP: {s.ip_address} · {s.last_used_at}
                      </div>
                    </div>
                    {!s.is_current && (
                      <button
                        onClick={() => void handleRevokeSession(s.id)}
                        className="rounded-lg p-1.5 text-slate-400 hover:bg-rose-500/10 hover:text-rose-500"
                      >
                        <Trash2 className="h-4 w-4" />
                      </button>
                    )}
                  </div>
                ))}
              </div>
            </div>

            <div className="glass-panel rounded-3xl p-6">
              <div className="mb-4 flex items-center gap-2">
                <History className="h-5 w-5 text-sky-500" />
                <h2 className="text-base font-bold text-slate-900 dark:text-white">
                  Xavfsizlik jurnali
                </h2>
              </div>
              <div className="max-h-72 space-y-2 overflow-y-auto pr-1">
                {logs.map((log) => (
                  <div
                    key={log.id}
                    className="flex items-center justify-between gap-2 rounded-xl border border-slate-200/60 bg-white/50 px-3 py-2 text-xs dark:border-white/[0.05] dark:bg-white/[0.02]"
                  >
                    <div className="min-w-0">
                      <span className="font-mono font-bold text-slate-800 dark:text-slate-200">
                        {log.event_type}
                      </span>
                      {log.detail && (
                        <span className="ml-2 text-slate-500 dark:text-slate-400">{log.detail}</span>
                      )}
                    </div>
                    <span className="shrink-0 font-mono text-[10px] text-slate-400">
                      {log.ip_address}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

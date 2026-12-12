import React, { useState } from "react";
import { Bot, Check, Eye, EyeOff, KeyRound, Lock, ShieldCheck, UserPlus, X } from "lucide-react";
import { api } from "../api/client";
import { useApp } from "../context/AppContext";

type AuthTab = "login" | "register" | "telegram";

function evaluatePasswordStrength(pw: string): { score: number; label: string; color: string } {
  let score = 0;
  if (pw.length >= 8) score++;
  if (/[a-z]/.test(pw) && /[A-Z]/.test(pw)) score++;
  if (/\d/.test(pw)) score++;
  if (/[^A-Za-z0-9]/.test(pw) || pw.length >= 12) score++;

  if (score <= 1) return { score: 1, label: "Zaif", color: "bg-rose-500" };
  if (score === 2) return { score: 2, label: "O‘rtacha", color: "bg-amber-500" };
  if (score === 3) return { score: 3, label: "Yaxshi", color: "bg-sky-500" };
  return { score: 4, label: "Kuchli", color: "bg-emerald-500" };
}

export const AuthModal: React.FC = () => {
  const { authModalOpen, setAuthModalOpen, setAuthSession, lang, notify } = useApp();
  const [tab, setTab] = useState<AuthTab>("login");
  const [username, setUsername] = useState("");
  const [fullName, setFullName] = useState("");
  const [password, setPassword] = useState("");
  const [showPw, setShowPw] = useState(false);
  const [targetLevel, setTargetLevel] = useState("IELTS 7.5");

  // 2FA login challenge state
  const [challengeToken, setChallengeToken] = useState<string | null>(null);
  const [twoFaCode, setTwoFaCode] = useState("");

  // Telegram OTP state
  const [tgHandle, setTgHandle] = useState("");
  const [tgCode, setTgCode] = useState("");
  const [demoOtp, setDemoOtp] = useState<string | null>(null);
  const [tgManualMode, setTgManualMode] = useState(false);

  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  if (!authModalOpen) return null;

  const pwStrength = evaluatePasswordStrength(password);

  const resetAll = () => {
    setChallengeToken(null);
    setTwoFaCode("");
    setError("");
  };

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const res = await api.login(username, password);
      if (res.requires_2fa && res.challenge_token) {
        setChallengeToken(res.challenge_token);
        setTwoFaCode("");
      } else if (res.access_token && res.user) {
        setAuthSession(res.access_token, res.user, res.refresh_token);
        notify(lang === "uz" ? "Muvaffaqiyatli kirdingiz!" : "Welcome back!", "success");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Login xatosi");
    } finally {
      setBusy(false);
    }
  };

  const handleVerify2fa = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!challengeToken) return;
    setError("");
    setBusy(true);
    try {
      const res = await api.verify2faLogin(challengeToken, twoFaCode);
      setAuthSession(res.access_token, res.user, res.refresh_token);
      resetAll();
      notify(lang === "uz" ? "2FA tasdiqlandi!" : "2FA verified!", "success");
    } catch (err) {
      setError(err instanceof Error ? err.message : "2FA kodi xato");
    } finally {
      setBusy(false);
    }
  };

  const quickStudentDemo = async () => {
    setError("");
    setBusy(true);
    try {
      const res = await api.login("student", "student123");
      if (res.access_token && res.user) {
        setAuthSession(res.access_token, res.user, res.refresh_token);
        notify(`${res.user.full_name} — OK`, "success");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Demo login xatosi");
    } finally {
      setBusy(false);
    }
  };

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const res = await api.register({
        username,
        full_name: fullName,
        password,
        target_level: targetLevel,
      });
      setAuthSession(res.access_token, res.user, res.refresh_token);
      notify(lang === "uz" ? "Xavfsiz hisob yaratildi!" : "Account created!", "success");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Ro‘yxatdan o‘tishda xato");
    } finally {
      setBusy(false);
    }
  };

  const handleRequestTg = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const res = await api.requestTelegramOtp(tgHandle, fullName || "Telegram User");
      setDemoOtp(res.demo_code || null);
      if (res.demo_code) setTgCode(res.demo_code);
    } catch (err) {
      setError(err instanceof Error ? err.message : "OTP xatosi");
    } finally {
      setBusy(false);
    }
  };

  const handleVerifyTg = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const res = await api.verifyTelegramOtp(tgHandle, tgCode);
      setAuthSession(res.access_token, res.user, res.refresh_token);
      notify(lang === "uz" ? "Telegram orqali kirdingiz!" : "Signed in via Telegram!", "success");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Kod noto‘g‘ri");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/75 p-4 backdrop-blur-sm"
      onClick={() => setAuthModalOpen(false)}
    >
      <div
        className="glass-panel animate-fade-scale w-full max-w-md rounded-3xl p-6"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="mb-5 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <ShieldCheck className="h-5 w-5 text-emerald-500" />
            <h2 className="text-lg font-bold text-slate-900 dark:text-white">
              {challengeToken
                ? lang === "uz"
                  ? "2-bosqichli tasdiqlash (2FA)"
                  : "Two-Factor Verification"
                : lang === "uz"
                  ? "Hisobga kirish"
                  : "Sign in to LinguaPeak"}
            </h2>
          </div>
          <button
            onClick={() => {
              resetAll();
              setAuthModalOpen(false);
            }}
            className="rounded-lg p-1.5 text-slate-400 hover:bg-slate-100 dark:hover:bg-white/10"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {!challengeToken && (
          <div className="mb-5 grid grid-cols-3 gap-1 rounded-xl bg-slate-900/5 p-1 dark:bg-white/[0.06]">
            {[
              { id: "login" as const, label: lang === "uz" ? "Kirish" : "Login", icon: Lock },
              { id: "register" as const, label: lang === "uz" ? "Ro‘yxat" : "Register", icon: UserPlus },
              { id: "telegram" as const, label: "Telegram", icon: Bot },
            ].map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => {
                  setTab(item.id);
                  setError("");
                }}
                className={`flex items-center justify-center gap-1.5 rounded-lg py-2 text-xs font-semibold transition ${
                  tab === item.id
                    ? "bg-white text-slate-950 shadow-sm dark:bg-white/15 dark:text-white"
                    : "text-slate-500 hover:text-slate-800 dark:text-slate-400 dark:hover:text-slate-200"
                }`}
              >
                <item.icon className="h-3.5 w-3.5" />
                {item.label}
              </button>
            ))}
          </div>
        )}

        {error && (
          <div className="mb-4 rounded-xl border border-rose-500/30 bg-rose-500/10 px-3.5 py-2.5 text-xs font-medium text-rose-500">
            {error}
          </div>
        )}

        {/* 2FA Challenge Screen */}
        {challengeToken ? (
          <form onSubmit={handleVerify2fa} className="space-y-4">
            <p className="text-xs leading-relaxed text-slate-500 dark:text-slate-300">
              {lang === "uz"
                ? "Authenticator ilovangizdagi 6 xonali kodni yoki zaxira tiklash kodini (masalan: A1B2-C3D4) kiriting."
                : "Enter the 6-digit code from your Authenticator app or a recovery code."}
            </p>
            <div className="relative">
              <KeyRound className="absolute left-3.5 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" />
              <input
                autoFocus
                required
                value={twoFaCode}
                onChange={(e) => setTwoFaCode(e.target.value)}
                placeholder="123456"
                className="w-full rounded-xl border border-slate-200 bg-white/80 py-2.5 pl-10 pr-4 text-center font-mono text-lg tracking-widest outline-none dark:border-white/15 dark:bg-black/30 dark:text-white"
              />
            </div>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={resetAll}
                className="rounded-xl border border-slate-200 px-4 py-2.5 text-xs font-semibold text-slate-600 dark:border-white/10 dark:text-slate-300"
              >
                ← Orqaga
              </button>
              <button
                disabled={busy}
                className="btn-push flex-1 rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white dark:bg-white dark:text-slate-950"
              >
                {busy ? "..." : lang === "uz" ? "Tasdiqlash" : "Verify"}
              </button>
            </div>
          </form>
        ) : (
          <>
            {tab === "login" && (
              <form onSubmit={handleLogin} className="space-y-3.5">
                <div>
                  <label className="mb-1 block text-xs font-medium text-slate-500 dark:text-slate-400">
                    Username
                  </label>
                  <input
                    required
                    autoComplete="username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="username"
                    className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none focus:border-slate-400 dark:border-white/10 dark:bg-black/30 dark:text-white"
                  />
                </div>
                <div>
                  <label className="mb-1 block text-xs font-medium text-slate-500 dark:text-slate-400">
                    {lang === "uz" ? "Parol" : "Password"}
                  </label>
                  <div className="relative">
                    <input
                      required
                      autoComplete="current-password"
                      type={showPw ? "text" : "password"}
                      value={password}
                      onChange={(e) => setPassword(e.target.value)}
                      placeholder="••••••••"
                      className="w-full rounded-xl border border-slate-200 bg-white/80 py-2.5 pl-3.5 pr-10 text-sm outline-none focus:border-slate-400 dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                    <button
                      type="button"
                      onClick={() => setShowPw((s) => !s)}
                      className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600"
                    >
                      {showPw ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                    </button>
                  </div>
                </div>
                <button
                  disabled={busy}
                  className="btn-push w-full rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white shadow-lg hover:bg-slate-800 disabled:opacity-50 dark:bg-white dark:text-slate-950"
                >
                  {busy ? "..." : lang === "uz" ? "Kirish" : "Sign In"}
                </button>

                <div className="border-t border-slate-200/70 pt-3 dark:border-white/[0.08]">
                  <button
                    type="button"
                    disabled={busy}
                    onClick={quickStudentDemo}
                    className="w-full rounded-xl border border-slate-200 bg-white/70 px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-white dark:border-white/10 dark:bg-white/[0.05] dark:text-slate-200"
                  >
                    {lang === "uz" ? "O‘quvchi sifatida sinab ko‘rish (Demo)" : "Try Student Demo"}
                  </button>
                </div>
              </form>
            )}

            {tab === "register" && (
              <form onSubmit={handleRegister} className="space-y-3">
                <input
                  required
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  placeholder={lang === "uz" ? "Ism-familiyangiz" : "Full name"}
                  className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none focus:border-slate-400 dark:border-white/10 dark:bg-black/30 dark:text-white"
                />
                <input
                  required
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  placeholder="Username (masalan: ali_99)"
                  className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none focus:border-slate-400 dark:border-white/10 dark:bg-black/30 dark:text-white"
                />
                <select
                  value={targetLevel}
                  onChange={(e) => setTargetLevel(e.target.value)}
                  className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none focus:border-slate-400 dark:border-white/10 dark:bg-[#14161B] dark:text-white"
                >
                  <option value="B1 Intermediate">B1 Intermediate</option>
                  <option value="B2 / IELTS 6.5+">B2 / IELTS 6.5+</option>
                  <option value="C1 / IELTS 7.5+">C1 / IELTS 7.5+</option>
                  <option value="IELTS 8.0+">IELTS 8.0+</option>
                </select>
                <div className="relative">
                  <input
                    required
                    type={showPw ? "text" : "password"}
                    minLength={8}
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder={lang === "uz" ? "Kuchli parol (kamida 8 belgi)" : "Strong password (min 8 chars)"}
                    className="w-full rounded-xl border border-slate-200 bg-white/80 py-2.5 pl-3.5 pr-10 text-sm outline-none focus:border-slate-400 dark:border-white/10 dark:bg-black/30 dark:text-white"
                  />
                  <button
                    type="button"
                    onClick={() => setShowPw((s) => !s)}
                    className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400"
                  >
                    {showPw ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                  </button>
                </div>

                {/* Live Password Strength Meter */}
                {password && (
                  <div className="space-y-1.5 rounded-xl bg-slate-900/5 p-2.5 text-[11px] dark:bg-white/[0.04]">
                    <div className="flex items-center justify-between">
                      <span className="text-slate-500 dark:text-slate-400">Parol kuchi:</span>
                      <span className="font-bold text-slate-800 dark:text-white">{pwStrength.label}</span>
                    </div>
                    <div className="grid grid-cols-4 gap-1">
                      {[1, 2, 3, 4].map((n) => (
                        <div
                          key={n}
                          className={`h-1 rounded-full ${
                            pwStrength.score >= n ? pwStrength.color : "bg-slate-200 dark:bg-white/10"
                          }`}
                        />
                      ))}
                    </div>
                    <div className="flex flex-wrap gap-2 pt-0.5 text-[10px] text-slate-500 dark:text-slate-400">
                      <span className="inline-flex items-center gap-0.5">
                        <Check className={`h-3 w-3 ${password.length >= 8 ? "text-emerald-500" : "text-slate-400"}`} />
                        8+ belgi
                      </span>
                      <span className="inline-flex items-center gap-0.5">
                        <Check className={`h-3 w-3 ${/[A-Za-z]/.test(password) && /\d/.test(password) ? "text-emerald-500" : "text-slate-400"}`} />
                        Harf + raqam
                      </span>
                    </div>
                  </div>
                )}

                <button
                  disabled={busy}
                  className="btn-push w-full rounded-xl bg-emerald-600 py-2.5 text-sm font-semibold text-white shadow-lg hover:bg-emerald-500"
                >
                  {lang === "uz" ? "Ro‘yxatdan o‘tish" : "Create Account"}
                </button>
              </form>
            )}

            {tab === "telegram" && (
              <div className="space-y-3.5">
                <p className="text-xs leading-relaxed text-slate-500 dark:text-slate-400">
                  {lang === "uz"
                    ? "@Zulayxo1eng_bot da /kirish buyrug‘i orqali olingan 6 xonali kodni kiriting yoki shu yerda yangi kod so‘rang."
                    : "Enter a 6-digit code from @Zulayxo1eng_bot (/kirish) or request a new handle-bound code."}
                </p>
                {!demoOtp && !tgManualMode ? (
                  <form onSubmit={handleRequestTg} className="space-y-3">
                    <input
                      required
                      value={tgHandle}
                      onChange={(e) => setTgHandle(e.target.value)}
                      placeholder="@telegram_username"
                      className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                    <input
                      value={fullName}
                      onChange={(e) => setFullName(e.target.value)}
                      placeholder={lang === "uz" ? "Ismingiz" : "Your name"}
                      className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                    <button
                      disabled={busy}
                      className="btn-push w-full rounded-xl bg-sky-600 py-2.5 text-sm font-semibold text-white hover:bg-sky-500"
                    >
                      {lang === "uz" ? "Xavfsiz kod olish" : "Get Security Code"}
                    </button>
                    <button
                      type="button"
                      onClick={() => setTgManualMode(true)}
                      className="w-full rounded-xl border border-slate-200 py-2 text-xs font-medium text-slate-600 transition hover:bg-slate-100 dark:border-white/10 dark:text-slate-300 dark:hover:bg-white/5"
                    >
                      {lang === "uz" ? "@Zulayxo1eng_bot dan kodim bor" : "I already have a bot code"}
                    </button>
                  </form>
                ) : (
                  <form onSubmit={handleVerifyTg} className="space-y-3">
                    {demoOtp && (
                      <div className="rounded-xl border border-sky-500/30 bg-sky-500/10 p-3 text-center">
                        <div className="text-xs text-sky-500">
                          {lang === "uz" ? "Bir martalik kod:" : "One-time code:"}
                        </div>
                        <div className="mt-0.5 font-mono text-2xl font-bold tracking-widest text-sky-400">
                          {demoOtp}
                        </div>
                      </div>
                    )}
                    <input
                      required
                      value={tgHandle}
                      onChange={(e) => setTgHandle(e.target.value)}
                      placeholder="@telegram_username"
                      className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-sm outline-none dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                    <input
                      required
                      value={tgCode}
                      onChange={(e) => setTgCode(e.target.value)}
                      placeholder="6 xonali kod"
                      className="w-full rounded-xl border border-slate-200 bg-white/80 px-3.5 py-2.5 text-center font-mono text-base tracking-widest outline-none dark:border-white/10 dark:bg-black/30 dark:text-white"
                    />
                    <button
                      disabled={busy}
                      className="btn-push w-full rounded-xl bg-emerald-600 py-2.5 text-sm font-semibold text-white hover:bg-emerald-500"
                    >
                      {lang === "uz" ? "Tasdiqlash va kirish" : "Verify & Sign In"}
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        setDemoOtp(null);
                        setTgManualMode(false);
                      }}
                      className="w-full text-xs text-slate-400 hover:text-slate-600 dark:hover:text-slate-200"
                    >
                      {lang === "uz" ? "Orqaga" : "Back"}
                    </button>
                  </form>
                )}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
};

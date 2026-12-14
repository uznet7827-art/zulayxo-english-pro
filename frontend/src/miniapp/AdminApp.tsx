import React, { useCallback, useEffect, useState } from "react";
import {
  BookOpen,
  CheckCircle2,
  Crown,
  FileUp,
  Lock,
  Plus,
  Sparkles,
  Unlock,
  Users,
} from "lucide-react";
import { BrandLogo } from "../components/BrandLogo";
import { useApp } from "../context/AppContext";
import { getTelegramInitData } from "./miniappApi";

interface AdminUnit {
  id: number;
  category_id: number;
  unit_number: number;
  title: string;
  is_free: number;
  rule_uz: string;
  q_count: number;
}

interface AdminCategory {
  id: number;
  title: string;
  description: string;
  q_count: number;
  units: AdminUnit[];
}

interface AdminUserRow {
  tg_id: number;
  username: string;
  first_name: string;
  xp: number;
  vip_unlocked: number;
  answered_count: number;
  correct_count: number;
}

interface AdminOverview {
  stats: {
    tg_users: number;
    bot_questions: number;
    english_cards: number;
    custom_quizzes: number;
    polls_answered: number;
  };
  categories: AdminCategory[];
  users: AdminUserRow[];
}

async function adminReq<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers || {});
  headers.set("ngrok-skip-browser-warning", "1");
  const initData = getTelegramInitData();
  if (initData) headers.set("X-Telegram-Init-Data", initData);
  if (!(init.body instanceof FormData) && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  const res = await fetch(path, { ...init, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err?.detail || `Xatolik (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export const AdminApp: React.FC = () => {
  const { notify } = useApp();
  const [tab, setTab] = useState<"lessons" | "users" | "stats">("lessons");
  const [data, setData] = useState<AdminOverview | null>(null);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [newCatTitle, setNewCatTitle] = useState("");
  const [newCatDesc, setNewCatDesc] = useState("");
  const [selectedUnit, setSelectedUnit] = useState<AdminUnit | null>(null);
  const [editRule, setEditRule] = useState("");
  const [editTitle, setEditTitle] = useState("");
  const [editFree, setEditFree] = useState(1);

  const [qPrompt, setQPrompt] = useState("");
  const [qOpts, setQOpts] = useState(["", "", "", ""]);
  const [qCorrect, setQCorrect] = useState(0);
  const [qExpl, setQExpl] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    setErrorMsg(null);
    try {
      const ov = await adminReq<AdminOverview>("/api/admin-app/overview");
      setData(ov);
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Yuklanmadi";
      setErrorMsg(msg);
      notify(msg, "error");
    } finally {
      setLoading(false);
    }
  }, [notify]);

  useEffect(() => {
    window.Telegram?.WebApp?.ready?.();
    window.Telegram?.WebApp?.expand?.();
    void load();
  }, [load]);

  const handleCreateCategory = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newCatTitle.trim()) return;
    setBusy(true);
    try {
      await adminReq("/api/admin-app/categories", {
        method: "POST",
        body: JSON.stringify({ title: newCatTitle, description: newCatDesc }),
      });
      setNewCatTitle("");
      setNewCatDesc("");
      notify("Yangi bo‘lim qo‘shildi — asosiy botda ham darhol ko‘rinadi!", "success");
      await load();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xatolik", "error");
    } finally {
      setBusy(false);
    }
  };

  const handleSaveUnit = async () => {
    if (!selectedUnit) return;
    setBusy(true);
    try {
      await adminReq(`/api/admin-app/units/${selectedUnit.id}`, {
        method: "PUT",
        body: JSON.stringify({ title: editTitle, is_free: editFree, rule_uz: editRule }),
      });
      notify("Dars va qoida saqlandi!", "success");
      await load();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Saqlanmadi", "error");
    } finally {
      setBusy(false);
    }
  };

  const handleAddQuestion = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedUnit || !qPrompt.trim()) return;
    setBusy(true);
    try {
      await adminReq("/api/admin-app/questions", {
        method: "POST",
        body: JSON.stringify({
          unit_id: selectedUnit.id,
          prompt: qPrompt,
          options: qOpts.filter((o) => o.trim()),
          correct_index: qCorrect,
          explanation: qExpl,
        }),
      });
      setQPrompt("");
      setQOpts(["", "", "", ""]);
      setQExpl("");
      notify("Savol qo‘shildi!", "success");
      await load();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Savol qo‘shilmadi", "error");
    } finally {
      setBusy(false);
    }
  };

  const handlePdfUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file || !selectedUnit) return;
    setBusy(true);
    try {
      const fd = new FormData();
      fd.append("unit_id", String(selectedUnit.id));
      fd.append("file", file);
      const res = await adminReq<{ added: number }>("/api/admin-app/upload-pdf-to-unit", {
        method: "POST",
        body: fd,
      });
      notify(`PDF/fayldan ${res.added} ta savol tuzilib qo‘shildi!`, "success");
      await load();
    } catch (err) {
      notify(err instanceof Error ? err.message : "PDF o‘qilmadi", "error");
    } finally {
      setBusy(false);
      e.target.value = "";
    }
  };

  const handleToggleVip = async (u: AdminUserRow) => {
    try {
      const fd = new FormData();
      fd.append("unlocked", String(!u.vip_unlocked));
      await adminReq(`/api/admin-app/users/${u.tg_id}/vip`, { method: "POST", body: fd });
      notify(u.vip_unlocked ? "VIP o‘chirildi" : "VIP faollashtirildi!", "success");
      await load();
    } catch (err) {
      notify(err instanceof Error ? err.message : "Xatolik", "error");
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-[#F4F7FF] via-white to-amber-50/60 pb-24 text-slate-900">
      <header className="sticky top-0 z-30 px-3 pt-3">
        <div className="mx-auto flex max-w-3xl items-center justify-between rounded-2xl border border-slate-200/80 bg-white/85 px-4 py-3 shadow-sm backdrop-blur-xl">
          <div className="flex items-center gap-2.5">
            <BrandLogo size={28} />
            <div>
              <h1 className="text-sm font-extrabold text-slate-950">Zulayho Admin Studio</h1>
              <p className="text-[11px] font-medium text-sky-600">Real-time sinxronizatsiya</p>
            </div>
          </div>
          <span className="inline-flex items-center gap-1 rounded-full bg-amber-100 px-2.5 py-1 text-[11px] font-bold text-amber-800">
            <Crown className="h-3.5 w-3.5" />
            Admin
          </span>
        </div>
      </header>

      <main className="mx-auto max-w-3xl space-y-4 px-3 pt-4">
        {loading && !data ? (
          <div className="rounded-3xl bg-white p-8 text-center text-sm text-slate-500 shadow-sm">
            Yuklanmoqda...
          </div>
        ) : errorMsg && !data ? (
          <div className="space-y-3 rounded-3xl border border-rose-200 bg-white p-6 text-center shadow-sm">
            <p className="text-sm font-bold text-rose-600">{errorMsg}</p>
            <button
              type="button"
              onClick={() => void load()}
              className="rounded-xl bg-sky-600 px-4 py-2 text-xs font-bold text-white"
            >
              Qayta urinish
            </button>
          </div>
        ) : data && tab === "lessons" ? (
          <>
            {/* New category */}
            <form
              onSubmit={handleCreateCategory}
              className="space-y-2.5 rounded-3xl border border-slate-200/80 bg-white/90 p-4 shadow-sm"
            >
              <h2 className="flex items-center gap-1.5 text-sm font-bold text-slate-900">
                <Plus className="h-4 w-4 text-sky-600" />
                Yangi bo‘lim qo‘shish
              </h2>
              <input
                type="text"
                value={newCatTitle}
                onChange={(e) => setNewCatTitle(e.target.value)}
                placeholder="Bo‘lim nomi (masalan: 📚 Reading & Vocabulary)"
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-xs outline-none focus:border-sky-500"
              />
              <input
                type="text"
                value={newCatDesc}
                onChange={(e) => setNewCatDesc(e.target.value)}
                placeholder="Qisqa tavsif..."
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-xs outline-none focus:border-sky-500"
              />
              <button
                type="submit"
                disabled={busy || !newCatTitle.trim()}
                className="w-full rounded-xl bg-gradient-to-r from-sky-600 to-indigo-600 py-2.5 text-xs font-bold text-white shadow-sm disabled:opacity-50"
              >
                Bo‘limni yaratish
              </button>
            </form>

            {/* Categories & units */}
            <div className="space-y-3">
              {data.categories.map((cat) => (
                <div
                  key={cat.id}
                  className="rounded-3xl border border-slate-200/80 bg-white/90 p-4 shadow-sm"
                >
                  <div className="mb-2 flex items-center justify-between">
                    <h3 className="text-sm font-bold text-slate-950">{cat.title}</h3>
                    <span className="rounded-lg bg-sky-50 px-2 py-0.5 text-[11px] font-bold text-sky-700">
                      {cat.q_count} savol
                    </span>
                  </div>
                  <div className="space-y-2">
                    {cat.units.map((u) => (
                      <div
                        key={u.id}
                        className="flex items-center justify-between gap-2 rounded-2xl border border-slate-100 bg-slate-50/80 p-3"
                      >
                        <div className="min-w-0">
                          <p className="truncate text-xs font-bold text-slate-900">{u.title}</p>
                          <p className="text-[11px] text-slate-500">
                            {u.q_count} savol · {u.is_free ? "Bepul" : "🔒 Premium"}
                          </p>
                        </div>
                        <button
                          type="button"
                          onClick={() => {
                            setSelectedUnit(u);
                            setEditTitle(u.title);
                            setEditRule(u.rule_uz);
                            setEditFree(u.is_free);
                          }}
                          className="shrink-0 rounded-xl bg-slate-900 px-3 py-1.5 text-[11px] font-bold text-white"
                        >
                          Tahrirlash / PDF
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>

            {/* Selected unit editor */}
            {selectedUnit && (
              <div className="space-y-3 rounded-3xl border-2 border-sky-400/50 bg-white p-4 shadow-md">
                <div className="flex items-center justify-between">
                  <h3 className="text-sm font-extrabold text-sky-700">
                    Darsni tahrirlash: {selectedUnit.title}
                  </h3>
                  <button
                    type="button"
                    onClick={() => setSelectedUnit(null)}
                    className="text-xs font-bold text-slate-400"
                  >
                    Yopish
                  </button>
                </div>

                <input
                  type="text"
                  value={editTitle}
                  onChange={(e) => setEditTitle(e.target.value)}
                  className="w-full rounded-xl border border-slate-200 px-3 py-2 text-xs"
                />
                <textarea
                  rows={3}
                  value={editRule}
                  onChange={(e) => setEditRule(e.target.value)}
                  placeholder="Mavzu qoidasi va tushuntirish..."
                  className="w-full rounded-xl border border-slate-200 p-3 text-xs"
                />
                <div className="flex items-center justify-between gap-2">
                  <button
                    type="button"
                    onClick={() => setEditFree((f) => (f ? 0 : 1))}
                    className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-2 text-xs font-bold ${
                      editFree ? "bg-emerald-100 text-emerald-800" : "bg-amber-100 text-amber-800"
                    }`}
                  >
                    {editFree ? <Unlock className="h-3.5 w-3.5" /> : <Lock className="h-3.5 w-3.5" />}
                    {editFree ? "Bepul dars" : "Premium dars"}
                  </button>
                  <button
                    type="button"
                    disabled={busy}
                    onClick={handleSaveUnit}
                    className="rounded-xl bg-sky-600 px-4 py-2 text-xs font-bold text-white"
                  >
                    Saqlash
                  </button>
                </div>

                {/* Upload PDF directly into this unit */}
                <label className="flex cursor-pointer items-center justify-center gap-2 rounded-2xl border border-dashed border-sky-400 bg-sky-50/70 p-3 text-xs font-bold text-sky-700">
                  <FileUp className="h-4 w-4" />
                  PDF / Word yuklab avtomatik savol tuzish
                  <input
                    type="file"
                    accept=".pdf,.docx,.txt"
                    className="hidden"
                    onChange={handlePdfUpload}
                  />
                </label>

                {/* Add 1 question manually */}
                <form onSubmit={handleAddQuestion} className="space-y-2 border-t pt-3">
                  <p className="text-xs font-bold text-slate-700">Yangi savol qo‘shish:</p>
                  <input
                    type="text"
                    value={qPrompt}
                    onChange={(e) => setQPrompt(e.target.value)}
                    placeholder="Savol matni..."
                    className="w-full rounded-xl border border-slate-200 px-3 py-2 text-xs"
                  />
                  <div className="grid grid-cols-2 gap-2">
                    {qOpts.map((opt, idx) => (
                      <input
                        key={idx}
                        type="text"
                        value={opt}
                        onChange={(e) => {
                          const next = [...qOpts];
                          next[idx] = e.target.value;
                          setQOpts(next);
                        }}
                        placeholder={`Variant ${["A", "B", "C", "D"][idx]}`}
                        className={`rounded-xl border px-3 py-2 text-xs ${
                          qCorrect === idx ? "border-emerald-500 bg-emerald-50/50" : "border-slate-200"
                        }`}
                      />
                    ))}
                  </div>
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-semibold">To‘g‘ri javob:</span>
                    {[0, 1, 2, 3].map((idx) => (
                      <button
                        key={idx}
                        type="button"
                        onClick={() => setQCorrect(idx)}
                        className={`rounded-lg px-2.5 py-1 text-xs font-bold ${
                          qCorrect === idx ? "bg-emerald-600 text-white" : "bg-slate-100 text-slate-600"
                        }`}
                      >
                        {["A", "B", "C", "D"][idx]}
                      </button>
                    ))}
                  </div>
                  <input
                    type="text"
                    value={qExpl}
                    onChange={(e) => setQExpl(e.target.value)}
                    placeholder="O‘zbekcha izoh..."
                    className="w-full rounded-xl border border-slate-200 px-3 py-2 text-xs"
                  />
                  <button
                    type="submit"
                    disabled={busy}
                    className="w-full rounded-xl bg-slate-900 py-2.5 text-xs font-bold text-white"
                  >
                    Savolni saqlash
                  </button>
                </form>
              </div>
            )}
          </>
        ) : data && tab === "users" ? (
          <div className="space-y-2 rounded-3xl border border-slate-200/80 bg-white/90 p-4 shadow-sm">
            <h2 className="mb-2 text-sm font-bold">O‘quvchilar va VIP boshqaruvi</h2>
            {data.users.map((u) => (
              <div
                key={u.tg_id}
                className="flex items-center justify-between gap-2 rounded-2xl border border-slate-100 bg-slate-50/80 p-3"
              >
                <div className="min-w-0">
                  <p className="truncate text-xs font-bold">{u.first_name}</p>
                  <p className="text-[11px] text-slate-500">
                    ID: {u.tg_id} · {u.xp} XP
                  </p>
                </div>
                <button
                  type="button"
                  onClick={() => handleToggleVip(u)}
                  className={`inline-flex items-center gap-1 rounded-xl px-3 py-1.5 text-[11px] font-bold ${
                    u.vip_unlocked
                      ? "bg-amber-400 text-slate-950"
                      : "bg-slate-200 text-slate-700"
                  }`}
                >
                  <CheckCircle2 className="h-3.5 w-3.5" />
                  {u.vip_unlocked ? "VIP Ochiq" : "VIP Ochish"}
                </button>
              </div>
            ))}
          </div>
        ) : (
          data && (
            <div className="grid grid-cols-2 gap-3">
              {[
                { label: "O‘quvchilar", val: data.stats.tg_users },
                { label: "Savollar", val: data.stats.bot_questions },
                { label: "Idiom/Kartalar", val: data.stats.english_cards },
                { label: "Jami javoblar", val: data.stats.polls_answered },
              ].map((s) => (
                <div
                  key={s.label}
                  className="rounded-3xl border border-slate-200/80 bg-white/90 p-4 shadow-sm"
                >
                  <p className="text-xs text-slate-500">{s.label}</p>
                  <p className="mt-1 text-2xl font-extrabold text-slate-950">{s.val}</p>
                </div>
              ))}
            </div>
          )
        )}
      </main>

      <nav className="fixed inset-x-0 bottom-3 z-40 px-3">
        <div className="mx-auto flex max-w-sm gap-1 rounded-3xl border border-slate-200 bg-white/90 p-1.5 shadow-lg backdrop-blur-xl">
          {[
            { id: "lessons" as const, label: "Darslar", icon: BookOpen },
            { id: "users" as const, label: "VIP", icon: Users },
            { id: "stats" as const, label: "Statistika", icon: Sparkles },
          ].map((item) => {
            const Icon = item.icon;
            const active = tab === item.id;
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => setTab(item.id)}
                className={`flex flex-1 flex-col items-center gap-0.5 rounded-2xl py-2 text-[11px] font-bold ${
                  active ? "bg-sky-600 text-white" : "text-slate-600"
                }`}
              >
                <Icon className="h-4 w-4" />
                <span>{item.label}</span>
              </button>
            );
          })}
        </div>
      </nav>
    </div>
  );
};

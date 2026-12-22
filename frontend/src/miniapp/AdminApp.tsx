import React, { useCallback, useEffect, useState } from "react";
import {
  ArrowDown,
  ArrowUp,
  BookOpen,
  CheckCircle2,
  Crown,
  FileUp,
  Languages,
  Lock,
  MessageSquareText,
  Pencil,
  Plus,
  RotateCcw,
  Sparkles,
  Trash2,
  Unlock,
  Users,
  X,
} from "lucide-react";
import { BrandLogo } from "../components/BrandLogo";
import { useApp } from "../context/AppContext";
import { confirmAction, getTelegramInitData } from "./miniappApi";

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
  is_admin?: boolean;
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

interface AdminQuestion {
  id: number;
  prompt: string;
  options: string[];
  correct_index: number;
  explanation: string;
}

interface AdminCard {
  id: number;
  kind: "idiom" | "phrasal" | "nuance";
  term_en: string;
  short_uz: string;
  explanation_uz: string;
  example_text: string;
}

interface AdminWord {
  id: number;
  unit_id: number;
  topic: string;
  word: string;
  ipa: string;
  part_of_speech: string;
  translation_uz: string;
  definition_en: string;
  example_en: string;
  example_uz: string;
}

interface AdminText {
  key: string;
  group: "messages" | "menu" | "start_buttons";
  label: string;
  default: string;
  value: string;
  overridden: boolean;
  placeholders: string[];
  max_len: number;
  is_button: boolean;
}

type AdminTab = "lessons" | "vocab" | "texts" | "users" | "stats";

const LETTERS = ["A", "B", "C", "D"];
const CARD_KINDS: Array<{ id: AdminCard["kind"]; label: string }> = [
  { id: "idiom", label: "Idiom" },
  { id: "phrasal", label: "Phrasal verb" },
  { id: "nuance", label: "Farqli so‘zlar" },
];
const TEXT_GROUPS: Array<{ id: AdminText["group"]; title: string; hint: string }> = [
  { id: "messages", title: "Bot xabarlari", hint: "**so‘z** — qalin yozuv. {name} kabi o‘zgaruvchilarni bot o‘zi to‘ldiradi." },
  { id: "menu", title: "Pastki menyu tugmalari", hint: "O‘quvchilar /start bosganda yangi nomlarni ko‘radi." },
  { id: "start_buttons", title: "/start xabari ostidagi tugmalar", hint: "Yangi /start xabarida ko‘rinadi." },
];

const inputCls = "w-full rounded-xl border border-slate-200 px-3 py-2 text-xs outline-none focus:border-sky-500";
const panelCls = "rounded-3xl border border-slate-200/80 bg-white/90 p-4 shadow-sm";
const iconBtn = "inline-flex h-7 w-7 items-center justify-center rounded-lg border border-slate-200 bg-white text-slate-600 disabled:opacity-40";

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
    const detail = Array.isArray(err?.detail) ? "Maydonlarni to‘g‘ri to‘ldiring." : err?.detail;
    throw new Error(detail || `Xatolik (${res.status})`);
  }
  return res.json() as Promise<T>;
}

const emptyCard = (): Omit<AdminCard, "id"> => ({
  kind: "idiom",
  term_en: "",
  short_uz: "",
  explanation_uz: "",
  example_text: "",
});

const emptyWord = (unitId = 0): Omit<AdminWord, "id" | "topic"> => ({
  unit_id: unitId,
  word: "",
  ipa: "",
  part_of_speech: "noun",
  translation_uz: "",
  definition_en: "",
  example_en: "",
  example_uz: "",
});

export const AdminApp: React.FC = () => {
  const { notify } = useApp();
  const [tab, setTab] = useState<AdminTab>("lessons");
  const [data, setData] = useState<AdminOverview | null>(null);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  // Sections
  const [newCatTitle, setNewCatTitle] = useState("");
  const [newCatDesc, setNewCatDesc] = useState("");
  const [editCatId, setEditCatId] = useState<number | null>(null);
  const [editCatTitle, setEditCatTitle] = useState("");
  const [editCatDesc, setEditCatDesc] = useState("");
  const [newUnitCatId, setNewUnitCatId] = useState<number | null>(null);
  const [newUnitTitle, setNewUnitTitle] = useState("");
  const [autoCatId, setAutoCatId] = useState<number | null>(null);
  const [autoTrack, setAutoTrack] = useState<"grammar" | "vocabulary">("grammar");
  const [autoText, setAutoText] = useState("");
  const [autoIsFree, setAutoIsFree] = useState(0);

  // Lesson editor
  const [selectedUnit, setSelectedUnit] = useState<AdminUnit | null>(null);
  const [editTitle, setEditTitle] = useState("");
  const [editNumber, setEditNumber] = useState(1);
  const [editRule, setEditRule] = useState("");
  const [editFree, setEditFree] = useState(1);
  const [questions, setQuestions] = useState<AdminQuestion[]>([]);

  // Question form (add or edit)
  const [editQId, setEditQId] = useState<number | null>(null);
  const [qPrompt, setQPrompt] = useState("");
  const [qOpts, setQOpts] = useState(["", "", "", ""]);
  const [qCorrect, setQCorrect] = useState(0);
  const [qExpl, setQExpl] = useState("");

  // Vocabulary
  const [vocabSub, setVocabSub] = useState<"cards" | "words">("cards");
  const [cards, setCards] = useState<AdminCard[]>([]);
  const [cardForm, setCardForm] = useState(emptyCard());
  const [editCardId, setEditCardId] = useState<number | null>(null);
  const [words, setWords] = useState<AdminWord[]>([]);
  const [topics, setTopics] = useState<Array<{ id: number; title_uz: string }>>([]);
  const [wordForm, setWordForm] = useState(emptyWord());
  const [editWordId, setEditWordId] = useState<number | null>(null);

  // Texts
  const [textItems, setTextItems] = useState<AdminText[]>([]);
  const [textDrafts, setTextDrafts] = useState<Record<string, string>>({});

  const fail = useCallback(
    (err: unknown, fallback: string) => notify(err instanceof Error ? err.message : fallback, "error"),
    [notify]
  );

  const load = useCallback(async () => {
    setErrorMsg(null);
    try {
      const ov = await adminReq<AdminOverview>("/api/admin-app/overview");
      setData(ov);
      return ov;
    } catch (err) {
      const msg = err instanceof Error ? err.message : "Yuklanmadi";
      setErrorMsg(msg);
      notify(msg, "error");
      return null;
    } finally {
      setLoading(false);
    }
  }, [notify]);

  const loadQuestions = useCallback(
    async (unitId: number) => {
      try {
        const res = await adminReq<{ questions: AdminQuestion[] }>(`/api/admin-app/units/${unitId}/questions`);
        setQuestions(res.questions);
      } catch (err) {
        fail(err, "Savollar yuklanmadi");
      }
    },
    [fail]
  );

  const loadVocab = useCallback(async () => {
    try {
      const [c, v] = await Promise.all([
        adminReq<{ cards: AdminCard[] }>("/api/admin-app/cards"),
        adminReq<{ words: AdminWord[]; topics: Array<{ id: number; title_uz: string }> }>("/api/admin-app/vocab"),
      ]);
      setCards(c.cards);
      setWords(v.words);
      setTopics(v.topics);
      setWordForm((f) => (f.unit_id ? f : emptyWord(v.topics[0]?.id || 0)));
    } catch (err) {
      fail(err, "Lug‘at yuklanmadi");
    }
  }, [fail]);

  const loadTexts = useCallback(async () => {
    try {
      const res = await adminReq<{ texts: AdminText[] }>("/api/admin-app/texts");
      setTextItems(res.texts);
      setTextDrafts(Object.fromEntries(res.texts.map((t) => [t.key, t.value])));
    } catch (err) {
      fail(err, "Matnlar yuklanmadi");
    }
  }, [fail]);

  useEffect(() => {
    window.Telegram?.WebApp?.ready?.();
    window.Telegram?.WebApp?.expand?.();
    void load();
  }, [load]);

  useEffect(() => {
    if (tab === "vocab" && cards.length === 0) void loadVocab();
    if (tab === "texts" && textItems.length === 0) void loadTexts();
  }, [tab, cards.length, textItems.length, loadVocab, loadTexts]);

  const run = async (action: () => Promise<unknown>, okMsg: string, failMsg: string) => {
    setBusy(true);
    try {
      await action();
      notify(okMsg, "success");
      return true;
    } catch (err) {
      fail(err, failMsg);
      return false;
    } finally {
      setBusy(false);
    }
  };

  // ---------- Sections ----------

  const handleCreateCategory = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newCatTitle.trim()) return;
    const ok = await run(
      () =>
        adminReq("/api/admin-app/categories", {
          method: "POST",
          body: JSON.stringify({ title: newCatTitle, description: newCatDesc }),
        }),
      "Yangi bo‘lim qo‘shildi — botda darhol ko‘rinadi!",
      "Bo‘lim qo‘shilmadi"
    );
    if (ok) {
      setNewCatTitle("");
      setNewCatDesc("");
      await load();
    }
  };

  const handleSaveCategory = async (catId: number) => {
    const ok = await run(
      () =>
        adminReq(`/api/admin-app/categories/${catId}`, {
          method: "PUT",
          body: JSON.stringify({ title: editCatTitle, description: editCatDesc }),
        }),
      "Bo‘lim saqlandi",
      "Saqlanmadi"
    );
    if (ok) {
      setEditCatId(null);
      await load();
    }
  };

  const handleDeleteCategory = async (cat: AdminCategory) => {
    const yes = await confirmAction(
      `«${cat.title}» bo‘limi ichidagi ${cat.units.length} ta dars va ${cat.q_count} ta savol bilan o‘chiriladi. Buni qaytarib bo‘lmaydi. Davom etasizmi?`
    );
    if (!yes) return;
    const ok = await run(
      () => adminReq(`/api/admin-app/categories/${cat.id}`, { method: "DELETE" }),
      "Bo‘lim o‘chirildi",
      "O‘chirilmadi"
    );
    if (ok) {
      if (selectedUnit && selectedUnit.category_id === cat.id) setSelectedUnit(null);
      await load();
    }
  };

  const handleMoveCategory = async (catId: number, direction: "up" | "down") => {
    setBusy(true);
    try {
      await adminReq(`/api/admin-app/categories/${catId}/move`, {
        method: "POST",
        body: JSON.stringify({ direction }),
      });
      await load();
    } catch (err) {
      fail(err, "Tartib o‘zgarmadi");
    } finally {
      setBusy(false);
    }
  };

  const handleCreateUnit = async (cat: AdminCategory) => {
    if (!newUnitTitle.trim()) return;
    const nextNumber = Math.max(0, ...cat.units.map((u) => u.unit_number)) + 1;
    const ok = await run(
      () =>
        adminReq("/api/admin-app/units", {
          method: "POST",
          body: JSON.stringify({ category_id: cat.id, unit_number: Math.min(999, nextNumber), title: newUnitTitle }),
        }),
      "Dars qo‘shildi",
      "Dars qo‘shilmadi"
    );
    if (ok) {
      setNewUnitTitle("");
      setNewUnitCatId(null);
      await load();
    }
  };

  const handleAutoCreateTopics = async (cat: AdminCategory) => {
    if (!autoText.trim()) return;
    setBusy(true);
    try {
      const res = await adminReq<{ ok: boolean; created_units: number; created_questions: number; skipped: number }>(
        "/api/admin-app/topics/auto-create",
        {
          method: "POST",
          body: JSON.stringify({
            category_id: cat.id,
            track: autoTrack,
            topics_text: autoText,
            is_free: autoIsFree,
            questions_per_topic: 3,
          }),
        }
      );
      notify(`${res.created_units} ta mavzu + ${res.created_questions} ta test qo‘shildi!`, "success");
      setAutoText("");
      setAutoCatId(null);
      await load();
    } catch (err) {
      fail(err, "Avtomatik mavzular qo‘shilmadi");
    } finally {
      setBusy(false);
    }
  };

  // ---------- Lesson editor ----------

  const resetQuestionForm = () => {
    setEditQId(null);
    setQPrompt("");
    setQOpts(["", "", "", ""]);
    setQCorrect(0);
    setQExpl("");
  };

  const openUnit = (u: AdminUnit) => {
    setSelectedUnit(u);
    setEditTitle(u.title);
    setEditNumber(u.unit_number);
    setEditRule(u.rule_uz || "");
    setEditFree(u.is_free);
    resetQuestionForm();
    setQuestions([]);
    void loadQuestions(u.id);
    window.setTimeout(() => document.getElementById("unit-editor")?.scrollIntoView({ behavior: "smooth" }), 50);
  };

  const handleSaveUnit = async () => {
    if (!selectedUnit) return;
    const ok = await run(
      () =>
        adminReq(`/api/admin-app/units/${selectedUnit.id}`, {
          method: "PUT",
          body: JSON.stringify({ title: editTitle, is_free: editFree, rule_uz: editRule, unit_number: editNumber }),
        }),
      "Dars va qoida saqlandi!",
      "Saqlanmadi"
    );
    if (ok) await load();
  };

  const handleDeleteUnit = async (u: AdminUnit) => {
    const yes = await confirmAction(`«${u.title}» darsi va undagi ${u.q_count} ta savol o‘chiriladi. Davom etasizmi?`);
    if (!yes) return;
    const ok = await run(
      () => adminReq(`/api/admin-app/units/${u.id}`, { method: "DELETE" }),
      "Dars o‘chirildi",
      "O‘chirilmadi"
    );
    if (ok) {
      if (selectedUnit?.id === u.id) setSelectedUnit(null);
      await load();
    }
  };

  const handleSubmitQuestion = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedUnit || !qPrompt.trim()) return;
    // keep only filled options, and move the correct answer index with them
    const filled = qOpts.map((o, i) => ({ o: o.trim(), i })).filter((x) => x.o);
    const correctPos = filled.findIndex((x) => x.i === qCorrect);
    if (filled.length < 2) {
      notify("Kamida 2 ta variant yozing", "error");
      return;
    }
    if (correctPos < 0) {
      notify("To‘g‘ri javob sifatida to‘ldirilgan variantni tanlang", "error");
      return;
    }
    const body = JSON.stringify({
      unit_id: selectedUnit.id,
      prompt: qPrompt,
      options: filled.map((x) => x.o),
      correct_index: correctPos,
      explanation: qExpl,
    });
    const ok = await run(
      () =>
        editQId
          ? adminReq(`/api/admin-app/questions/${editQId}`, { method: "PUT", body })
          : adminReq("/api/admin-app/questions", { method: "POST", body }),
      editQId ? "Savol saqlandi" : "Savol qo‘shildi!",
      "Savol saqlanmadi"
    );
    if (ok) {
      resetQuestionForm();
      await Promise.all([loadQuestions(selectedUnit.id), load()]);
    }
  };

  const startEditQuestion = (q: AdminQuestion) => {
    setEditQId(q.id);
    setQPrompt(q.prompt);
    setQOpts([0, 1, 2, 3].map((i) => q.options[i] || ""));
    setQCorrect(q.correct_index);
    setQExpl(q.explanation || "");
    window.setTimeout(() => document.getElementById("question-form")?.scrollIntoView({ behavior: "smooth" }), 50);
  };

  const handleDeleteQuestion = async (q: AdminQuestion) => {
    if (!selectedUnit) return;
    const yes = await confirmAction(`Savol o‘chirilsinmi?\n\n«${q.prompt}»`);
    if (!yes) return;
    const ok = await run(
      () => adminReq(`/api/admin-app/questions/${q.id}`, { method: "DELETE" }),
      "Savol o‘chirildi",
      "O‘chirilmadi"
    );
    if (ok) {
      if (editQId === q.id) resetQuestionForm();
      await Promise.all([loadQuestions(selectedUnit.id), load()]);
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
      notify(`Fayldan ${res.added} ta savol qo‘shildi!`, "success");
      await Promise.all([loadQuestions(selectedUnit.id), load()]);
    } catch (err) {
      fail(err, "Fayl o‘qilmadi");
    } finally {
      setBusy(false);
      e.target.value = "";
    }
  };

  // ---------- Vocabulary ----------

  const handleSubmitCard = async (e: React.FormEvent) => {
    e.preventDefault();
    const body = JSON.stringify(cardForm);
    const ok = await run(
      () =>
        editCardId
          ? adminReq(`/api/admin-app/cards/${editCardId}`, { method: "PUT", body })
          : adminReq("/api/admin-app/cards", { method: "POST", body }),
      editCardId ? "Karta saqlandi" : "Karta qo‘shildi",
      "Karta saqlanmadi"
    );
    if (ok) {
      setEditCardId(null);
      setCardForm(emptyCard());
      await loadVocab();
    }
  };

  const handleDeleteCard = async (c: AdminCard) => {
    if (!(await confirmAction(`«${c.term_en}» kartasi o‘chirilsinmi?`))) return;
    const ok = await run(
      () => adminReq(`/api/admin-app/cards/${c.id}`, { method: "DELETE" }),
      "Karta o‘chirildi",
      "O‘chirilmadi"
    );
    if (ok) await loadVocab();
  };

  const handleSubmitWord = async (e: React.FormEvent) => {
    e.preventDefault();
    const body = JSON.stringify(wordForm);
    const ok = await run(
      () =>
        editWordId
          ? adminReq(`/api/admin-app/vocab/${editWordId}`, { method: "PUT", body })
          : adminReq("/api/admin-app/vocab", { method: "POST", body }),
      editWordId ? "So‘z saqlandi" : "So‘z qo‘shildi",
      "So‘z saqlanmadi"
    );
    if (ok) {
      setEditWordId(null);
      setWordForm(emptyWord(wordForm.unit_id));
      await loadVocab();
    }
  };

  const handleDeleteWord = async (w: AdminWord) => {
    if (!(await confirmAction(`«${w.word}» so‘zi o‘chirilsinmi? O‘quvchilarning bu so‘z bo‘yicha natijasi ham o‘chadi.`))) return;
    const ok = await run(
      () => adminReq(`/api/admin-app/vocab/${w.id}`, { method: "DELETE" }),
      "So‘z o‘chirildi",
      "O‘chirilmadi"
    );
    if (ok) await loadVocab();
  };

  // ---------- Texts ----------

  const handleSaveText = async (t: AdminText) => {
    const value = textDrafts[t.key] ?? t.value;
    const ok = await run(
      () => adminReq(`/api/admin-app/texts/${t.key}`, { method: "PUT", body: JSON.stringify({ value }) }),
      "Saqlandi — bot darhol yangi matnni ishlatadi",
      "Saqlanmadi"
    );
    if (ok) await loadTexts();
  };

  const handleResetText = async (t: AdminText) => {
    if (!(await confirmAction(`«${t.label}» asl holiga qaytarilsinmi?`))) return;
    const ok = await run(
      () => adminReq(`/api/admin-app/texts/${t.key}`, { method: "DELETE" }),
      "Asl matn qaytarildi",
      "Qaytarilmadi"
    );
    if (ok) await loadTexts();
  };

  // ---------- Users ----------

  const handleToggleVip = async (u: AdminUserRow) => {
    try {
      const fd = new FormData();
      fd.append("unlocked", String(!u.vip_unlocked));
      await adminReq(`/api/admin-app/users/${u.tg_id}/vip`, { method: "POST", body: fd });
      notify(u.vip_unlocked ? "VIP o‘chirildi" : "VIP faollashtirildi!", "success");
      await load();
    } catch (err) {
      fail(err, "Xatolik");
    }
  };

  // ---------- Render ----------

  const renderLessons = (d: AdminOverview) => (
    <>
      <form onSubmit={handleCreateCategory} className={`space-y-2.5 ${panelCls}`}>
        <h2 className="flex items-center gap-1.5 text-sm font-bold text-slate-900">
          <Plus className="h-4 w-4 text-sky-600" />
          Yangi bo‘lim qo‘shish
        </h2>
        <input
          type="text"
          value={newCatTitle}
          onChange={(e) => setNewCatTitle(e.target.value)}
          placeholder="Bo‘lim nomi (masalan: 📚 Reading & Vocabulary)"
          className={inputCls}
        />
        <input
          type="text"
          value={newCatDesc}
          onChange={(e) => setNewCatDesc(e.target.value)}
          placeholder="Qisqa tavsif..."
          className={inputCls}
        />
        <button
          type="submit"
          disabled={busy || !newCatTitle.trim()}
          className="w-full rounded-xl bg-gradient-to-r from-sky-600 to-indigo-600 py-2.5 text-xs font-bold text-white shadow-sm disabled:opacity-50"
        >
          Bo‘limni yaratish
        </button>
      </form>

      <div className="space-y-3">
        {d.categories.map((cat, idx) => (
          <div key={cat.id} className={panelCls}>
            {editCatId === cat.id ? (
              <div className="mb-3 space-y-2">
                <input value={editCatTitle} onChange={(e) => setEditCatTitle(e.target.value)} className={inputCls} />
                <input
                  value={editCatDesc}
                  onChange={(e) => setEditCatDesc(e.target.value)}
                  placeholder="Tavsif"
                  className={inputCls}
                />
                <div className="flex gap-2">
                  <button
                    type="button"
                    disabled={busy || editCatTitle.trim().length < 2}
                    onClick={() => void handleSaveCategory(cat.id)}
                    className="flex-1 rounded-xl bg-sky-600 py-2 text-xs font-bold text-white disabled:opacity-50"
                  >
                    Saqlash
                  </button>
                  <button
                    type="button"
                    onClick={() => setEditCatId(null)}
                    className="rounded-xl bg-slate-100 px-4 py-2 text-xs font-bold text-slate-600"
                  >
                    Bekor
                  </button>
                </div>
              </div>
            ) : (
              <div className="mb-2 flex items-start justify-between gap-2">
                <div className="min-w-0">
                  <h3 className="text-sm font-bold text-slate-950">{cat.title}</h3>
                  {cat.description && <p className="text-[11px] text-slate-500">{cat.description}</p>}
                  <p className="mt-0.5 text-[11px] font-semibold text-sky-700">
                    {cat.units.length} dars · {cat.q_count} savol
                  </p>
                </div>
                <div className="flex shrink-0 gap-1">
                  <button
                    type="button"
                    title="Yuqoriga"
                    disabled={busy || idx === 0}
                    onClick={() => void handleMoveCategory(cat.id, "up")}
                    className={iconBtn}
                  >
                    <ArrowUp className="h-3.5 w-3.5" />
                  </button>
                  <button
                    type="button"
                    title="Pastga"
                    disabled={busy || idx === d.categories.length - 1}
                    onClick={() => void handleMoveCategory(cat.id, "down")}
                    className={iconBtn}
                  >
                    <ArrowDown className="h-3.5 w-3.5" />
                  </button>
                  <button
                    type="button"
                    title="Tahrirlash"
                    onClick={() => {
                      setEditCatId(cat.id);
                      setEditCatTitle(cat.title);
                      setEditCatDesc(cat.description || "");
                    }}
                    className={iconBtn}
                  >
                    <Pencil className="h-3.5 w-3.5" />
                  </button>
                  <button
                    type="button"
                    title="O‘chirish"
                    disabled={busy}
                    onClick={() => void handleDeleteCategory(cat)}
                    className={`${iconBtn} text-rose-600`}
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            )}

            <div className="space-y-2">
              {cat.units.map((u) => (
                <div
                  key={u.id}
                  className={`flex items-center justify-between gap-2 rounded-2xl border p-3 ${
                    selectedUnit?.id === u.id ? "border-sky-400 bg-sky-50" : "border-slate-100 bg-slate-50/80"
                  }`}
                >
                  <div className="min-w-0">
                    <p className="truncate text-xs font-bold text-slate-900">
                      {u.unit_number}. {u.title}
                    </p>
                    <p className="text-[11px] text-slate-500">
                      {u.q_count} savol · {u.is_free ? "Bepul" : "🔒 Premium"}
                    </p>
                  </div>
                  <div className="flex shrink-0 gap-1">
                    <button
                      type="button"
                      onClick={() => openUnit(u)}
                      className="rounded-xl bg-slate-900 px-3 py-1.5 text-[11px] font-bold text-white"
                    >
                      Ochish
                    </button>
                    <button
                      type="button"
                      title="Darsni o‘chirish"
                      disabled={busy}
                      onClick={() => void handleDeleteUnit(u)}
                      className={`${iconBtn} text-rose-600`}
                    >
                      <Trash2 className="h-3.5 w-3.5" />
                    </button>
                  </div>
                </div>
              ))}

              {newUnitCatId === cat.id ? (
                <div className="flex gap-2">
                  <input
                    autoFocus
                    value={newUnitTitle}
                    onChange={(e) => setNewUnitTitle(e.target.value)}
                    placeholder="Yangi dars nomi"
                    className={inputCls}
                  />
                  <button
                    type="button"
                    disabled={busy || newUnitTitle.trim().length < 2}
                    onClick={() => void handleCreateUnit(cat)}
                    className="shrink-0 rounded-xl bg-sky-600 px-3 text-xs font-bold text-white disabled:opacity-50"
                  >
                    Qo‘shish
                  </button>
                  <button
                    type="button"
                    onClick={() => setNewUnitCatId(null)}
                    className={`${iconBtn} h-auto`}
                    title="Bekor"
                  >
                    <X className="h-3.5 w-3.5" />
                  </button>
                </div>
              ) : (
                <div className="grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      setNewUnitCatId(cat.id);
                      setNewUnitTitle("");
                    }}
                    className="rounded-2xl border border-dashed border-slate-300 py-2 text-[11px] font-bold text-slate-500"
                  >
                    + Dars qo‘shish
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setAutoCatId(autoCatId === cat.id ? null : cat.id);
                      setAutoText("");
                    }}
                    className="rounded-2xl border border-dashed border-sky-400 bg-sky-50/70 py-2 text-[11px] font-bold text-sky-700"
                  >
                    ✨ Avto Mavzu + Qoida/Test
                  </button>
                </div>
              )}

              {autoCatId === cat.id && (
                <div className="space-y-2 rounded-2xl border border-sky-300/70 bg-sky-50/60 p-3">
                  <p className="text-[11px] font-extrabold text-sky-900">
                    Mavzu nomlarini tashlang — qoida va test avtomatik qo‘shiladi:
                  </p>
                  <div className="flex flex-wrap gap-2">
                    <select
                      value={autoTrack}
                      onChange={(e) => setAutoTrack(e.target.value as "grammar" | "vocabulary")}
                      className="rounded-xl border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-bold"
                    >
                      <option value="grammar">📘 Grammar</option>
                      <option value="vocabulary">📚 Vocabulary</option>
                    </select>
                    <select
                      value={autoIsFree}
                      onChange={(e) => setAutoIsFree(Number(e.target.value))}
                      className="rounded-xl border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-bold"
                    >
                      <option value={0}>🔒 Premium dars</option>
                      <option value={1}>🆓 Bepul dars</option>
                    </select>
                  </div>
                  <textarea
                    rows={4}
                    value={autoText}
                    onChange={(e) => setAutoText(e.target.value)}
                    placeholder={"1. Present Simple\n2. Past Continuous\n3. Travel and Holidays"}
                    className={inputCls}
                  />
                  <div className="flex gap-2">
                    <button
                      type="button"
                      disabled={busy || autoText.trim().length < 2}
                      onClick={() => void handleAutoCreateTopics(cat)}
                      className="flex-1 rounded-xl bg-sky-600 px-3 py-2 text-xs font-bold text-white disabled:opacity-50"
                    >
                      ✨ Qoida + Test yaratish
                    </button>
                    <button
                      type="button"
                      onClick={() => setAutoCatId(null)}
                      className="rounded-xl border border-slate-200 bg-white px-3 py-2 text-xs font-bold text-slate-600"
                    >
                      Yopish
                    </button>
                  </div>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>

      {selectedUnit && (
        <div id="unit-editor" className="space-y-3 rounded-3xl border-2 border-sky-400/50 bg-white p-4 shadow-md">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-extrabold text-sky-700">Dars: {selectedUnit.title}</h3>
            <button type="button" onClick={() => setSelectedUnit(null)} className="text-xs font-bold text-slate-400">
              Yopish
            </button>
          </div>

          <div className="grid grid-cols-[64px_1fr] gap-2">
            <input
              type="number"
              min={1}
              max={99}
              value={editNumber}
              onChange={(e) => setEditNumber(Math.max(1, Math.min(99, Number(e.target.value) || 1)))}
              title="Dars raqami"
              className={inputCls}
            />
            <input type="text" value={editTitle} onChange={(e) => setEditTitle(e.target.value)} className={inputCls} />
          </div>
          <textarea
            rows={4}
            value={editRule}
            onChange={(e) => setEditRule(e.target.value)}
            placeholder="Mavzu qoidasi va tushuntirish (test oldidan ko‘rsatiladi)..."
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
              disabled={busy || editTitle.trim().length < 2}
              onClick={() => void handleSaveUnit()}
              className="rounded-xl bg-sky-600 px-4 py-2 text-xs font-bold text-white disabled:opacity-50"
            >
              Darsni saqlash
            </button>
          </div>

          <label className="flex cursor-pointer items-center justify-center gap-2 rounded-2xl border border-dashed border-sky-400 bg-sky-50/70 p-3 text-xs font-bold text-sky-700">
            <FileUp className="h-4 w-4" />
            PDF / Word yuklab avtomatik savol tuzish
            <input type="file" accept=".pdf,.docx,.txt" className="hidden" onChange={handlePdfUpload} />
          </label>

          <div className="space-y-2 border-t pt-3">
            <p className="text-xs font-bold text-slate-700">Savollar ({questions.length})</p>
            {questions.length === 0 && <p className="text-[11px] text-slate-400">Bu darsda hali savol yo‘q.</p>}
            {questions.map((q, i) => (
              <div
                key={q.id}
                className={`rounded-2xl border p-3 ${editQId === q.id ? "border-sky-400 bg-sky-50" : "border-slate-100 bg-slate-50/80"}`}
              >
                <div className="flex items-start justify-between gap-2">
                  <p className="text-xs font-bold text-slate-900">
                    {i + 1}. {q.prompt}
                  </p>
                  <div className="flex shrink-0 gap-1">
                    <button type="button" title="Tahrirlash" onClick={() => startEditQuestion(q)} className={iconBtn}>
                      <Pencil className="h-3.5 w-3.5" />
                    </button>
                    <button
                      type="button"
                      title="O‘chirish"
                      disabled={busy}
                      onClick={() => void handleDeleteQuestion(q)}
                      className={`${iconBtn} text-rose-600`}
                    >
                      <Trash2 className="h-3.5 w-3.5" />
                    </button>
                  </div>
                </div>
                <div className="mt-1.5 flex flex-wrap gap-1">
                  {q.options.map((o, oi) => (
                    <span
                      key={oi}
                      className={`rounded-lg px-2 py-0.5 text-[11px] ${
                        oi === q.correct_index ? "bg-emerald-100 font-bold text-emerald-800" : "bg-white text-slate-600"
                      }`}
                    >
                      {LETTERS[oi]}) {o}
                    </span>
                  ))}
                </div>
                {q.explanation && <p className="mt-1 text-[11px] text-slate-500">💡 {q.explanation}</p>}
              </div>
            ))}
          </div>

          <form id="question-form" onSubmit={handleSubmitQuestion} className="space-y-2 border-t pt-3">
            <div className="flex items-center justify-between">
              <p className="text-xs font-bold text-slate-700">{editQId ? "Savolni tahrirlash:" : "Yangi savol qo‘shish:"}</p>
              {editQId && (
                <button type="button" onClick={resetQuestionForm} className="text-[11px] font-bold text-slate-400">
                  Bekor qilish
                </button>
              )}
            </div>
            <input
              type="text"
              value={qPrompt}
              onChange={(e) => setQPrompt(e.target.value)}
              placeholder="Savol matni..."
              className={inputCls}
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
                  placeholder={`Variant ${LETTERS[idx]}`}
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
                  {LETTERS[idx]}
                </button>
              ))}
            </div>
            <input
              type="text"
              value={qExpl}
              onChange={(e) => setQExpl(e.target.value)}
              placeholder="O‘zbekcha izoh..."
              className={inputCls}
            />
            <button
              type="submit"
              disabled={busy || qPrompt.trim().length < 3}
              className="w-full rounded-xl bg-slate-900 py-2.5 text-xs font-bold text-white disabled:opacity-50"
            >
              {editQId ? "O‘zgarishlarni saqlash" : "Savolni qo‘shish"}
            </button>
          </form>
        </div>
      )}
    </>
  );

  const renderVocab = () => (
    <>
      <div className="flex gap-1 rounded-2xl bg-white/80 p-1 shadow-sm">
        {[
          { id: "cards" as const, label: `Idiomlar (${cards.length})` },
          { id: "words" as const, label: `SRS so‘zlar (${words.length})` },
        ].map((s) => (
          <button
            key={s.id}
            type="button"
            onClick={() => setVocabSub(s.id)}
            className={`flex-1 rounded-xl py-2 text-xs font-bold ${vocabSub === s.id ? "bg-sky-600 text-white" : "text-slate-600"}`}
          >
            {s.label}
          </button>
        ))}
      </div>

      {vocabSub === "cards" ? (
        <>
          <form onSubmit={handleSubmitCard} className={`space-y-2 ${panelCls}`}>
            <div className="flex items-center justify-between">
              <h2 className="text-sm font-bold">{editCardId ? "Kartani tahrirlash" : "Yangi karta"}</h2>
              {editCardId && (
                <button
                  type="button"
                  onClick={() => {
                    setEditCardId(null);
                    setCardForm(emptyCard());
                  }}
                  className="text-[11px] font-bold text-slate-400"
                >
                  Bekor qilish
                </button>
              )}
            </div>
            <div className="flex gap-1">
              {CARD_KINDS.map((k) => (
                <button
                  key={k.id}
                  type="button"
                  onClick={() => setCardForm({ ...cardForm, kind: k.id })}
                  className={`flex-1 rounded-lg py-1.5 text-[11px] font-bold ${
                    cardForm.kind === k.id ? "bg-slate-900 text-white" : "bg-slate-100 text-slate-600"
                  }`}
                >
                  {k.label}
                </button>
              ))}
            </div>
            <input
              value={cardForm.term_en}
              onChange={(e) => setCardForm({ ...cardForm, term_en: e.target.value })}
              placeholder="Inglizcha ibora (break the ice)"
              className={inputCls}
            />
            <input
              value={cardForm.short_uz}
              onChange={(e) => setCardForm({ ...cardForm, short_uz: e.target.value })}
              placeholder="Qisqa tarjima"
              className={inputCls}
            />
            <textarea
              rows={3}
              value={cardForm.explanation_uz}
              onChange={(e) => setCardForm({ ...cardForm, explanation_uz: e.target.value })}
              placeholder="O‘zbekcha tushuntirish"
              className="w-full rounded-xl border border-slate-200 p-3 text-xs"
            />
            <input
              value={cardForm.example_text}
              onChange={(e) => setCardForm({ ...cardForm, example_text: e.target.value })}
              placeholder="Misol gap"
              className={inputCls}
            />
            <button
              type="submit"
              disabled={busy || !cardForm.term_en.trim() || !cardForm.short_uz.trim() || !cardForm.explanation_uz.trim()}
              className="w-full rounded-xl bg-slate-900 py-2.5 text-xs font-bold text-white disabled:opacity-50"
            >
              {editCardId ? "Saqlash" : "Kartani qo‘shish"}
            </button>
          </form>
          <div className="space-y-2">
            {cards.map((c) => (
              <div key={c.id} className="flex items-start justify-between gap-2 rounded-2xl border border-slate-100 bg-white p-3">
                <div className="min-w-0">
                  <p className="text-xs font-bold text-slate-900">
                    {c.term_en} <span className="font-normal text-slate-500">— {c.short_uz}</span>
                  </p>
                  <p className="text-[11px] text-slate-400">{CARD_KINDS.find((k) => k.id === c.kind)?.label}</p>
                </div>
                <div className="flex shrink-0 gap-1">
                  <button
                    type="button"
                    title="Tahrirlash"
                    onClick={() => {
                      setEditCardId(c.id);
                      setCardForm({
                        kind: c.kind,
                        term_en: c.term_en,
                        short_uz: c.short_uz,
                        explanation_uz: c.explanation_uz,
                        example_text: c.example_text || "",
                      });
                      window.scrollTo({ top: 0, behavior: "smooth" });
                    }}
                    className={iconBtn}
                  >
                    <Pencil className="h-3.5 w-3.5" />
                  </button>
                  <button
                    type="button"
                    title="O‘chirish"
                    disabled={busy}
                    onClick={() => void handleDeleteCard(c)}
                    className={`${iconBtn} text-rose-600`}
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        </>
      ) : (
        <>
          <form onSubmit={handleSubmitWord} className={`space-y-2 ${panelCls}`}>
            <div className="flex items-center justify-between">
              <h2 className="text-sm font-bold">{editWordId ? "So‘zni tahrirlash" : "Yangi so‘z"}</h2>
              {editWordId && (
                <button
                  type="button"
                  onClick={() => {
                    setEditWordId(null);
                    setWordForm(emptyWord(wordForm.unit_id));
                  }}
                  className="text-[11px] font-bold text-slate-400"
                >
                  Bekor qilish
                </button>
              )}
            </div>
            <select
              value={wordForm.unit_id}
              onChange={(e) => setWordForm({ ...wordForm, unit_id: Number(e.target.value) })}
              className={inputCls}
            >
              {topics.map((t) => (
                <option key={t.id} value={t.id}>
                  Mavzu: {t.title_uz}
                </option>
              ))}
            </select>
            <div className="grid grid-cols-2 gap-2">
              <input
                value={wordForm.word}
                onChange={(e) => setWordForm({ ...wordForm, word: e.target.value })}
                placeholder="So‘z (apple)"
                className={inputCls}
              />
              <input
                value={wordForm.ipa}
                onChange={(e) => setWordForm({ ...wordForm, ipa: e.target.value })}
                placeholder="IPA (/ˈæp.əl/)"
                className={inputCls}
              />
              <input
                value={wordForm.part_of_speech}
                onChange={(e) => setWordForm({ ...wordForm, part_of_speech: e.target.value })}
                placeholder="Turkum (noun, verb...)"
                className={inputCls}
              />
              <input
                value={wordForm.translation_uz}
                onChange={(e) => setWordForm({ ...wordForm, translation_uz: e.target.value })}
                placeholder="Tarjima (olma)"
                className={inputCls}
              />
            </div>
            <input
              value={wordForm.definition_en}
              onChange={(e) => setWordForm({ ...wordForm, definition_en: e.target.value })}
              placeholder="Inglizcha ta’rif"
              className={inputCls}
            />
            <input
              value={wordForm.example_en}
              onChange={(e) => setWordForm({ ...wordForm, example_en: e.target.value })}
              placeholder="Inglizcha misol"
              className={inputCls}
            />
            <input
              value={wordForm.example_uz}
              onChange={(e) => setWordForm({ ...wordForm, example_uz: e.target.value })}
              placeholder="Misolning tarjimasi"
              className={inputCls}
            />
            <button
              type="submit"
              disabled={
                busy ||
                !wordForm.unit_id ||
                !wordForm.word.trim() ||
                !wordForm.translation_uz.trim() ||
                !wordForm.definition_en.trim() ||
                !wordForm.example_en.trim() ||
                !wordForm.example_uz.trim()
              }
              className="w-full rounded-xl bg-slate-900 py-2.5 text-xs font-bold text-white disabled:opacity-50"
            >
              {editWordId ? "Saqlash" : "So‘zni qo‘shish"}
            </button>
          </form>
          <div className="space-y-2">
            {words.map((w) => (
              <div key={w.id} className="flex items-start justify-between gap-2 rounded-2xl border border-slate-100 bg-white p-3">
                <div className="min-w-0">
                  <p className="text-xs font-bold text-slate-900">
                    {w.word} <span className="font-normal text-slate-400">{w.ipa}</span>{" "}
                    <span className="font-normal text-slate-500">— {w.translation_uz}</span>
                  </p>
                  <p className="truncate text-[11px] text-slate-400">{w.topic}</p>
                </div>
                <div className="flex shrink-0 gap-1">
                  <button
                    type="button"
                    title="Tahrirlash"
                    onClick={() => {
                      setEditWordId(w.id);
                      setWordForm({
                        unit_id: w.unit_id,
                        word: w.word,
                        ipa: w.ipa || "",
                        part_of_speech: w.part_of_speech || "noun",
                        translation_uz: w.translation_uz,
                        definition_en: w.definition_en,
                        example_en: w.example_en,
                        example_uz: w.example_uz,
                      });
                      window.scrollTo({ top: 0, behavior: "smooth" });
                    }}
                    className={iconBtn}
                  >
                    <Pencil className="h-3.5 w-3.5" />
                  </button>
                  <button
                    type="button"
                    title="O‘chirish"
                    disabled={busy}
                    onClick={() => void handleDeleteWord(w)}
                    className={`${iconBtn} text-rose-600`}
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        </>
      )}
    </>
  );

  const renderTexts = () => (
    <>
      {TEXT_GROUPS.map((g) => (
        <div key={g.id} className={`space-y-3 ${panelCls}`}>
          <div>
            <h2 className="text-sm font-bold text-slate-900">{g.title}</h2>
            <p className="text-[11px] text-slate-500">{g.hint}</p>
          </div>
          {textItems
            .filter((t) => t.group === g.id)
            .map((t) => {
              const draft = textDrafts[t.key] ?? t.value;
              const changed = draft !== t.value;
              return (
                <div key={t.key} className="space-y-1.5 rounded-2xl border border-slate-100 bg-slate-50/80 p-3">
                  <div className="flex items-center justify-between gap-2">
                    <p className="text-xs font-bold text-slate-800">{t.label}</p>
                    {t.overridden && (
                      <span className="rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-bold text-amber-800">
                        o‘zgartirilgan
                      </span>
                    )}
                  </div>
                  {t.is_button ? (
                    <input
                      value={draft}
                      maxLength={t.max_len}
                      onChange={(e) => setTextDrafts({ ...textDrafts, [t.key]: e.target.value })}
                      className={inputCls}
                    />
                  ) : (
                    <textarea
                      rows={Math.min(14, Math.max(3, draft.split("\n").length + 1))}
                      value={draft}
                      maxLength={t.max_len}
                      onChange={(e) => setTextDrafts({ ...textDrafts, [t.key]: e.target.value })}
                      className="w-full rounded-xl border border-slate-200 p-3 text-xs leading-relaxed"
                    />
                  )}
                  {t.placeholders.length > 0 && (
                    <p className="text-[10px] text-slate-500">
                      O‘zgaruvchilar: {t.placeholders.map((p) => `{${p}}`).join(", ")}
                    </p>
                  )}
                  <div className="flex gap-2">
                    <button
                      type="button"
                      disabled={busy || !changed || !draft.trim()}
                      onClick={() => void handleSaveText(t)}
                      className="flex-1 rounded-xl bg-sky-600 py-2 text-xs font-bold text-white disabled:opacity-40"
                    >
                      Saqlash
                    </button>
                    {changed && (
                      <button
                        type="button"
                        onClick={() => setTextDrafts({ ...textDrafts, [t.key]: t.value })}
                        className="rounded-xl bg-slate-100 px-3 py-2 text-xs font-bold text-slate-600"
                      >
                        Bekor
                      </button>
                    )}
                    {t.overridden && (
                      <button
                        type="button"
                        title="Asl matnga qaytarish"
                        disabled={busy}
                        onClick={() => void handleResetText(t)}
                        className="inline-flex items-center gap-1 rounded-xl bg-slate-100 px-3 py-2 text-xs font-bold text-slate-600"
                      >
                        <RotateCcw className="h-3.5 w-3.5" />
                        Asli
                      </button>
                    )}
                  </div>
                </div>
              );
            })}
        </div>
      ))}
    </>
  );

  const renderUsers = (d: AdminOverview) => (
    <div className={`space-y-2 ${panelCls}`}>
      <h2 className="mb-2 text-sm font-bold">O‘quvchilar va VIP boshqaruvi</h2>
      {d.users.map((u) => (
        <div key={u.tg_id} className="flex items-center justify-between gap-2 rounded-2xl border border-slate-100 bg-slate-50/80 p-3">
          <div className="min-w-0">
            <p className="truncate text-xs font-bold">{u.first_name}</p>
            <p className="text-[11px] text-slate-500">
              ID: {u.tg_id} · {u.xp} XP
            </p>
          </div>
          {u.is_admin ? (
            <span className="inline-flex shrink-0 items-center gap-1 rounded-xl bg-violet-100 px-3 py-1.5 text-[11px] font-bold text-violet-700">
              👑 Admin (avtomatik VIP)
            </span>
          ) : (
            <button
              type="button"
              onClick={() => void handleToggleVip(u)}
              className={`inline-flex items-center gap-1 rounded-xl px-3 py-1.5 text-[11px] font-bold ${
                u.vip_unlocked ? "bg-amber-400 text-slate-950" : "bg-slate-200 text-slate-700"
              }`}
            >
              <CheckCircle2 className="h-3.5 w-3.5" />
              {u.vip_unlocked ? "VIP Ochiq" : "VIP Ochish"}
            </button>
          )}
        </div>
      ))}
    </div>
  );

  const renderStats = (d: AdminOverview) => (
    <div className="grid grid-cols-2 gap-3">
      {[
        { label: "O‘quvchilar", val: d.stats.tg_users },
        { label: "Savollar", val: d.stats.bot_questions },
        { label: "Idiom/Kartalar", val: d.stats.english_cards },
        { label: "Jami javoblar", val: d.stats.polls_answered },
      ].map((s) => (
        <div key={s.label} className={panelCls}>
          <p className="text-xs text-slate-500">{s.label}</p>
          <p className="mt-1 text-2xl font-extrabold text-slate-950">{s.val}</p>
        </div>
      ))}
    </div>
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-[#F4F7FF] via-white to-amber-50/60 pb-28 text-slate-900">
      <header className="sticky top-0 z-30 px-3 pt-3">
        <div className="mx-auto flex max-w-3xl items-center justify-between rounded-2xl border border-slate-200/80 bg-white/85 px-4 py-3 shadow-sm backdrop-blur-xl">
          <div className="flex items-center gap-2.5">
            <BrandLogo size={28} />
            <div>
              <h1 className="text-sm font-extrabold text-slate-950">Zulayho Admin Studio</h1>
              <p className="text-[11px] font-medium text-sky-600">O‘zgarishlar botda darhol ko‘rinadi</p>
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
          <div className="rounded-3xl bg-white p-8 text-center text-sm text-slate-500 shadow-sm">Yuklanmoqda...</div>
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
        ) : data ? (
          tab === "lessons" ? (
            renderLessons(data)
          ) : tab === "vocab" ? (
            renderVocab()
          ) : tab === "texts" ? (
            renderTexts()
          ) : tab === "users" ? (
            renderUsers(data)
          ) : (
            renderStats(data)
          )
        ) : null}
      </main>

      <nav className="fixed inset-x-0 bottom-3 z-40 px-3">
        <div className="mx-auto flex max-w-md gap-1 rounded-3xl border border-slate-200 bg-white/90 p-1.5 shadow-lg backdrop-blur-xl">
          {[
            { id: "lessons" as const, label: "Darslar", icon: BookOpen },
            { id: "vocab" as const, label: "Lug‘at", icon: Languages },
            { id: "texts" as const, label: "Matnlar", icon: MessageSquareText },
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
                className={`flex flex-1 flex-col items-center gap-0.5 rounded-2xl py-2 text-[10px] font-bold ${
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

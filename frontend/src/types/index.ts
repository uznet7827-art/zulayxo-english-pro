export type Language = "uz" | "en";
export type Theme = "dark" | "light";
export type FontScale = "sm" | "md" | "lg";

export interface User {
  id: number;
  username: string;
  full_name: string;
  role: "student" | "admin";
  target_level: string;
  telegram_handle: string;
  xp: number;
  streak_days: number;
  totp_enabled?: boolean;
}

export interface LoginResponse {
  requires_2fa?: boolean;
  challenge_token?: string;
  username?: string;
  access_token?: string;
  refresh_token?: string;
  user?: User;
}

export interface UserSessionItem {
  id: number;
  device_label: string;
  ip_address: string;
  created_at: string;
  last_used_at: string;
  expires_at: number;
  is_current: boolean;
}

export interface SecurityLogItem {
  id: number;
  event_type: string;
  ip_address: string;
  detail: string;
  created_at: string;
}

export interface UnitSummary {
  id: number;
  course_id: number;
  unit_number: number;
  title_uz: string;
  title_en: string;
  summary_uz: string;
  summary_en: string;
  grammar_title: string;
  word_count: number;
  question_count: number;
  completed: boolean;
  quiz_score: number;
  quiz_total: number;
}

export interface Course {
  id: number;
  slug: string;
  title_uz: string;
  title_en: string;
  subtitle_uz: string;
  subtitle_en: string;
  level: string;
  badge: string;
  accent_color: string;
  unit_count: number;
  word_count: number;
  completed_units: number;
  progress_percent: number;
  units: UnitSummary[];
}

export interface VocabularyWord {
  id: number;
  unit_id: number;
  word: string;
  ipa: string;
  part_of_speech: string;
  translation_uz: string;
  definition_en: string;
  example_en: string;
  example_uz: string;
  mastery: "new" | "learning" | "mastered";
}

export interface QuizQuestion {
  id: number;
  passage_title?: string;
  passage_text?: string;
  prompt: string;
  options: string[];
  correct_index?: number;
  explanation_uz?: string;
  explanation_en?: string;
  topic_tag: string;
}

export interface UnitDetail {
  id: number;
  course_id: number;
  unit_number: number;
  title_uz: string;
  title_en: string;
  summary_uz: string;
  summary_en: string;
  grammar_title: string;
  grammar_markdown: string;
  common_mistake_uz: string;
  course: {
    id: number;
    slug: string;
    title_uz: string;
    title_en: string;
    level: string;
  } | null;
  vocabulary: VocabularyWord[];
  questions: QuizQuestion[];
  progress: {
    completed: boolean;
    quiz_score: number;
    quiz_total: number;
  };
}

export interface MockExam {
  id: number;
  title_uz: string;
  title_en: string;
  description_uz: string;
  description_en: string;
  level: string;
  duration_minutes: number;
  exam_type: string;
  is_featured: number;
  question_count: number;
  questions?: QuizQuestion[];
}

export interface ReviewItem {
  question_id: number;
  prompt: string;
  options: string[];
  selected_index: number | null;
  correct_index: number;
  is_correct: boolean;
  explanation_uz: string;
  explanation_en: string;
  topic_tag: string;
}

export interface MockSubmitResponse {
  attempt_id: number | null;
  mock_id: number;
  mock_title_uz: string;
  mock_title_en: string;
  score: number;
  total: number;
  percentage: number;
  estimated_band: string;
  duration_seconds: number;
  xp_earned: number;
  saved: boolean;
  review: ReviewItem[];
}

export interface AttemptHistoryItem {
  id: number;
  mock_id: number;
  title_uz: string;
  title_en: string;
  level: string;
  score: number;
  total: number;
  percentage: number;
  estimated_band: string;
  duration_seconds: number;
  created_at: string;
}

export interface SearchResults {
  courses: Array<{ id: number; title_uz: string; title_en: string; level: string }>;
  units: Array<{ id: number; course_id: number; unit_number: number; title_uz: string; title_en: string; grammar_title?: string }>;
  vocabulary: Array<{ id: number; unit_id: number; word: string; ipa: string; translation_uz: string; part_of_speech: string }>;
  mocks: Array<{ id: number; title_uz: string; title_en: string; level: string; duration_minutes: number }>;
}

export interface DictionaryEntry {
  word: string;
  phonetic: string;
  audio_url: string;
  source: string;
  meanings: Array<{
    part_of_speech: string;
    synonyms: string[];
    definitions: Array<{
      definition: string;
      example: string;
    }>;
  }>;
}

export interface AdminStats {
  counts: {
    users: number;
    courses: number;
    units: number;
    vocabulary: number;
    questions: number;
    attempts: number;
    avg_score_percent: number;
  };
  recent_attempts: Array<{
    id: number;
    full_name: string;
    username: string;
    title_uz: string;
    score: number;
    total: number;
    percentage: number;
    estimated_band: string;
    created_at: string;
  }>;
}

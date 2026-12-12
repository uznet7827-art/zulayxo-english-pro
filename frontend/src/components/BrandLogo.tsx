import React from "react";

export const BrandLogo: React.FC<{ size?: number }> = ({ size = 30 }) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 36 36"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    className="shrink-0"
  >
    <rect width="36" height="36" rx="10" className="fill-slate-900 dark:fill-white" />
    <path
      d="M11 25V11H14.4V22.1H25V25H11Z"
      className="fill-white dark:fill-slate-950"
    />
    <circle cx="23.5" cy="12.5" r="2.5" className="fill-amber-400 dark:fill-amber-500" />
  </svg>
);

export const COURSE_IMAGES: Record<string, string> = {
  blue: "/images/course-grammar.jpg",
  emerald: "/images/course-vocab.jpg",
  violet: "/images/course-reading.jpg",
};

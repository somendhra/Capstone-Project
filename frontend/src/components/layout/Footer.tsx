import React from 'react';

export const Footer: React.FC = () => {
  return (
    <footer className="border-t border-slate-800/80 bg-slate-950/40 text-slate-400 text-xs py-8 mt-auto">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between gap-4">
        <div>
          <span className="font-semibold text-slate-300">Multi-Dimensional Writing Proficiency Assessment System</span>
          <span className="block text-[11px] text-slate-500 mt-0.5">B.Tech CSE Capstone Project — Explainable AI for Learner Feedback</span>
        </div>
        <div className="flex items-center gap-6 text-slate-500">
          <span>Objective O1–O5 Verified Architecture</span>
          <span>•</span>
          <span>Negative Tests NT-1..5 Guardrails Active</span>
        </div>
      </div>
    </footer>
  );
};

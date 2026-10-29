import React from 'react';
import { Assessment } from '../../types';
import { PrototypeLabel } from '../common/PrototypeLabel';

interface WritingProfileHeaderProps {
  assessment: Assessment;
}

export const WritingProfileHeader: React.FC<WritingProfileHeaderProps> = ({ assessment }) => {
  return (
    <div className="glass-panel rounded-2xl p-6 sm:p-8 border border-slate-800 relative overflow-hidden mb-8">
      <div className="absolute top-0 right-0 -mt-8 -mr-8 w-48 h-48 bg-indigo-500/10 rounded-full blur-3xl pointer-events-none" />
      <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div>
          <div className="flex items-center gap-3 mb-2 flex-wrap">
            <h2 className="text-2xl sm:text-3xl font-bold text-slate-100 tracking-tight">
              Learner Writing Profile
            </h2>
            {assessment.is_prototype && <PrototypeLabel />}
          </div>
          <p className="text-sm text-slate-400 max-w-2xl">
            Assessment completed across verified multidimensional writing traits. Below is your actionable breakdown answering what you do well, what needs improvement, and concrete steps to take next.
          </p>
        </div>

        <div className="flex items-center gap-4 bg-slate-900/80 px-4 py-3 rounded-xl border border-slate-800 shrink-0">
          <div className="text-center">
            <span className="text-[10px] text-slate-400 uppercase tracking-wider block font-semibold">Dimensions</span>
            <span className="text-lg font-bold text-slate-100">{assessment.dimension_scores.length}</span>
          </div>
          <div className="w-px h-8 bg-slate-800" />
          <div className="text-center">
            <span className="text-[10px] text-slate-400 uppercase tracking-wider block font-semibold">Latency</span>
            <span className="text-lg font-bold text-teal-400 font-mono">
              {assessment.latency_ms ? `${(assessment.latency_ms / 1000).toFixed(1)}s` : '—'}
            </span>
          </div>
          <div className="w-px h-8 bg-slate-800" />
          <div className="text-center">
            <span className="text-[10px] text-slate-400 uppercase tracking-wider block font-semibold">Status</span>
            <span className="text-xs font-bold text-emerald-400 uppercase tracking-wider block mt-1">
              {assessment.status}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

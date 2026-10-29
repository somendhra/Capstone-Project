import React from 'react';
import { FeedbackItem } from '../../types';

interface ImprovementsListProps {
  improvements: FeedbackItem[];
}

export const ImprovementsList: React.FC<ImprovementsListProps> = ({ improvements }) => {
  if (!improvements || improvements.length === 0) {
    return (
      <div className="glass-card rounded-xl p-6 border border-slate-800 text-center text-slate-400 text-sm">
        Outstanding performance! All evaluated dimensions meet high proficiency thresholds.
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {improvements.map((item) => (
        <div
          key={item.id}
          className="glass-card rounded-xl p-5 border border-amber-500/20 bg-amber-950/10 hover:border-amber-500/40 transition-all"
        >
          <div className="flex items-start gap-3.5">
            <div className="w-8 h-8 rounded-lg bg-amber-500/20 text-amber-400 flex items-center justify-center shrink-0 mt-0.5 font-bold text-sm">
              !
            </div>
            <div className="space-y-2 flex-1">
              <div className="flex items-center justify-between gap-2">
                <h4 className="text-sm font-bold text-amber-200">{item.issue}</h4>
                <span className="text-[10px] uppercase font-bold tracking-wider px-2 py-0.5 rounded bg-amber-500/10 text-amber-400 border border-amber-500/20">
                  {item.dimension_name}
                </span>
              </div>
              <div>
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">Why this matters:</span>
                <p className="text-xs text-slate-300 leading-relaxed mt-0.5">{item.explanation}</p>
              </div>
              <div className="pt-2 border-t border-amber-500/10">
                <span className="text-[11px] font-semibold text-amber-400 uppercase tracking-wider block">How to improve:</span>
                <p className="text-xs text-slate-200 font-medium leading-relaxed mt-0.5">{item.recommendation}</p>
              </div>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

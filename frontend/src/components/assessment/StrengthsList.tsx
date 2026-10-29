import React from 'react';
import { FeedbackItem } from '../../types';

interface StrengthsListProps {
  strengths: FeedbackItem[];
}

export const StrengthsList: React.FC<StrengthsListProps> = ({ strengths }) => {
  if (!strengths || strengths.length === 0) {
    return (
      <div className="glass-card rounded-xl p-6 border border-slate-800 text-center text-slate-400 text-sm">
        No specific strengths highlighted for this submission. Review the improvement recommendations to build your proficiency.
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {strengths.map((item) => (
        <div
          key={item.id}
          className="glass-card rounded-xl p-5 border border-emerald-500/20 bg-emerald-950/10 hover:border-emerald-500/40 transition-all"
        >
          <div className="flex items-start gap-3.5">
            <div className="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center shrink-0 mt-0.5">
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <div className="space-y-1 flex-1">
              <div className="flex items-center justify-between gap-2">
                <h4 className="text-sm font-bold text-emerald-300">{item.issue}</h4>
                <span className="text-[10px] uppercase font-bold tracking-wider px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                  {item.dimension_name}
                </span>
              </div>
              <p className="text-xs text-slate-300 leading-relaxed">{item.explanation}</p>
              <p className="text-xs text-slate-400 italic pt-1 border-t border-emerald-500/10">
                <strong className="text-emerald-400 font-semibold not-italic">Encouragement: </strong>
                {item.recommendation}
              </p>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

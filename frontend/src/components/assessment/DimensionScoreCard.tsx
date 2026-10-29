import React from 'react';
import { DimensionScore } from '../../types';

interface DimensionScoreCardProps {
  score: DimensionScore;
}

export const DimensionScoreCard: React.FC<DimensionScoreCardProps> = ({ score }) => {
  const percentage = Math.round(score.normalized_score * 100);

  // Determine color based on normalized score
  let badgeColor = 'bg-rose-500/10 text-rose-400 border-rose-500/30';
  let progressColor = 'from-rose-500 to-amber-500';

  if (score.normalized_score >= 0.7) {
    badgeColor = 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30';
    progressColor = 'from-teal-500 to-emerald-400';
  } else if (score.normalized_score >= 0.4) {
    badgeColor = 'bg-indigo-500/10 text-indigo-300 border-indigo-500/30';
    progressColor = 'from-indigo-500 to-teal-400';
  }

  const capitalizedDim = score.dimension_name.charAt(0).toUpperCase() + score.dimension_name.slice(1);

  return (
    <div className="glass-card rounded-xl p-5 border border-slate-800 flex flex-col justify-between">
      <div>
        <div className="flex items-start justify-between gap-2 mb-3">
          <div>
            <h4 className="text-sm font-bold text-slate-100 uppercase tracking-wider">{capitalizedDim}</h4>
            <span className="text-[11px] text-slate-400">Score Range: {score.min_score} – {score.max_score}</span>
          </div>
          <div className={`px-2.5 py-1 rounded-lg text-xs font-bold border ${badgeColor}`}>
            {score.predicted_score.toFixed(1)} / {score.max_score.toFixed(1)}
          </div>
        </div>

        {/* Progress bar */}
        <div className="w-full bg-slate-900 rounded-full h-2.5 overflow-hidden p-0.5 border border-slate-800 mb-4">
          <div
            className={`h-full rounded-full bg-gradient-to-r ${progressColor} transition-all duration-1000 ease-out`}
            style={{ width: `${percentage}%` }}
          />
        </div>
      </div>

      <div className="pt-3 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-slate-400">
        <span>Proficiency: <strong className="text-slate-200">{percentage}%</strong></span>
        {score.confidence !== null && (
          <span>Confidence: <strong className="text-slate-300">{(score.confidence * 100).toFixed(0)}%</strong></span>
        )}
      </div>

      {score.validation_notes && (
        <div className="mt-2 text-[10px] text-amber-400/90 bg-amber-500/10 p-1.5 rounded border border-amber-500/20">
          ⚠️ {score.validation_notes}
        </div>
      )}
    </div>
  );
};

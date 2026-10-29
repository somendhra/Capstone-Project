import React from 'react';
import { FeedbackItem } from '../../types';

interface ActionPlanProps {
  items: FeedbackItem[];
}

export const ActionPlan: React.FC<ActionPlanProps> = ({ items }) => {
  // Extract prioritized action recommendations
  const actionItems = items
    .filter((i) => i.category === 'improvement' || i.category === 'action')
    .sort((a, b) => a.priority - b.priority);

  if (actionItems.length === 0) {
    return (
      <div className="glass-card rounded-xl p-6 border border-slate-800 text-center text-slate-400 text-sm">
        No immediate remedial actions required. Continue writing regularly to maintain your proficiency.
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {actionItems.map((item, index) => (
        <div
          key={item.id || index}
          className="glass-card rounded-xl p-4 border border-indigo-500/20 flex items-start gap-4 hover:border-indigo-500/40 transition-all"
        >
          <div className="w-7 h-7 rounded-full bg-indigo-600/30 border border-indigo-500/40 text-indigo-300 font-bold text-xs flex items-center justify-center shrink-0 mt-0.5">
            {index + 1}
          </div>
          <div className="flex-1 space-y-1">
            <div className="flex items-center justify-between">
              <span className="text-xs font-bold text-slate-200">
                Focus on {item.dimension_name.toUpperCase()}
              </span>
              <span className="text-[10px] text-indigo-400 font-mono">Priority {item.priority + 1}</span>
            </div>
            <p className="text-xs text-slate-300 leading-relaxed font-normal">
              {item.recommendation}
            </p>
          </div>
        </div>
      ))}
    </div>
  );
};

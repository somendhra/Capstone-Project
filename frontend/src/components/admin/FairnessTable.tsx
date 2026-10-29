import React from 'react';
import { GroupFairness } from '../../types';

interface FairnessTableProps {
  groups: GroupFairness[];
}

export const FairnessTable: React.FC<FairnessTableProps> = ({ groups }) => {
  if (!groups || groups.length === 0) {
    return (
      <div className="glass-card rounded-xl p-8 border border-slate-800 text-center">
        <div className="text-amber-400 font-semibold text-sm mb-1">DATASET STATUS: NOT PROVIDED / NOT YET MEASURED</div>
        <p className="text-xs text-slate-400">
          Fairness analysis across first-language groups (O3) will be computed once the verified dataset and model training are completed.
        </p>
      </div>
    );
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-left text-xs text-slate-300">
        <thead className="bg-slate-900/80 text-[11px] uppercase tracking-wider text-slate-400 border-b border-slate-800">
          <tr>
            <th className="py-3 px-4">Dimension</th>
            <th className="py-3 px-4">L1 Language Group</th>
            <th className="py-3 px-4 text-right">Sample Count (n)</th>
            <th className="py-3 px-4 text-right">Group MAE</th>
            <th className="py-3 px-4 text-right">Group RMSE</th>
            <th className="py-3 px-4 text-right">95% CI</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-800">
          {groups.map((g, i) => (
            <tr key={`${g.dimension_name}-${g.group_value}-${i}`} className="hover:bg-slate-900/40">
              <td className="py-3 px-4 font-semibold text-slate-100">{g.dimension_name}</td>
              <td className="py-3 px-4">
                <span className="px-2 py-0.5 rounded bg-slate-800 text-indigo-300 border border-slate-700">
                  {g.group_value}
                </span>
              </td>
              <td className="py-3 px-4 text-right font-mono">{g.sample_count}</td>
              <td className="py-3 px-4 text-right font-mono text-teal-300">{g.mae.toFixed(3)}</td>
              <td className="py-3 px-4 text-right font-mono text-slate-300">{g.rmse.toFixed(3)}</td>
              <td className="py-3 px-4 text-right font-mono text-slate-400">
                {g.ci_lower !== null && g.ci_upper !== null
                  ? `[${g.ci_lower.toFixed(2)}, ${g.ci_upper.toFixed(2)}]`
                  : '—'}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

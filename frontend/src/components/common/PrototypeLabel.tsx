import React from 'react';

interface PrototypeLabelProps {
  className?: string;
}

export const PrototypeLabel: React.FC<PrototypeLabelProps> = ({ className = '' }) => {
  return (
    <div
      className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-semibold bg-amber-500/10 text-amber-400 border border-amber-500/30 ${className}`}
      title="This score was generated using prototype heuristics for workflow demonstration. A trained model will replace this once the dataset is verified."
    >
      <span className="w-1.5 h-1.5 rounded-full bg-amber-400 animate-ping" />
      <span>PROTOTYPE HEURISTIC RESULT</span>
    </div>
  );
};

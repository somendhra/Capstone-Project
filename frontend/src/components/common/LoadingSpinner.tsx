import React from 'react';

interface LoadingSpinnerProps {
  size?: 'sm' | 'md' | 'lg';
  label?: string;
}

export const LoadingSpinner: React.FC<LoadingSpinnerProps> = ({ size = 'md', label }) => {
  const sizeMap = {
    sm: 'w-4 h-4',
    md: 'w-8 h-8',
    lg: 'w-12 h-12',
  };

  return (
    <div className="flex flex-col items-center justify-center p-8 gap-3">
      <div className={`${sizeMap[size]} border-2 border-indigo-500/20 border-t-indigo-500 rounded-full animate-spin`} />
      {label && <p className="text-xs text-slate-400 animate-pulse">{label}</p>}
    </div>
  );
};

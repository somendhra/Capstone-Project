import React, { useState, useEffect } from 'react';

export const AnalyzingLoader: React.FC = () => {
  const [stage, setStage] = useState(0);

  const stages = [
    { label: 'Cleaning & Normalizing Essay Text', desc: 'Validating character encodings and paragraph structure' },
    { label: 'Multi-Dimensional Trait Encoding', desc: 'Analyzing semantic coherence, vocabulary, and syntactic patterns' },
    { label: 'Per-Dimension Score Validation', desc: 'Executing range checks & NT-3 collapse detection guardrails' },
    { label: 'First-Language Disparity Checking', desc: 'Evaluating O3 fairness parameters and calibration envelopes' },
    { label: 'Synthesizing Actionable Feedback', desc: 'Formulating strengths, root causes, and revision action plan' },
  ];

  useEffect(() => {
    const timer = setInterval(() => {
      setStage((prev) => (prev < stages.length - 1 ? prev + 1 : prev));
    }, 700);
    return () => clearInterval(timer);
  }, [stages.length]);

  return (
    <div className="glass-panel rounded-2xl p-8 sm:p-12 border border-slate-800 max-w-xl mx-auto my-12 text-center">
      <div className="relative w-20 h-20 mx-auto mb-8">
        <div className="absolute inset-0 rounded-full border-4 border-indigo-500/20 border-t-indigo-500 animate-spin" />
        <div className="absolute inset-2 rounded-full border-4 border-teal-400/20 border-b-teal-400 animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }} />
        <div className="absolute inset-0 flex items-center justify-center">
          <svg className="w-8 h-8 text-indigo-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
          </svg>
        </div>
      </div>

      <h3 className="text-xl font-bold text-slate-100 mb-2">Analyzing Essay Dimensions</h3>
      <p className="text-xs text-slate-400 mb-8 max-w-md mx-auto">
        Evaluating your submission across verified writing proficiency traits. Please wait while the multidimensional pipeline completes.
      </p>

      <div className="space-y-3 text-left">
        {stages.map((st, i) => {
          const isDone = i < stage;
          const isCurrent = i === stage;

          return (
            <div
              key={st.label}
              className={`flex items-center gap-3.5 p-3 rounded-lg border transition-all duration-300 ${
                isCurrent
                  ? 'bg-indigo-600/10 border-indigo-500/40 text-slate-200 shadow-sm'
                  : isDone
                  ? 'bg-slate-900/50 border-slate-800 text-slate-400'
                  : 'opacity-40 border-transparent text-slate-600'
              }`}
            >
              <div className="w-5 h-5 rounded-full flex items-center justify-center shrink-0">
                {isDone ? (
                  <svg className="w-4 h-4 text-teal-400" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                ) : isCurrent ? (
                  <div className="w-2.5 h-2.5 rounded-full bg-indigo-500 animate-ping" />
                ) : (
                  <div className="w-1.5 h-1.5 rounded-full bg-slate-700" />
                )}
              </div>
              <div className="flex-1">
                <div className={`text-xs font-semibold ${isCurrent ? 'text-indigo-300' : isDone ? 'text-slate-300' : 'text-slate-500'}`}>
                  {st.label}
                </div>
                <div className="text-[10px] text-slate-400">{st.desc}</div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

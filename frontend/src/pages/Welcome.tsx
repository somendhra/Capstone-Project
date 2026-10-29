import React from 'react';
import { Link } from 'react-router-dom';
import { Button } from '../components/common/Button';
import { useAuth } from '../hooks/useAuth';

export const Welcome: React.FC = () => {
  const { isAuthenticated } = useAuth();

  return (
    <div className="space-y-16 py-6">
      {/* Hero Section */}
      <div className="text-center max-w-3xl mx-auto space-y-6">
        <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
          <span className="w-2 h-2 rounded-full bg-teal-400" />
          <span>B.Tech CSE Capstone Project • Explainable Multi-Trait AI</span>
        </div>

        <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight text-slate-100 leading-tight">
          Beyond Holistic Scores: <br />
          <span className="text-gradient-indigo">Multi-Dimensional Writing Feedback</span>
        </h1>

        <p className="text-base sm:text-lg text-slate-400 leading-relaxed max-w-2xl mx-auto">
          Single numeric scores tell you where you stand, but not how to improve.
          Our system analyzes your essay across distinct, verified writing dimensions and provides specific, non-judgmental, actionable guidance.
        </p>

        <div className="flex items-center justify-center gap-4 pt-4 flex-wrap">
          {isAuthenticated ? (
            <Link to="/submit">
              <Button size="lg" className="min-w-[180px]">
                Submit an Essay
              </Button>
            </Link>
          ) : (
            <>
              <Link to="/submit">
                <Button size="lg" className="min-w-[180px]">
                  Start Assessment
                </Button>
              </Link>
              <Link to="/login">
                <Button variant="secondary" size="lg">
                  Sign In
                </Button>
              </Link>
            </>
          )}
        </div>
      </div>

      {/* The 4 Learner Questions */}
      <div className="glass-panel rounded-2xl p-8 sm:p-10 border border-slate-800">
        <div className="text-center max-w-xl mx-auto mb-10">
          <h2 className="text-xl sm:text-2xl font-bold text-slate-100">Designed Specifically for Learner Progress</h2>
          <p className="text-xs sm:text-sm text-slate-400 mt-2">
            Every evaluation answers four critical questions to turn assessment into concrete skill development.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="glass-card rounded-xl p-6 border border-slate-800 space-y-3">
            <div className="w-10 h-10 rounded-xl bg-emerald-500/20 text-emerald-400 font-bold flex items-center justify-center text-sm">
              1
            </div>
            <h3 className="text-base font-bold text-slate-100">What am I doing well?</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Identify your genuine writing strengths across coherence, vocabulary, and grammar with evidence-based positive reinforcement.
            </p>
          </div>

          <div className="glass-card rounded-xl p-6 border border-slate-800 space-y-3">
            <div className="w-10 h-10 rounded-xl bg-amber-500/20 text-amber-400 font-bold flex items-center justify-center text-sm">
              2
            </div>
            <h3 className="text-base font-bold text-slate-100">What needs improvement?</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Pinpoint precise dimensional deficits without relying on vague holistic labels like &quot;weak essay&quot;.
            </p>
          </div>

          <div className="glass-card rounded-xl p-6 border border-slate-800 space-y-3">
            <div className="w-10 h-10 rounded-xl bg-indigo-500/20 text-indigo-400 font-bold flex items-center justify-center text-sm">
              3
            </div>
            <h3 className="text-base font-bold text-slate-100">Why?</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Understand the communicative impact of recurring errors and structural disconnects with clear, academic explanations.
            </p>
          </div>

          <div className="glass-card rounded-xl p-6 border border-slate-800 space-y-3">
            <div className="w-10 h-10 rounded-xl bg-teal-500/20 text-teal-400 font-bold flex items-center justify-center text-sm">
              4
            </div>
            <h3 className="text-base font-bold text-slate-100">What should I do next?</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              Follow a prioritized, step-by-step action plan with practical revision techniques to draft your next revision.
            </p>
          </div>
        </div>
      </div>

      {/* Primary Learner Workflow Diagram */}
      <div className="space-y-6">
        <h3 className="text-lg font-bold text-center text-slate-200 uppercase tracking-wider text-xs">
          Engineered Learner Workflow
        </h3>
        <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-2 text-center text-[11px] font-semibold">
          {['WELCOME', 'SUBMIT ESSAY', 'ANALYZING', 'WRITING PROFILE', 'STRENGTHS', 'AREAS TO IMPROVE', 'ACTION PLAN'].map((step, idx) => (
            <div key={step} className="glass-card p-3 rounded-xl border border-slate-800 flex flex-col items-center justify-center gap-1">
              <span className="text-[9px] text-indigo-400 font-mono">STEP 0{idx + 1}</span>
              <span className="text-slate-200">{step}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

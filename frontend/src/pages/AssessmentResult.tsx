import React, { useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useAssessment } from '../hooks/useAssessment';
import { WritingProfileHeader } from '../components/assessment/WritingProfileHeader';
import { DimensionScoreCard } from '../components/assessment/DimensionScoreCard';
import { DimensionRadar } from '../components/assessment/DimensionRadar';
import { StrengthsList } from '../components/assessment/StrengthsList';
import { ImprovementsList } from '../components/assessment/ImprovementsList';
import { ActionPlan } from '../components/assessment/ActionPlan';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { LoadingSpinner } from '../components/common/LoadingSpinner';

export const AssessmentResult: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const { assessment, loading, error, loadAssessment } = useAssessment();

  useEffect(() => {
    if (id) {
      loadAssessment(id);
    }
  }, [id, loadAssessment]);

  if (loading || !assessment) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Loading multidimensional writing profile..." />
      </div>
    );
  }

  if (error) {
    return (
      <div className="max-w-2xl mx-auto my-12 p-8 glass-card rounded-2xl text-center space-y-4">
        <h3 className="text-lg font-bold text-rose-400">Failed to load assessment</h3>
        <p className="text-xs text-slate-400">{error}</p>
        <Link to="/submit">
          <Button variant="secondary">Submit New Essay</Button>
        </Link>
      </div>
    );
  }

  // Filter feedback items by category
  const strengths = assessment.feedback_items.filter((f) => f.category === 'strength');
  const improvements = assessment.feedback_items.filter((f) => f.category === 'improvement');

  const handlePrint = () => {
    window.print();
  };

  return (
    <div className="space-y-10 print:bg-white print:text-black">
      {/* Action header */}
      <div className="flex items-center justify-between no-print">
        <Link to="/history" className="text-xs text-slate-400 hover:text-slate-200 flex items-center gap-1">
          ← Back to History
        </Link>
        <div className="flex items-center gap-3">
          <Button variant="secondary" size="sm" onClick={handlePrint}>
            <span className="flex items-center gap-1.5">
              <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z" />
              </svg>
              Print / Save PDF Report
            </span>
          </Button>
          <Link to="/submit">
            <Button size="sm">Submit Another Essay</Button>
          </Link>
        </div>
      </div>

      {/* Profile Header */}
      <WritingProfileHeader assessment={assessment} />

      {/* Multidimensional Score Breakdown */}
      <div className="space-y-4">
        <h3 className="text-lg font-bold text-slate-100 flex items-center gap-2">
          <span className="w-2 h-2 rounded-full bg-indigo-500" />
          Multi-Dimensional Trait Breakdown
        </h3>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 items-start">
          <div className="lg:col-span-1 glass-card rounded-xl p-5 border border-slate-800 flex flex-col items-center justify-center">
            <span className="text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">Trait Balance Radar</span>
            <DimensionRadar scores={assessment.dimension_scores} />
            <p className="text-[11px] text-slate-400 text-center mt-2">
              Visual symmetry indicates balanced proficiency across all verified writing traits.
            </p>
          </div>

          <div className="lg:col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-4">
            {assessment.dimension_scores.map((score) => (
              <DimensionScoreCard key={score.id} score={score} />
            ))}
          </div>
        </div>
      </div>

      {/* Feedback Sections: 4 Core Learner Questions */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 pt-4">
        {/* Section 1: Strengths */}
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-bold text-slate-100 flex items-center gap-2">
              <span className="w-2.5 h-2.5 rounded-full bg-emerald-400" />
              1. What am I doing well?
            </h3>
            <span className="text-xs text-emerald-400 font-semibold">{strengths.length} Identified</span>
          </div>
          <StrengthsList strengths={strengths} />
        </div>

        {/* Section 2: Improvements & Explanations */}
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-bold text-slate-100 flex items-center gap-2">
              <span className="w-2.5 h-2.5 rounded-full bg-amber-400" />
              2 & 3. What needs improvement & Why?
            </h3>
            <span className="text-xs text-amber-400 font-semibold">{improvements.length} Identified</span>
          </div>
          <ImprovementsList improvements={improvements} />
        </div>
      </div>

      {/* Section 4: Action Plan */}
      <Card
        title="4. What should I do next? (Prioritized Action Plan)"
        subtitle="Follow these step-by-step recommendations when drafting your revision"
        className="border-indigo-500/30"
      >
        <ActionPlan items={assessment.feedback_items} />
      </Card>
    </div>
  );
};

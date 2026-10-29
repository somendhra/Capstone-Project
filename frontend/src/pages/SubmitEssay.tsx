import React from 'react';
import { useNavigate } from 'react-router-dom';
import { EssayInput } from '../components/essay/EssayInput';
import { AnalyzingLoader } from '../components/assessment/AnalyzingLoader';
import { useAssessment } from '../hooks/useAssessment';
import { Card } from '../components/common/Card';

export const SubmitEssay: React.FC = () => {
  const { loading, error, submitAndAssess } = useAssessment();
  const navigate = useNavigate();

  const handleEssaySubmit = async (title: string, content: string) => {
    try {
      const result = await submitAndAssess(title, content);
      // Once assessment is generated, navigate to the result page
      navigate(`/assessment/${result.id}`);
    } catch {
      // Error is caught in hook state
    }
  };

  if (loading) {
    return <AnalyzingLoader />;
  }

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      <div className="space-y-2">
        <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">Submit Essay for Assessment</h1>
        <p className="text-sm text-slate-400">
          Enter your essay below to receive immediate, multidimensional feedback across coherence, vocabulary, grammar, and argumentation traits.
        </p>
      </div>

      {error && (
        <div className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 text-sm text-rose-400 flex items-start gap-3">
          <span className="font-bold">Error:</span>
          <span>{error}</span>
        </div>
      )}

      <Card className="p-6 sm:p-8">
        <EssayInput onSubmit={handleEssaySubmit} isLoading={loading} />
      </Card>
    </div>
  );
};

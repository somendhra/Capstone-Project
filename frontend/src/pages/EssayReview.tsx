import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { essayService } from '../services/essays';
import { assessmentService } from '../services/assessments';
import { Essay, Assessment } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { LoadingSpinner } from '../components/common/LoadingSpinner';
import { DimensionScoreCard } from '../components/assessment/DimensionScoreCard';
import { PrototypeLabel } from '../components/common/PrototypeLabel';

export const EssayReview: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [essay, setEssay] = useState<Essay | null>(null);
  const [assessments, setAssessments] = useState<Assessment[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      if (!id) return;
      try {
        const essayData = await essayService.reviewEssay(id);
        setEssay(essayData);
        const assessData = await assessmentService.getEssayAssessments(id);
        setAssessments(assessData);
      } catch (err) {
        console.error('Failed to load essay review', err);
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [id]);

  if (loading || !essay) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Loading essay review details..." />
      </div>
    );
  }

  const latestAssessment = assessments[0];

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div className="flex items-center justify-between">
        <Link to="/teacher" className="text-xs text-slate-400 hover:text-slate-200">
          ← Back to Teacher Queue
        </Link>
        {latestAssessment?.is_prototype && <PrototypeLabel />}
      </div>

      <div className="space-y-2">
        <h1 className="text-2xl sm:text-3xl font-bold text-slate-100">
          {essay.title || 'Untitled Student Essay'}
        </h1>
        <div className="flex items-center gap-4 text-xs text-slate-400">
          <span>Student User ID: <code className="text-slate-300 font-mono">{essay.user_id.slice(0, 8)}</code></span>
          <span>•</span>
          <span>{essay.word_count} words</span>
          <span>•</span>
          <span>Submitted: {new Date(essay.created_at).toLocaleString()}</span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Essay Text Column */}
        <div className="lg:col-span-2 space-y-4">
          <Card title="Submitted Essay Text" subtitle="Full text representation as evaluated">
            <div className="bg-slate-900/90 rounded-xl p-5 border border-slate-800 text-sm leading-relaxed text-slate-200 whitespace-pre-wrap font-serif max-h-[600px] overflow-y-auto">
              {essay.content}
            </div>
          </Card>
        </div>

        {/* Assessment Column */}
        <div className="space-y-4">
          <Card title="Automated Multi-Trait Evaluation" subtitle="Predicted traits across verified dimensions">
            {latestAssessment ? (
              <div className="space-y-4">
                <div className="space-y-3">
                  {latestAssessment.dimension_scores.map((score) => (
                    <DimensionScoreCard key={score.id} score={score} />
                  ))}
                </div>

                <div className="pt-4 border-t border-slate-800">
                  <Link to={`/assessment/${latestAssessment.id}`}>
                    <Button variant="outline" size="sm" className="w-full">
                      View Full Learner Report →
                    </Button>
                  </Link>
                </div>
              </div>
            ) : (
              <div className="py-8 text-center text-xs text-slate-400">
                No automated assessment records found for this essay.
              </div>
            )}
          </Card>
        </div>
      </div>
    </div>
  );
};

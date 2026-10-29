import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { assessmentService } from '../services/assessments';
import { Assessment } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { LoadingSpinner } from '../components/common/LoadingSpinner';
import { PrototypeLabel } from '../components/common/PrototypeLabel';

export const AssessmentHistory: React.FC = () => {
  const [assessments, setAssessments] = useState<Assessment[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchHistory = async () => {
      try {
        const data = await assessmentService.listMyAssessments();
        setAssessments(data);
      } catch (err) {
        console.error('Failed to load history', err);
      } finally {
        setLoading(false);
      }
    };
    fetchHistory();
  }, []);

  if (loading) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Loading assessment history..." />
      </div>
    );
  }

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">Assessment History</h1>
          <p className="text-sm text-slate-400 mt-1">Review your past submissions and track your multidimensional progress.</p>
        </div>
        <Link to="/submit">
          <Button size="sm">New Assessment</Button>
        </Link>
      </div>

      {assessments.length === 0 ? (
        <Card className="text-center py-16">
          <div className="w-12 h-12 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center mx-auto mb-4">
            <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
          </div>
          <h3 className="text-base font-bold text-slate-200">No assessments found</h3>
          <p className="text-xs text-slate-400 mt-1 mb-6 max-w-sm mx-auto">
            You haven&apos;t submitted any essays yet. Submit your first essay to see your writing profile.
          </p>
          <Link to="/submit">
            <Button>Submit Essay</Button>
          </Link>
        </Card>
      ) : (
        <div className="space-y-4">
          {assessments.map((a) => (
            <div
              key={a.id}
              className="glass-card rounded-xl p-5 border border-slate-800 hover:border-slate-700 flex flex-col sm:flex-row sm:items-center justify-between gap-4 transition-all"
            >
              <div className="space-y-1.5">
                <div className="flex items-center gap-3">
                  <span className="text-sm font-bold text-slate-100">Assessment #{a.id.slice(0, 8)}</span>
                  {a.is_prototype && <PrototypeLabel />}
                  <span className="px-2 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                    {a.status}
                  </span>
                </div>
                <div className="flex items-center gap-4 text-xs text-slate-400">
                  <span>Submitted: {new Date(a.created_at).toLocaleDateString()}</span>
                  <span>•</span>
                  <span>{a.dimension_scores.length} Evaluated Traits</span>
                  {a.latency_ms && (
                    <>
                      <span>•</span>
                      <span className="font-mono text-teal-400">{(a.latency_ms / 1000).toFixed(1)}s latency</span>
                    </>
                  )}
                </div>
              </div>

              <Link to={`/assessment/${a.id}`}>
                <Button variant="secondary" size="sm" className="w-full sm:w-auto">
                  View Writing Profile →
                </Button>
              </Link>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { essayService } from '../services/essays';
import { EssayListItem } from '../types';
import { Button } from '../components/common/Button';
import { LoadingSpinner } from '../components/common/LoadingSpinner';

export const TeacherDashboard: React.FC = () => {
  const [essays, setEssays] = useState<EssayListItem[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchEssays = async () => {
      try {
        const data = await essayService.listAllForReview();
        setEssays(data);
      } catch (err) {
        console.error('Failed to load essays for review', err);
      } finally {
        setLoading(false);
      }
    };
    fetchEssays();
  }, []);

  if (loading) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Loading teacher review queue..." />
      </div>
    );
  }

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div>
        <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 mb-2">
          <span>Teacher / Evaluator Portal</span>
        </div>
        <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">Essay Evaluation Queue</h1>
        <p className="text-sm text-slate-400 mt-1">Review student submissions, inspect dimension-specific scoring, and compare predictions.</p>
      </div>

      <div className="glass-card rounded-xl border border-slate-800 overflow-hidden">
        <div className="p-4 border-b border-slate-800 bg-slate-900/60 flex items-center justify-between">
          <span className="text-xs font-bold text-slate-300 uppercase tracking-wider">Submitted Student Essays ({essays.length})</span>
        </div>

        {essays.length === 0 ? (
          <div className="p-12 text-center text-xs text-slate-400">
            No student essays submitted yet.
          </div>
        ) : (
          <div className="divide-y divide-slate-800">
            {essays.map((essay) => (
              <div key={essay.id} className="p-4 hover:bg-slate-900/40 flex items-center justify-between gap-4 transition-colors">
                <div className="space-y-1">
                  <h4 className="text-sm font-bold text-slate-100">
                    {essay.title || `Untitled Essay (${essay.id.slice(0, 8)})`}
                  </h4>
                  <div className="flex items-center gap-4 text-xs text-slate-400">
                    <span>{essay.word_count} words</span>
                    <span>•</span>
                    <span>Status: <strong className="text-indigo-400">{essay.status}</strong></span>
                    <span>•</span>
                    <span>Submitted: {new Date(essay.created_at).toLocaleDateString()}</span>
                  </div>
                </div>

                <Link to={`/teacher/essay/${essay.id}`}>
                  <Button variant="secondary" size="sm">
                    Inspect & Review →
                  </Button>
                </Link>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

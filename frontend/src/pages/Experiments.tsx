import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { adminService } from '../services/admin';
import { ExperimentListItem } from '../types';
import { Card } from '../components/common/Card';
import { LoadingSpinner } from '../components/common/LoadingSpinner';

export const Experiments: React.FC = () => {
  const [experiments, setExperiments] = useState<ExperimentListItem[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchExps = async () => {
      try {
        const data = await adminService.listExperiments();
        setExperiments(data);
      } catch (err) {
        console.error('Failed to load experiments', err);
      } finally {
        setLoading(false);
      }
    };
    fetchExps();
  }, []);

  if (loading) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Loading reproducible experiment registry..." />
      </div>
    );
  }

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div>
        <Link to="/admin" className="text-xs text-slate-400 hover:text-slate-200 block mb-2">
          ← Back to Admin Dashboard
        </Link>
        <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">
          Objective O2: Reproducible Experiment Registry
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Complete audit trail of ML training configurations, random seeds, model versions, and evaluation runs.
        </p>
      </div>

      <Card title="Tracked Experiments" subtitle="Frozen configurations & metrics">
        {experiments.length === 0 ? (
          <div className="p-8 text-center text-xs text-slate-400">
            <div className="text-amber-400 font-semibold mb-1">MODEL STATUS: NOT YET TRAINED</div>
            Experiments will be logged here once the verified dataset is provided and training commences in Phase 9.
          </div>
        ) : (
          <div className="divide-y divide-slate-800">
            {experiments.map((exp) => (
              <div key={exp.id} className="py-3 flex items-center justify-between text-xs">
                <div>
                  <span className="font-bold text-slate-200">{exp.name}</span>
                  <span className="text-slate-500 ml-2 font-mono">seed={exp.seed}</span>
                </div>
                <span className="px-2 py-0.5 rounded bg-slate-800 text-indigo-300 font-mono text-[10px]">
                  {exp.status}
                </span>
              </div>
            ))}
          </div>
        )}
      </Card>
    </div>
  );
};

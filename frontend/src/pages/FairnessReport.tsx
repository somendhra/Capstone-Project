import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { adminService } from '../services/admin';
import { FairnessReport as IFairnessReport } from '../types';
import { FairnessTable } from '../components/admin/FairnessTable';
import { Card } from '../components/common/Card';
import { LoadingSpinner } from '../components/common/LoadingSpinner';

export const FairnessReport: React.FC = () => {
  const [report, setReport] = useState<IFairnessReport | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchFairness = async () => {
      try {
        const data = await adminService.getFairnessReport();
        setReport(data);
      } catch (err) {
        console.error('Failed to load fairness report', err);
      } finally {
        setLoading(false);
      }
    };
    fetchFairness();
  }, []);

  if (loading) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Computing fairness disparity metrics..." />
      </div>
    );
  }

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div className="flex items-center justify-between">
        <div>
          <Link to="/admin" className="text-xs text-slate-400 hover:text-slate-200 block mb-2">
            ← Back to Admin Dashboard
          </Link>
          <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">
            Objective O3: First-Language Fairness Analysis
          </h1>
          <p className="text-sm text-slate-400 mt-1">
            Validating that writing proficiency predictions do not systematically penalize specific native language groups.
          </p>
        </div>
      </div>

      <Card title="Disparity Evaluation Matrix" subtitle="Group-wise MAE, RMSE, and 95% bootstrap confidence bounds">
        <FairnessTable groups={report?.groups || []} />
      </Card>

      <div className="glass-card rounded-xl p-6 border border-slate-800 text-xs text-slate-400 space-y-2">
        <h4 className="font-bold text-slate-200 uppercase tracking-wider text-[11px]">Fairness Evaluation Methodology</h4>
        <p>
          Each writing dimension is evaluated independently across demographic subgroups (L1 background). Disparities are measured using Mean Absolute Error (MAE) deltas between majority and minority learner cohorts. Negative test NT-2 triggers if any group MAE divergence exceeds the strict threshold (0.50).
        </p>
      </div>
    </div>
  );
};

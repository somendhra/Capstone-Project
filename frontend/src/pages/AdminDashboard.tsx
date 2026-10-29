import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { adminService } from '../services/admin';
import { SystemStatus } from '../types';
import { Card } from '../components/common/Card';
import { LoadingSpinner } from '../components/common/LoadingSpinner';

export const AdminDashboard: React.FC = () => {
  const [status, setStatus] = useState<SystemStatus | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStatus = async () => {
      try {
        const data = await adminService.getSystemStatus();
        setStatus(data);
      } catch (err) {
        console.error('Failed to load admin system status', err);
      } finally {
        setLoading(false);
      }
    };
    fetchStatus();
  }, []);

  if (loading) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Loading research control dashboard..." />
      </div>
    );
  }

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div>
        <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20 mb-2">
          <span>Admin & Research Portal</span>
        </div>
        <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">Research & System Control</h1>
        <p className="text-sm text-slate-400 mt-1">
          Inspect reproducibility artifacts (O2), first-language bias parity (O3), system health, and data provenance.
        </p>
      </div>

      {/* Primary KPI overview */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
        <div className="glass-card rounded-xl p-5 border border-slate-800">
          <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">Total Learners</span>
          <span className="text-2xl font-extrabold text-slate-100 block mt-1">{status?.total_users ?? 0}</span>
          <span className="text-[10px] text-slate-500 mt-2 block">Registered accounts</span>
        </div>

        <div className="glass-card rounded-xl p-5 border border-slate-800">
          <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">Submitted Essays</span>
          <span className="text-2xl font-extrabold text-indigo-400 block mt-1">{status?.total_essays ?? 0}</span>
          <span className="text-[10px] text-slate-500 mt-2 block">Total text corpus</span>
        </div>

        <div className="glass-card rounded-xl p-5 border border-slate-800">
          <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">Total Assessments</span>
          <span className="text-2xl font-extrabold text-teal-400 block mt-1">{status?.total_assessments ?? 0}</span>
          <span className="text-[10px] text-slate-500 mt-2 block">Generated profiles</span>
        </div>

        <div className="glass-card rounded-xl p-5 border border-slate-800">
          <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">Model State</span>
          <span className="text-xs font-bold text-amber-400 block mt-2 px-2 py-1 bg-amber-500/10 rounded border border-amber-500/30 inline-block">
            {status?.model_status ?? 'NOT YET TRAINED'}
          </span>
          <span className="text-[10px] text-slate-500 mt-1 block">Dataset: {status?.dataset_status ?? 'NOT PROVIDED'}</span>
        </div>
      </div>

      {/* Navigation Sub-Panels */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card title="O3 Fairness Analysis" subtitle="First-Language scoring parity">
          <p className="text-xs text-slate-400 mb-4 leading-relaxed">
            Inspect group-wise MAE, RMSE, and error disparities across learner first-language groups.
          </p>
          <Link to="/admin/fairness" className="text-xs font-semibold text-indigo-400 hover:text-indigo-300">
            View Fairness Report →
          </Link>
        </Card>

        <Card title="O2 Experiments" subtitle="Reproducible training artifacts">
          <p className="text-xs text-slate-400 mb-4 leading-relaxed">
            Examine model versions, random seeds, split indices, and per-dimension evaluation metrics.
          </p>
          <Link to="/admin/experiments" className="text-xs font-semibold text-indigo-400 hover:text-indigo-300">
            View Experiment Runs →
          </Link>
        </Card>

        <Card title="System Diagnostics" subtitle="Health, envelope & logs">
          <p className="text-xs text-slate-400 mb-4 leading-relaxed">
            Monitor API latency, database connection pools, memory consumption, and audit events.
          </p>
          <Link to="/admin/system" className="text-xs font-semibold text-indigo-400 hover:text-indigo-300">
            View System Status →
          </Link>
        </Card>
      </div>
    </div>
  );
};

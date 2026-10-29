import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { adminService } from '../services/admin';
import { SystemStatus as ISystemStatus } from '../types';
import { Card } from '../components/common/Card';
import { LoadingSpinner } from '../components/common/LoadingSpinner';

export const SystemStatus: React.FC = () => {
  const [status, setStatus] = useState<ISystemStatus | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStatus = async () => {
      try {
        const data = await adminService.getSystemStatus();
        setStatus(data);
      } catch (err) {
        console.error('Failed to load system status', err);
      } finally {
        setLoading(false);
      }
    };
    fetchStatus();
  }, []);

  if (loading) {
    return (
      <div className="py-20 flex justify-center">
        <LoadingSpinner size="lg" label="Checking system diagnostics..." />
      </div>
    );
  }

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div>
        <Link to="/admin" className="text-xs text-slate-400 hover:text-slate-200 block mb-2">
          ← Back to Admin Dashboard
        </Link>
        <h1 className="text-3xl font-extrabold text-slate-100 tracking-tight">System Status & Guardrails</h1>
        <p className="text-sm text-slate-400 mt-1">Resource envelope verification (AC-4, NT-4) and system telemetry.</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card title="Operational Health" subtitle="Core services connectivity">
          <div className="space-y-3 text-xs">
            <div className="flex justify-between py-2 border-b border-slate-800">
              <span className="text-slate-400">API Health</span>
              <span className="text-emerald-400 font-bold uppercase">{status?.health.status}</span>
            </div>
            <div className="flex justify-between py-2 border-b border-slate-800">
              <span className="text-slate-400">Database Engine</span>
              <span className="text-emerald-400 font-mono">{status?.health.database}</span>
            </div>
            <div className="flex justify-between py-2 border-b border-slate-800">
              <span className="text-slate-400">Environment</span>
              <span className="text-slate-300 font-mono">{status?.health.environment}</span>
            </div>
            <div className="flex justify-between py-2">
              <span className="text-slate-400">API Gateway Version</span>
              <span className="text-indigo-400 font-mono">v{status?.health.version}</span>
            </div>
          </div>
        </Card>

        <Card title="Negative Test Guardrails (NT-1..5)" subtitle="Active monitoring boundaries">
          <div className="space-y-3 text-xs">
            <div className="flex items-center justify-between py-2 border-b border-slate-800">
              <span>NT-1: Holistic Only Rejection</span>
              <span className="text-emerald-400 font-bold">ACTIVE</span>
            </div>
            <div className="flex items-center justify-between py-2 border-b border-slate-800">
              <span>NT-2: First-Language Bias Limit</span>
              <span className="text-emerald-400 font-bold">ACTIVE (Δ &lt; 0.50)</span>
            </div>
            <div className="flex items-center justify-between py-2 border-b border-slate-800">
              <span>NT-3: Dimension Collapse Alarm</span>
              <span className="text-emerald-400 font-bold">ACTIVE (r &lt; 0.95)</span>
            </div>
            <div className="flex items-center justify-between py-2 border-b border-slate-800">
              <span>NT-4: Latency Envelope (&lt;30s)</span>
              <span className="text-emerald-400 font-bold">ACTIVE</span>
            </div>
            <div className="flex items-center justify-between py-2">
              <span>NT-5: Distribution Drift Monitor</span>
              <span className="text-emerald-400 font-bold">ACTIVE (p &gt; 0.05)</span>
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
};

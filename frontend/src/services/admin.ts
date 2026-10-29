import api from './api';
import { Experiment, ExperimentListItem, FairnessReport, SystemStatus } from '../types';

export const adminService = {
  async getSystemStatus(): Promise<SystemStatus> {
    const res = await api.get<SystemStatus>('/admin/system/status');
    return res.data;
  },

  async listExperiments(limit = 20): Promise<ExperimentListItem[]> {
    const res = await api.get<ExperimentListItem[]>('/admin/experiments', {
      params: { limit },
    });
    return res.data;
  },

  async getExperiment(id: string): Promise<Experiment> {
    const res = await api.get<Experiment>(`/admin/experiments/${id}`);
    return res.data;
  },

  async getFairnessReport(evaluationRunId?: string): Promise<FairnessReport> {
    const res = await api.get<FairnessReport>('/admin/fairness', {
      params: { evaluation_run_id: evaluationRunId },
    });
    return res.data;
  },
};

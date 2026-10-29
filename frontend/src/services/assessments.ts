import api from './api';
import { Assessment, AssessmentFeedback } from '../types';

export const assessmentService = {
  async triggerAssessment(essayId: string): Promise<Assessment> {
    const res = await api.post<Assessment>('/assessments/', {
      essay_id: essayId,
    });
    return res.data;
  },

  async getAssessment(id: string): Promise<Assessment> {
    const res = await api.get<Assessment>(`/assessments/${id}`);
    return res.data;
  },

  async listMyAssessments(skip = 0, limit = 50): Promise<Assessment[]> {
    const res = await api.get<Assessment[]>('/assessments/', {
      params: { skip, limit },
    });
    return res.data;
  },

  async getFeedback(assessmentId: string): Promise<AssessmentFeedback> {
    const res = await api.get<AssessmentFeedback>(`/feedback/assessment/${assessmentId}`);
    return res.data;
  },

  async getEssayAssessments(essayId: string): Promise<Assessment[]> {
    const res = await api.get<Assessment[]>(`/teacher/essays/${essayId}/assessments`);
    return res.data;
  },
};

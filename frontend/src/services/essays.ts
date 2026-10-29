import api from './api';
import { Essay, EssayListItem, EssaySubmitPayload } from '../types';

export const essayService = {
  async submitEssay(payload: EssaySubmitPayload): Promise<Essay> {
    const res = await api.post<Essay>('/essays/', payload);
    return res.data;
  },

  async getEssay(id: string): Promise<Essay> {
    const res = await api.get<Essay>(`/essays/${id}`);
    return res.data;
  },

  async listMyEssays(skip = 0, limit = 50): Promise<EssayListItem[]> {
    const res = await api.get<EssayListItem[]>('/essays/', {
      params: { skip, limit },
    });
    return res.data;
  },

  async listAllForReview(skip = 0, limit = 50): Promise<EssayListItem[]> {
    const res = await api.get<EssayListItem[]>('/teacher/essays', {
      params: { skip, limit },
    });
    return res.data;
  },

  async reviewEssay(id: string): Promise<Essay> {
    const res = await api.get<Essay>(`/teacher/essays/${id}`);
    return res.data;
  },
};

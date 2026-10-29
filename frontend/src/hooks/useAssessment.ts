import { useState, useCallback } from 'react';
import { Assessment, AssessmentFeedback } from '../types';
import { assessmentService } from '../services/assessments';
import { essayService } from '../services/essays';

export const useAssessment = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [assessment, setAssessment] = useState<Assessment | null>(null);
  const [feedback, setFeedback] = useState<AssessmentFeedback | null>(null);

  const submitAndAssess = useCallback(async (title: string, content: string) => {
    setLoading(true);
    setError(null);
    try {
      // 1. Submit essay
      const essay = await essayService.submitEssay({ title, content });
      // 2. Trigger assessment
      const res = await assessmentService.triggerAssessment(essay.id);
      setAssessment(res);
      // 3. Load detailed feedback
      const fb = await assessmentService.getFeedback(res.id);
      setFeedback(fb);
      return res;
    } catch (err: any) {
      const msg = err.response?.data?.message || err.message || 'Assessment failed';
      setError(msg);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const loadAssessment = useCallback(async (assessmentId: string) => {
    setLoading(true);
    setError(null);
    try {
      const res = await assessmentService.getAssessment(assessmentId);
      setAssessment(res);
      const fb = await assessmentService.getFeedback(assessmentId);
      setFeedback(fb);
      return { assessment: res, feedback: fb };
    } catch (err: any) {
      const msg = err.response?.data?.message || err.message || 'Failed to load assessment';
      setError(msg);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    loading,
    error,
    assessment,
    feedback,
    submitAndAssess,
    loadAssessment,
  };
};

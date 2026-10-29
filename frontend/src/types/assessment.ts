import { FeedbackItem } from './feedback';

export type AssessmentStatus = 'pending' | 'processing' | 'completed' | 'failed';

export interface DimensionScore {
  id: string;
  dimension_name: string;
  predicted_score: number;
  confidence: number | null;
  min_score: number;
  max_score: number;
  normalized_score: number;
  is_valid: boolean;
  validation_notes: string | null;
}

export interface Assessment {
  id: string;
  essay_id: string;
  user_id: string;
  status: AssessmentStatus;
  latency_ms: number | null;
  is_prototype: boolean;
  error_message: string | null;
  created_at: string;
  dimension_scores: DimensionScore[];
  feedback_items: FeedbackItem[];
}

export interface AssessmentListItem {
  id: string;
  essay_id: string;
  status: AssessmentStatus;
  is_prototype: boolean;
  created_at: string;
  dimension_count: number;
}

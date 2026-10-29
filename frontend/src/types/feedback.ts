export type FeedbackCategory = 'strength' | 'improvement' | 'action';

export interface FeedbackItem {
  id: string;
  dimension_name: string;
  category: FeedbackCategory;
  issue: string;
  explanation: string;
  recommendation: string;
  priority: number;
}

export interface DimensionFeedbackGroup {
  dimension_name: string;
  strengths: FeedbackItem[];
  improvements: FeedbackItem[];
  actions: FeedbackItem[];
}

export interface AssessmentFeedback {
  assessment_id: string;
  is_prototype: boolean;
  dimensions: DimensionFeedbackGroup[];
}

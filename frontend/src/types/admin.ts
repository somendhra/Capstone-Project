export interface GroupFairness {
  dimension_name: string;
  group_attribute: string;
  group_value: string;
  sample_count: number;
  mae: number;
  rmse: number;
  ci_lower: number | null;
  ci_upper: number | null;
}

export interface FairnessReport {
  evaluation_run_id: string;
  groups: GroupFairness[];
  summary: Record<string, any>;
}

export interface Experiment {
  id: string;
  name: string;
  description: string | null;
  model_version_id: string | null;
  config: Record<string, any> | null;
  seed: number;
  status: string;
  created_at: string;
}

export interface ExperimentListItem {
  id: string;
  name: string;
  status: string;
  seed: number;
  created_at: string;
}

export interface SystemStatus {
  health: {
    status: string;
    version: string;
    environment: string;
    database: string;
    ml_model: string;
  };
  total_users: number;
  total_essays: number;
  total_assessments: number;
  recent_events: any[];
  dataset_status: string;
  model_status: string;
}

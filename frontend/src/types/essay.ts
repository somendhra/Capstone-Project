export type EssayStatus = 'submitted' | 'processing' | 'assessed' | 'error';

export interface Essay {
  id: string;
  user_id: string;
  title: string | null;
  content: string;
  word_count: number;
  status: EssayStatus;
  created_at: string;
  updated_at: string;
}

export interface EssayListItem {
  id: string;
  title: string | null;
  word_count: number;
  status: EssayStatus;
  created_at: string;
}

export interface EssaySubmitPayload {
  title?: string;
  content: string;
}

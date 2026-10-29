import React, { useState, useEffect } from 'react';
import { Button } from '../common/Button';

interface EssayInputProps {
  onSubmit: (title: string, content: string) => void;
  isLoading?: boolean;
  initialTitle?: string;
  initialContent?: string;
}

export const EssayInput: React.FC<EssayInputProps> = ({
  onSubmit,
  isLoading = false,
  initialTitle = '',
  initialContent = '',
}) => {
  const [title, setTitle] = useState(initialTitle);
  const [content, setContent] = useState(initialContent);
  const [wordCount, setWordCount] = useState(0);
  const [charCount, setCharCount] = useState(0);

  useEffect(() => {
    const trimmed = content.trim();
    const words = trimmed ? trimmed.split(/\s+/).length : 0;
    setWordCount(words);
    setCharCount(content.length);
  }, [content]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (wordCount < 10) return;
    onSubmit(title.trim(), content.trim());
  };

  const isTooShort = wordCount > 0 && wordCount < 10;
  const isOptimal = wordCount >= 150 && wordCount <= 600;

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div>
        <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">
          Essay Title (Optional)
        </label>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="e.g., The Impact of Artificial Intelligence on Academic Integrity"
          className="w-full bg-slate-900/90 border border-slate-700/80 rounded-xl px-4 py-3 text-slate-100 placeholder-slate-500 focus:outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-500/20 transition-all text-sm font-medium"
          disabled={isLoading}
        />
      </div>

      <div>
        <div className="flex items-center justify-between mb-2">
          <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider">
            Essay Content
          </label>
          <div className="flex items-center gap-3 text-xs">
            <span className={`font-mono ${isTooShort ? 'text-rose-400 font-bold' : isOptimal ? 'text-emerald-400' : 'text-slate-400'}`}>
              {wordCount} words
            </span>
            <span className="text-slate-600">•</span>
            <span className="text-slate-500 font-mono">{charCount} chars</span>
          </div>
        </div>

        <div className="relative">
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            rows={14}
            placeholder="Type or paste your essay here for multidimensional writing proficiency evaluation... (Minimum 10 words, recommended 150–600 words)"
            className="w-full bg-slate-900/90 border border-slate-700/80 rounded-xl p-4 text-slate-100 placeholder-slate-500 focus:outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-500/20 transition-all font-sans text-sm leading-relaxed resize-y"
            disabled={isLoading}
            required
          />
        </div>

        {isTooShort && (
          <p className="mt-2 text-xs text-rose-400 flex items-center gap-1.5">
            <svg className="w-4 h-4 shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
            Essay is too brief for an accurate multidimensional assessment. Minimum 10 words required.
          </p>
        )}
      </div>

      <div className="flex items-center justify-between pt-2 border-t border-slate-800/80">
        <div className="text-xs text-slate-400">
          Evaluated across verified dimensions: Coherence, Vocabulary, Grammar, and Argumentation.
        </div>
        <Button
          type="submit"
          size="lg"
          isLoading={isLoading}
          disabled={wordCount < 10 || isLoading}
          className="min-w-[180px]"
        >
          {isLoading ? 'Analyzing Essay...' : 'Evaluate Essay'}
        </Button>
      </div>
    </form>
  );
};

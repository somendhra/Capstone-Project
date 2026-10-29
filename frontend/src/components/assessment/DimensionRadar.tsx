import React from 'react';
import {
  Radar,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
} from 'recharts';
import { DimensionScore } from '../../types';

interface DimensionRadarProps {
  scores: DimensionScore[];
}

export const DimensionRadar: React.FC<DimensionRadarProps> = ({ scores }) => {
  const data = scores.map((s) => ({
    dimension: s.dimension_name.charAt(0).toUpperCase() + s.dimension_name.slice(1),
    score: Math.round(s.normalized_score * 100),
    fullMark: 100,
  }));

  return (
    <div className="w-full h-64 sm:h-72">
      <ResponsiveContainer width="100%" height="100%">
        <RadarChart cx="50%" cy="50%" outerRadius="75%" data={data}>
          <PolarGrid stroke="#334155" strokeDasharray="3 3" />
          <PolarAngleAxis
            dataKey="dimension"
            tick={{ fill: '#94a3b8', fontSize: 12, fontWeight: 600 }}
          />
          <PolarRadiusAxis
            angle={30}
            domain={[0, 100]}
            tick={{ fill: '#64748b', fontSize: 10 }}
            stroke="#1e293b"
          />
          <Radar
            name="Learner Profile"
            dataKey="score"
            stroke="#6366f1"
            fill="#6366f1"
            fillOpacity={0.4}
          />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
};

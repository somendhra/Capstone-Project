import React from 'react';
import { Link } from 'react-router-dom';
import { Button } from '../components/common/Button';

export const NotFound: React.FC = () => {
  return (
    <div className="py-24 text-center space-y-6 max-w-md mx-auto">
      <div className="w-16 h-16 rounded-2xl bg-indigo-500/10 text-indigo-400 font-extrabold text-2xl flex items-center justify-center mx-auto border border-indigo-500/20">
        404
      </div>
      <h1 className="text-2xl font-bold text-slate-100">Page Not Found</h1>
      <p className="text-xs text-slate-400">
        The requested resource does not exist or has been relocated.
      </p>
      <div>
        <Link to="/">
          <Button variant="primary">Return Home</Button>
        </Link>
      </div>
    </div>
  );
};

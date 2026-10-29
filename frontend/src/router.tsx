import React from 'react';
import { createBrowserRouter, Navigate } from 'react-router-dom';
import { Layout } from './components/layout/Layout';
import { ProtectedRoute } from './components/common/ProtectedRoute';

// Pages
import { Welcome } from './pages/Welcome';
import { Login } from './pages/Login';
import { Register } from './pages/Register';
import { SubmitEssay } from './pages/SubmitEssay';
import { AssessmentResult } from './pages/AssessmentResult';
import { AssessmentHistory } from './pages/AssessmentHistory';
import { TeacherDashboard } from './pages/TeacherDashboard';
import { EssayReview } from './pages/EssayReview';
import { AdminDashboard } from './pages/AdminDashboard';
import { FairnessReport } from './pages/FairnessReport';
import { Experiments } from './pages/Experiments';
import { SystemStatus } from './pages/SystemStatus';
import { NotFound } from './pages/NotFound';

export const router = createBrowserRouter([
  {
    path: '/',
    element: (
      <Layout>
        <Welcome />
      </Layout>
    ),
  },
  {
    path: '/login',
    element: (
      <Layout>
        <Login />
      </Layout>
    ),
  },
  {
    path: '/register',
    element: (
      <Layout>
        <Register />
      </Layout>
    ),
  },
  {
    path: '/submit',
    element: (
      <ProtectedRoute>
        <Layout>
          <SubmitEssay />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/assessment/:id',
    element: (
      <ProtectedRoute>
        <Layout>
          <AssessmentResult />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/history',
    element: (
      <ProtectedRoute>
        <Layout>
          <AssessmentHistory />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/teacher',
    element: (
      <ProtectedRoute allowedRoles={['teacher', 'admin']}>
        <Layout>
          <TeacherDashboard />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/teacher/essay/:id',
    element: (
      <ProtectedRoute allowedRoles={['teacher', 'admin']}>
        <Layout>
          <EssayReview />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/admin',
    element: (
      <ProtectedRoute allowedRoles={['admin']}>
        <Layout>
          <AdminDashboard />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/admin/fairness',
    element: (
      <ProtectedRoute allowedRoles={['admin']}>
        <Layout>
          <FairnessReport />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/admin/experiments',
    element: (
      <ProtectedRoute allowedRoles={['admin']}>
        <Layout>
          <Experiments />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '/admin/system',
    element: (
      <ProtectedRoute allowedRoles={['admin']}>
        <Layout>
          <SystemStatus />
        </Layout>
      </ProtectedRoute>
    ),
  },
  {
    path: '*',
    element: (
      <Layout>
        <NotFound />
      </Layout>
    ),
  },
]);

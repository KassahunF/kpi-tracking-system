import { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider, useAuth } from './contexts/AuthContext'
import { ToastProvider } from './contexts/ToastContext'
import Login from './components/auth/Login'
import Dashboard from './components/dashboard/Dashboard'
import Layout from './components/layout/Layout'
import UserManagement from './components/admin/UserManagement'
import KPIManagement from './components/admin/KPIManagement'
import TargetManagement from './components/targets/TargetManagement'
import PerformanceEntry from './components/performance/PerformanceEntry'
import ApprovalQueue from './components/performance/ApprovalQueue'
import Reports from './components/reports/Reports'
import Leaderboard from './components/dashboard/Leaderboard'
import StaffDashboard from './components/dashboard/StaffDashboard'
import './App.css'

// Protected Route Component
function ProtectedRoute({ children, allowedRoles = [] }) {
  const { user, loading } = useAuth()
  
  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
      </div>
    )
  }
  
  if (!user) {
    return <Navigate to="/login" replace />
  }
  
  if (allowedRoles.length > 0 && !allowedRoles.includes(user.role)) {
    return <Navigate to="/dashboard" replace />
  }
  
  return children
}

// Main App Routes
function AppRoutes() {
  const { user } = useAuth()
  
  return (
    <Routes>
      <Route path="/login" element={user ? <Navigate to="/dashboard" replace /> : <Login />} />
      
      <Route path="/" element={<ProtectedRoute><Layout /></ProtectedRoute>}>
        <Route index element={<Navigate to="/dashboard" replace />} />
        <Route path="dashboard" element={<Dashboard />} />
        <Route path="staff-dashboard/:userId" element={<StaffDashboard />} />
        <Route path="leaderboard" element={<Leaderboard />} />
        
        {/* Performance Management */}
        <Route path="performance" element={<PerformanceEntry />} />
        <Route path="approval" element={
          <ProtectedRoute allowedRoles={['super_user', 'management']}>
            <ApprovalQueue />
          </ProtectedRoute>
        } />
        
        {/* Target Management */}
        <Route path="targets" element={
          <ProtectedRoute allowedRoles={['super_user', 'management']}>
            <TargetManagement />
          </ProtectedRoute>
        } />
        
        {/* Reports */}
        <Route path="reports" element={<Reports />} />
        
        {/* Admin Routes */}
        <Route path="admin/users" element={
          <ProtectedRoute allowedRoles={['super_user']}>
            <UserManagement />
          </ProtectedRoute>
        } />
        <Route path="admin/kpis" element={
          <ProtectedRoute allowedRoles={['super_user']}>
            <KPIManagement />
          </ProtectedRoute>
        } />
      </Route>
      
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  )
}

function App() {
  return (
    <Router>
      <AuthProvider>
        <ToastProvider>
          <div className="min-h-screen bg-gray-50">
            <AppRoutes />
          </div>
        </ToastProvider>
      </AuthProvider>
    </Router>
  )
}

export default App


import { useState, useEffect } from 'react'
import { useAuth } from '../../contexts/AuthContext'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Badge } from '@/components/ui/badge'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'
import { TrendingUp, TrendingDown, Target, Users, CheckCircle, Clock, AlertTriangle } from 'lucide-react'

const COLORS = {
  green: '#10B981',
  yellow: '#F59E0B',
  red: '#EF4444',
  blue: '#3B82F6'
}

function StatCard({ title, value, icon: Icon, trend, color = 'blue' }) {
  const colorClasses = {
    green: 'text-green-600 bg-green-100',
    yellow: 'text-yellow-600 bg-yellow-100',
    red: 'text-red-600 bg-red-100',
    blue: 'text-blue-600 bg-blue-100'
  }

  return (
    <Card>
      <CardContent className="p-6">
        <div className="flex items-center">
          <div className={`p-2 rounded-lg ${colorClasses[color]}`}>
            <Icon className="h-6 w-6" />
          </div>
          <div className="ml-4">
            <p className="text-sm font-medium text-gray-600">{title}</p>
            <div className="flex items-center">
              <p className="text-2xl font-bold text-gray-900">{value}</p>
              {trend && (
                <div className={`ml-2 flex items-center text-sm ${
                  trend > 0 ? 'text-green-600' : 'text-red-600'
                }`}>
                  {trend > 0 ? <TrendingUp className="h-4 w-4" /> : <TrendingDown className="h-4 w-4" />}
                  <span className="ml-1">{Math.abs(trend)}%</span>
                </div>
              )}
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}

function KPICard({ kpi }) {
  const getStatusColor = (color) => {
    switch (color) {
      case 'green': return 'bg-green-500'
      case 'yellow': return 'bg-yellow-500'
      case 'red': return 'bg-red-500'
      default: return 'bg-gray-500'
    }
  }

  const getStatusText = (color) => {
    switch (color) {
      case 'green': return 'Excellent'
      case 'yellow': return 'Good'
      case 'red': return 'Needs Improvement'
      default: return 'Unknown'
    }
  }

  return (
    <Card>
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between">
          <CardTitle className="text-sm font-medium">{kpi.kpi_name}</CardTitle>
          <Badge variant="outline" className="text-xs">
            {kpi.category.replace('_', ' ').toUpperCase()}
          </Badge>
        </div>
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Target:</span>
            <span className="font-medium">{kpi.target_value.toLocaleString()}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Actual:</span>
            <span className="font-medium">{kpi.actual_value.toLocaleString()}</span>
          </div>
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-gray-600">Achievement:</span>
              <span className="font-bold">{kpi.achievement_percentage.toFixed(1)}%</span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div
                className={`h-2 rounded-full ${getStatusColor(kpi.color)}`}
                style={{ width: `${Math.min(kpi.achievement_percentage, 100)}%` }}
              />
            </div>
            <div className="flex justify-center">
              <Badge 
                variant="outline" 
                className={`text-xs ${getStatusColor(kpi.color)} text-white border-0`}
              >
                {getStatusText(kpi.color)}
              </Badge>
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}

export default function Dashboard() {
  const [dashboardData, setDashboardData] = useState({ kpis: [] })
  const [stats, setStats] = useState({})
  const [period, setPeriod] = useState('monthly')
  const [year, setYear] = useState(new Date().getFullYear())
  const [loading, setLoading] = useState(true)
  const { apiCall, user } = useAuth()

  useEffect(() => {
    fetchDashboardData()
    fetchStats()
  }, [period, year])

  const fetchDashboardData = async () => {
    try {
      setLoading(true)
      const response = await apiCall(`/dashboard/branch?period=${period}&year=${year}`)
      setDashboardData(response)
    } catch (error) {
      console.error('Failed to fetch dashboard data:', error)
    } finally {
      setLoading(false)
    }
  }

  const fetchStats = async () => {
    try {
      const response = await apiCall('/dashboard/stats')
      setStats(response.stats)
    } catch (error) {
      console.error('Failed to fetch stats:', error)
    }
  }

  const chartData = dashboardData.kpis?.map(kpi => ({
    name: kpi.kpi_name.length > 20 ? kpi.kpi_name.substring(0, 20) + '...' : kpi.kpi_name,
    target: kpi.target_value,
    actual: kpi.actual_value,
    achievement: kpi.achievement_percentage
  })) || []

  const pieData = dashboardData.kpis?.reduce((acc, kpi) => {
    const existing = acc.find(item => item.name === kpi.color)
    if (existing) {
      existing.value += 1
    } else {
      acc.push({
        name: kpi.color === 'green' ? 'Excellent' : kpi.color === 'yellow' ? 'Good' : 'Needs Improvement',
        value: 1,
        color: COLORS[kpi.color]
      })
    }
    return acc
  }, []) || []

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
          <p className="mt-1 text-sm text-gray-500">
            Overview of branch performance and KPI achievements
          </p>
        </div>
        <div className="mt-4 sm:mt-0 flex space-x-2">
          <Select value={period} onValueChange={setPeriod}>
            <SelectTrigger className="w-32">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="daily">Daily</SelectItem>
              <SelectItem value="weekly">Weekly</SelectItem>
              <SelectItem value="monthly">Monthly</SelectItem>
              <SelectItem value="quarterly">Quarterly</SelectItem>
              <SelectItem value="yearly">Yearly</SelectItem>
            </SelectContent>
          </Select>
          <Select value={year.toString()} onValueChange={(value) => setYear(parseInt(value))}>
            <SelectTrigger className="w-20">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              {[2024, 2025, 2026].map(y => (
                <SelectItem key={y} value={y.toString()}>{y}</SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard
          title="Total KPIs"
          value={stats.kpis?.total || 0}
          icon={Target}
          color="blue"
        />
        <StatCard
          title="Active Staff"
          value={stats.users?.staff || 0}
          icon={Users}
          color="green"
        />
        <StatCard
          title="Approved Entries"
          value={stats.performance?.approved || 0}
          icon={CheckCircle}
          color="green"
        />
        <StatCard
          title="Pending Approval"
          value={stats.performance?.pending || 0}
          icon={Clock}
          color="yellow"
        />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Performance Chart */}
        <Card>
          <CardHeader>
            <CardTitle>KPI Performance Overview</CardTitle>
            <CardDescription>Target vs Actual performance for {period} period</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis 
                  dataKey="name" 
                  angle={-45}
                  textAnchor="end"
                  height={80}
                  fontSize={12}
                />
                <YAxis />
                <Tooltip />
                <Bar dataKey="target" fill="#94A3B8" name="Target" />
                <Bar dataKey="actual" fill="#3B82F6" name="Actual" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Performance Distribution */}
        <Card>
          <CardHeader>
            <CardTitle>Performance Distribution</CardTitle>
            <CardDescription>Distribution of KPI performance levels</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={pieData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, value }) => `${name}: ${value}`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {pieData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* KPI Cards */}
      <div>
        <h2 className="text-lg font-semibold text-gray-900 mb-4">KPI Details</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
          {dashboardData.kpis?.map((kpi) => (
            <KPICard key={kpi.kpi_id} kpi={kpi} />
          ))}
        </div>
      </div>

      {dashboardData.kpis?.length === 0 && (
        <Card>
          <CardContent className="p-6 text-center">
            <AlertTriangle className="h-12 w-12 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-medium text-gray-900 mb-2">No KPI Data Available</h3>
            <p className="text-gray-500">
              No KPI targets have been set for the selected period. Contact your administrator to set up targets.
            </p>
          </CardContent>
        </Card>
      )}
    </div>
  )
}


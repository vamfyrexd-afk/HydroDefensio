import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { useAppSelector } from '@/app/hooks';
import { adminAPI } from '@/lib/api';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { useState } from 'react';

function Analytics() {
  const { t } = useTranslation();
  const user = useAppSelector((state) => state.auth.user);
  const [dashboard, setDashboard] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    adminAPI
      .dashboard()
      .then((response) => {
        setDashboard(response.data);
      })
      .catch((error) => {
        console.error('Dashboard error:', error);
      })
      .finally(() => {
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-cyan-600"></div>
      </div>
    );
  }

  if (!dashboard) {
    return <div>Error loading dashboard</div>;
  }

  return (
    <div className="min-h-screen p-4">
      <div className="container mx-auto">
        <h1 className="text-3xl font-bold mb-6">Analytics Dashboard</h1>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <div className="card">
            <h3 className="text-gray-600 dark:text-gray-400 mb-1">Total Reports</h3>
            <p className="text-3xl font-bold">{dashboard.total_reports}</p>
          </div>
          <div className="card">
            <h3 className="text-gray-600 dark:text-gray-400 mb-1">Red Zones</h3>
            <p className="text-3xl font-bold text-red-600">{dashboard.red_zones}</p>
          </div>
          <div className="card">
            <h3 className="text-gray-600 dark:text-gray-400 mb-1">Yellow Zones</h3>
            <p className="text-3xl font-bold text-yellow-600">{dashboard.yellow_zones}</p>
          </div>
          <div className="card">
            <h3 className="text-gray-600 dark:text-gray-400 mb-1">Green Zones</h3>
            <p className="text-3xl font-bold text-green-600">{dashboard.green_zones}</p>
          </div>
        </div>

        <div className="card mb-6">
          <h2 className="text-xl font-semibold mb-4">Reports Trend (Last 7 Days)</h2>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={dashboard.reports_trend}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="count" stroke="#0891b2" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Recent Alerts</h2>
          <p className="text-gray-600 dark:text-gray-400">
            {dashboard.recent_alerts_count} alerts in the last 7 days
          </p>
        </div>
      </div>
    </div>
  );
}

export default Analytics;


import { useEffect, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useAppDispatch, useAppSelector } from '@/app/hooks';
import { fetchAlerts, createAlert } from '@/features/alerts/alertsSlice';
import { alertsAPI } from '@/lib/api';

function Admin() {
  const { t } = useTranslation();
  const dispatch = useAppDispatch();
  const { alerts } = useAppSelector((state) => state.alerts);
  const [newAlert, setNewAlert] = useState({
    title: '',
    message: '',
    severity: 'MEDIUM',
  });

  useEffect(() => {
    dispatch(fetchAlerts());
  }, [dispatch]);

  const handleCreateAlert = async () => {
    await dispatch(createAlert(newAlert));
    setNewAlert({ title: '', message: '', severity: 'MEDIUM' });
  };

  return (
    <div className="min-h-screen p-4">
      <div className="container mx-auto max-w-4xl">
        <h1 className="text-3xl font-bold mb-6">Admin Panel</h1>

        <div className="card mb-6">
          <h2 className="text-xl font-semibold mb-4">Create New Alert</h2>
          <div className="space-y-4">
            <div>
              <label className="block mb-1">Title</label>
              <input
                type="text"
                value={newAlert.title}
                onChange={(e) => setNewAlert({ ...newAlert, title: e.target.value })}
                className="input-field"
              />
            </div>
            <div>
              <label className="block mb-1">Message</label>
              <textarea
                value={newAlert.message}
                onChange={(e) => setNewAlert({ ...newAlert, message: e.target.value })}
                className="input-field"
                rows={4}
              />
            </div>
            <div>
              <label className="block mb-1">Severity</label>
              <select
                value={newAlert.severity}
                onChange={(e) => setNewAlert({ ...newAlert, severity: e.target.value })}
                className="input-field"
              >
                <option value="LOW">Low</option>
                <option value="MEDIUM">Medium</option>
                <option value="HIGH">High</option>
                <option value="CRITICAL">Critical</option>
              </select>
            </div>
            <button onClick={handleCreateAlert} className="btn-primary">
              Create Alert
            </button>
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-semibold mb-4">All Alerts</h2>
          <div className="space-y-4">
            {alerts.map((alert) => (
              <div key={alert.id} className="border-b dark:border-gray-700 pb-4">
                <div className="flex items-start justify-between mb-2">
                  <h3 className="font-semibold">{alert.title}</h3>
                  <span className="px-2 py-1 bg-gray-200 dark:bg-gray-700 rounded text-sm">
                    {alert.severity}
                  </span>
                </div>
                <p className="text-gray-600 dark:text-gray-400">{alert.message}</p>
                <p className="text-sm text-gray-500 mt-2">
                  {new Date(alert.created_at).toLocaleString()}
                </p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Admin;


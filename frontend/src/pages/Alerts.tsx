import { useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import { useAppDispatch, useAppSelector } from '@/app/hooks';
import { fetchAlerts } from '@/features/alerts/alertsSlice';

function Alerts() {
  const { t } = useTranslation();
  const dispatch = useAppDispatch();
  const { alerts, loading } = useAppSelector((state) => state.alerts);

  useEffect(() => {
    dispatch(fetchAlerts());
  }, [dispatch]);

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'CRITICAL':
        return 'bg-red-600';
      case 'HIGH':
        return 'bg-orange-600';
      case 'MEDIUM':
        return 'bg-yellow-600';
      case 'LOW':
        return 'bg-blue-600';
      default:
        return 'bg-gray-600';
    }
  };

  return (
    <div className="min-h-screen p-4">
      <div className="container mx-auto max-w-4xl">
        <h1 className="text-3xl font-bold mb-6">{t('alerts.title')}</h1>

        {loading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-cyan-600"></div>
          </div>
        ) : alerts.length === 0 ? (
          <div className="card text-center">
            <p className="text-gray-600 dark:text-gray-400">{t('alerts.noAlerts')}</p>
          </div>
        ) : (
          <div className="space-y-4">
            {alerts.map((alert) => (
              <div key={alert.id} className="card">
                <div className="flex items-start justify-between mb-2">
                  <h2 className="text-xl font-semibold">{alert.title}</h2>
                  <span
                    className={`px-3 py-1 rounded-full text-white text-sm ${getSeverityColor(
                      alert.severity
                    )}`}
                  >
                    {alert.severity}
                  </span>
                </div>
                <p className="text-gray-600 dark:text-gray-400 mb-2">{alert.message}</p>
                <p className="text-sm text-gray-500 dark:text-gray-500">
                  {new Date(alert.created_at).toLocaleString()}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default Alerts;


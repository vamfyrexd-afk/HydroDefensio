import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useAppDispatch } from '@/app/hooks';
import { createReport } from '@/features/reports/reportsSlice';
import { predictAPI } from '@/lib/api';

function SymptomChecker() {
  const { t } = useTranslation();
  const dispatch = useAppDispatch();
  const [symptoms, setSymptoms] = useState({
    fever: false,
    diarrhea: false,
    jaundice: false,
    vomiting: false,
    stomach_pain: false,
  });
  const [env, setEnv] = useState({
    pH: 7.0,
    turbidity: 0.5,
    bacteria_index: 20.0,
    rainfall_mm: 50.0,
    temperature_c: 25.0,
  });
  const [location, setLocation] = useState({ lat: 26.1445, lng: 91.7362 });
  const [prediction, setPrediction] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const handlePredict = async () => {
    setLoading(true);
    try {
      const response = await predictAPI.predict(symptoms, env);
      setPrediction(response.data);
    } catch (error) {
      console.error('Prediction error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async () => {
    const reportData = {
      geo_lat: location.lat,
      geo_lng: location.lng,
      symptoms,
      env,
    };
    await dispatch(createReport(reportData));
    alert('Report submitted successfully!');
  };

  return (
    <div className="min-h-screen p-4">
      <div className="container mx-auto max-w-4xl">
        <h1 className="text-3xl font-bold mb-6">{t('symptomChecker.title')}</h1>

        <div className="card mb-6">
          <h2 className="text-xl font-semibold mb-4">{t('symptomChecker.symptoms')}</h2>
          <div className="space-y-2">
            {Object.entries(symptoms).map(([key, value]) => (
              <label key={key} className="flex items-center gap-2">
                <input
                  type="checkbox"
                  checked={value}
                  onChange={(e) =>
                    setSymptoms({ ...symptoms, [key]: e.target.checked })
                  }
                  className="w-4 h-4"
                />
                <span>{t(`symptomChecker.${key}`)}</span>
              </label>
            ))}
          </div>
        </div>

        <div className="card mb-6">
          <h2 className="text-xl font-semibold mb-4">
            {t('symptomChecker.environmental')}
          </h2>
          <div className="space-y-4">
            <div>
              <label className="block mb-1">{t('symptomChecker.pH')}</label>
              <input
                type="number"
                value={env.pH}
                onChange={(e) =>
                  setEnv({ ...env, pH: parseFloat(e.target.value) })
                }
                className="input-field"
                step="0.1"
                min="0"
                max="14"
              />
            </div>
            <div>
              <label className="block mb-1">{t('symptomChecker.turbidity')}</label>
              <input
                type="number"
                value={env.turbidity}
                onChange={(e) =>
                  setEnv({ ...env, turbidity: parseFloat(e.target.value) })
                }
                className="input-field"
                step="0.1"
                min="0"
              />
            </div>
            <div>
              <label className="block mb-1">{t('symptomChecker.bacteriaIndex')}</label>
              <input
                type="number"
                value={env.bacteria_index}
                onChange={(e) =>
                  setEnv({ ...env, bacteria_index: parseFloat(e.target.value) })
                }
                className="input-field"
                step="1"
                min="0"
              />
            </div>
            <div>
              <label className="block mb-1">{t('symptomChecker.rainfall')}</label>
              <input
                type="number"
                value={env.rainfall_mm}
                onChange={(e) =>
                  setEnv({ ...env, rainfall_mm: parseFloat(e.target.value) })
                }
                className="input-field"
                step="1"
                min="0"
              />
            </div>
            <div>
              <label className="block mb-1">{t('symptomChecker.temperature')}</label>
              <input
                type="number"
                value={env.temperature_c}
                onChange={(e) =>
                  setEnv({ ...env, temperature_c: parseFloat(e.target.value) })
                }
                className="input-field"
                step="0.1"
                min="-50"
                max="50"
              />
            </div>
          </div>
        </div>

        <div className="card mb-6">
          <h2 className="text-xl font-semibold mb-4">{t('symptomChecker.location')}</h2>
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block mb-1">{t('symptomChecker.latitude')}</label>
              <input
                type="number"
                value={location.lat}
                onChange={(e) =>
                  setLocation({ ...location, lat: parseFloat(e.target.value) })
                }
                className="input-field"
                step="0.0001"
              />
            </div>
            <div>
              <label className="block mb-1">{t('symptomChecker.longitude')}</label>
              <input
                type="number"
                value={location.lng}
                onChange={(e) =>
                  setLocation({ ...location, lng: parseFloat(e.target.value) })
                }
                className="input-field"
                step="0.0001"
              />
            </div>
          </div>
        </div>

        <div className="flex gap-4 mb-6">
          <button onClick={handlePredict} className="btn-primary" disabled={loading}>
            {loading ? 'Predicting...' : 'Check Risk'}
          </button>
          <button onClick={handleSubmit} className="btn-secondary">
            {t('symptomChecker.submit')}
          </button>
        </div>

        {prediction && (
          <div className="card">
            <h2 className="text-xl font-semibold mb-4">Prediction Result</h2>
            <div className="space-y-2">
              <p>
                <strong>{t('symptomChecker.riskScore')}:</strong>{' '}
                {(prediction.risk_score * 100).toFixed(2)}%
              </p>
              <p>
                <strong>{t('symptomChecker.riskLevel')}:</strong> {prediction.label}
              </p>
              <p>
                <strong>{t('symptomChecker.advice')}:</strong> {prediction.advice}
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default SymptomChecker;


import { useEffect, useState } from 'react';
import { MapContainer, TileLayer, GeoJSON, Popup } from 'react-leaflet';
import { useTranslation } from 'react-i18next';
import { useAppDispatch, useAppSelector } from '@/app/hooks';
import { fetchZones } from '@/features/zones/zonesSlice';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Fix for default marker icons
delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
});

function Home() {
  const { t } = useTranslation();
  const dispatch = useAppDispatch();
  const { zones, loading } = useAppSelector((state) => state.zones);
  const [selectedZone, setSelectedZone] = useState<any>(null);

  useEffect(() => {
    dispatch(fetchZones());
  }, [dispatch]);

  const getZoneColor = (label: string) => {
    switch (label) {
      case 'RED':
        return '#ef4444';
      case 'YELLOW':
        return '#eab308';
      case 'GREEN':
        return '#22c55e';
      default:
        return '#gray';
    }
  };

  const styleZone = (feature: any) => {
    const label = feature.properties.label;
    return {
      fillColor: getZoneColor(label),
      color: '#fff',
      weight: 2,
      opacity: 0.7,
      fillOpacity: 0.5,
    };
  };

  const onEachZone = (feature: any, layer: any) => {
    layer.on({
      click: () => {
        setSelectedZone(feature);
      },
    });
  };

  return (
    <div className="min-h-screen">
      <header className="bg-cyan-600 text-white p-4 shadow-lg">
        <div className="container mx-auto flex justify-between items-center">
          <h1 className="text-2xl font-bold">{t('app.name')}</h1>
          <nav className="flex gap-4">
            <a href="/symptom-checker" className="hover:underline">
              {t('nav.symptomChecker')}
            </a>
            <a href="/alerts" className="hover:underline">
              {t('nav.alerts')}
            </a>
            <a href="/login" className="hover:underline">
              {t('nav.login')}
            </a>
          </nav>
        </div>
      </header>

      <main className="container mx-auto p-4">
        <div className="mb-4">
          <h2 className="text-xl font-semibold mb-2">{t('home.title')}</h2>
          <p className="text-gray-600 dark:text-gray-400">{t('home.subtitle')}</p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-4 gap-4">
          <div className="lg:col-span-3">
            <div className="card h-[600px]">
              {loading ? (
                <div className="flex items-center justify-center h-full">
                  <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-cyan-600"></div>
                </div>
              ) : (
                <MapContainer
                  center={[25.5, 91.5]}
                  zoom={6}
                  style={{ height: '100%', width: '100%' }}
                >
                  <TileLayer
                    attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                  />
                  {zones.map((zone, idx) => (
                    <GeoJSON
                      key={idx}
                      data={zone}
                      style={styleZone}
                      onEachFeature={onEachZone}
                    >
                      <Popup>
                        <div>
                          <h3 className="font-bold">{zone.properties.name}</h3>
                          <p>Risk: {zone.properties.label}</p>
                          <p>Confidence: {(zone.properties.confidence * 100).toFixed(0)}%</p>
                        </div>
                      </Popup>
                    </GeoJSON>
                  ))}
                </MapContainer>
              )}
            </div>
          </div>

          <div className="lg:col-span-1">
            <div className="card">
              <h3 className="font-bold text-lg mb-4">{t('home.legend.red')}</h3>
              <div className="space-y-2">
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 bg-red-500 rounded"></div>
                  <span>{t('home.legend.red')}</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 bg-yellow-500 rounded"></div>
                  <span>{t('home.legend.yellow')}</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 bg-green-500 rounded"></div>
                  <span>{t('home.legend.green')}</span>
                </div>
              </div>

              {selectedZone && (
                <div className="mt-4 p-4 bg-gray-100 dark:bg-gray-700 rounded">
                  <h4 className="font-bold">{selectedZone.properties.name}</h4>
                  <p>Risk: {selectedZone.properties.label}</p>
                  <p>Confidence: {(selectedZone.properties.confidence * 100).toFixed(0)}%</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default Home;


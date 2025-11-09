import { configureStore } from '@reduxjs/toolkit';
import authReducer from '@/features/auth/authSlice';
import zonesReducer from '@/features/zones/zonesSlice';
import reportsReducer from '@/features/reports/reportsSlice';
import alertsReducer from '@/features/alerts/alertsSlice';
import settingsReducer from '@/features/settings/settingsSlice';

export const store = configureStore({
  reducer: {
    auth: authReducer,
    zones: zonesReducer,
    reports: reportsReducer,
    alerts: alertsReducer,
    settings: settingsReducer,
  },
});

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;


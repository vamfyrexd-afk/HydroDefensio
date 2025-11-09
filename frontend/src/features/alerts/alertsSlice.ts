import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { alertsAPI } from '@/lib/api';

interface Alert {
  id: number;
  title: string;
  message: string;
  zone_id: number | null;
  severity: string;
  created_at: string;
}

interface AlertsState {
  alerts: Alert[];
  loading: boolean;
  error: string | null;
}

const initialState: AlertsState = {
  alerts: [],
  loading: false,
  error: null,
};

export const fetchAlerts = createAsyncThunk('alerts/fetch', async () => {
  const response = await alertsAPI.list();
  return response.data;
});

export const createAlert = createAsyncThunk(
  'alerts/create',
  async (data: any) => {
    const response = await alertsAPI.create(data);
    return response.data;
  }
);

const alertsSlice = createSlice({
  name: 'alerts',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchAlerts.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchAlerts.fulfilled, (state, action) => {
        state.loading = false;
        state.alerts = action.payload;
      })
      .addCase(fetchAlerts.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message || 'Failed to fetch alerts';
      })
      .addCase(createAlert.fulfilled, (state, action) => {
        state.alerts.unshift(action.payload);
      });
  },
});

export default alertsSlice.reducer;


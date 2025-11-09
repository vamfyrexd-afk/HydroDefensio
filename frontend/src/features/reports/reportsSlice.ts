import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { reportsAPI } from '@/lib/api';
import { queueReport } from '@/lib/db';

interface Report {
  id: number;
  user_id: number | null;
  geo_lat: number;
  geo_lng: number;
  symptoms: any;
  env: any;
  created_at: string;
}

interface ReportsState {
  reports: Report[];
  loading: boolean;
  error: string | null;
}

const initialState: ReportsState = {
  reports: [],
  loading: false,
  error: null,
};

export const createReport = createAsyncThunk(
  'reports/create',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await reportsAPI.create(data);
      return response.data;
    } catch (error: any) {
      // If offline, queue the report
      if (!navigator.onLine) {
        await queueReport(data);
        return rejectWithValue('Report queued for offline sync');
      }
      return rejectWithValue(error.response?.data?.detail || 'Failed to create report');
    }
  }
);

export const fetchReports = createAsyncThunk('reports/fetch', async () => {
  const response = await reportsAPI.list();
  return response.data;
});

const reportsSlice = createSlice({
  name: 'reports',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(createReport.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(createReport.fulfilled, (state, action) => {
        state.loading = false;
        state.reports.unshift(action.payload);
      })
      .addCase(createReport.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload as string;
      })
      .addCase(fetchReports.pending, (state) => {
        state.loading = true;
      })
      .addCase(fetchReports.fulfilled, (state, action) => {
        state.loading = false;
        state.reports = action.payload;
      })
      .addCase(fetchReports.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message || 'Failed to fetch reports';
      });
  },
});

export default reportsSlice.reducer;


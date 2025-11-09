import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { zonesAPI } from '@/lib/api';

interface ZoneFeature {
  type: string;
  geometry: any;
  properties: {
    id: number;
    name: string;
    label: string;
    confidence: number;
  };
}

interface ZonesState {
  zones: ZoneFeature[];
  loading: boolean;
  error: string | null;
}

const initialState: ZonesState = {
  zones: [],
  loading: false,
  error: null,
};

export const fetchZones = createAsyncThunk('zones/fetch', async () => {
  const response = await zonesAPI.list();
  return response.data.features;
});

const zonesSlice = createSlice({
  name: 'zones',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchZones.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchZones.fulfilled, (state, action) => {
        state.loading = false;
        state.zones = action.payload;
      })
      .addCase(fetchZones.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message || 'Failed to fetch zones';
      });
  },
});

export default zonesSlice.reducer;


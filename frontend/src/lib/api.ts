import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE || 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle 401
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// API endpoints
export const authAPI = {
  signup: (email: string, password: string) =>
    apiClient.post('/api/auth/signup', { email, password }),
  login: (email: string, password: string) =>
    apiClient.post('/api/auth/login', { email, password }),
  me: () => apiClient.get('/api/auth/me'),
  requestReset: (email: string) =>
    apiClient.post('/api/auth/request-reset', { email }),
  resetPassword: (token: string, newPassword: string) =>
    apiClient.post('/api/auth/reset', { token, new_password: newPassword }),
};

export const reportsAPI = {
  create: (data: any) => apiClient.post('/api/reports', data),
  list: (skip = 0, limit = 100) =>
    apiClient.get(`/api/reports?skip=${skip}&limit=${limit}`),
};

export const predictAPI = {
  predict: (symptoms: any, env: any) =>
    apiClient.post('/api/predict', { symptoms, env }),
};

export const zonesAPI = {
  list: () => apiClient.get('/api/zones'),
  get: (id: number) => apiClient.get(`/api/zones/${id}`),
};

export const alertsAPI = {
  list: (skip = 0, limit = 50) =>
    apiClient.get(`/api/alerts?skip=${skip}&limit=${limit}`),
  create: (data: any) => apiClient.post('/api/alerts', data),
};

export const adminAPI = {
  dashboard: () => apiClient.get('/api/admin/dashboard'),
};

export const healthAPI = {
  check: () => apiClient.get('/health'),
};


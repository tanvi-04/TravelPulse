import axios from 'axios';

const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
});

// Attach bearer token if present
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export const searchFlights = (params) =>
  api.post('/search/flights', params).then((r) => r.data);

export const getItineraries = () =>
  api.get('/itineraries/').then((r) => r.data);

export const createItinerary = (data) =>
  api.post('/itineraries/', data).then((r) => r.data);

export const deleteItinerary = (id) =>
  api.delete(`/itineraries/${id}`);

export const login = (email, password) =>
  api.post('/users/login', { email, password }).then((r) => {
    localStorage.setItem('access_token', r.data.access_token);
    return r.data;
  });

export const register = (email, password, full_name) =>
  api.post('/users/register', { email, password, full_name }).then((r) => r.data);

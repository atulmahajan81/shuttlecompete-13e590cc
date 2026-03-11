import axios from 'axios';

const api = axios.create({
  baseURL: process.env.API_BASE_URL,
  withCredentials: true,
});

api.interceptors.request.use((config) => {
  // Add logic to attach token if needed
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Add logic for token refresh or redirect on 401
    return Promise.reject(error);
  }
);

export default api;
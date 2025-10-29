// src/auth.js
import api from './api';

let currentUser = null;

// Fetch user from backend
export const fetchUser = async () => {
  try {
    const res = await api.get('/api/auth/me');
    currentUser = res.data;
    return currentUser;
  // eslint-disable-next-line no-unused-vars
  } catch (err) {
    currentUser = null; // Force logout state
    return null;
  }
};

// Login
export const login = async (email, password) => {
  await api.post('/api/auth/login', { email, password });
  return await fetchUser(); // Refresh user
};

// Register
export const register = async (email, password) => {
  await api.post('/api/auth/register', { email, password });
};

// Logout - FIXED
export const logout = async () => {
  try {
    await api.post('/api/auth/logout');
  } catch (err) {
    console.error('Logout failed:', err);
  } finally {
    currentUser = null; // CRITICAL: Clear in-memory user
  }
};

// Get current user
export const getCurrentUser = () => currentUser;
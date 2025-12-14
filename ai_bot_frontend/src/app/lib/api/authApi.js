// src/lib/api/authApi.js

import { apiCall } from "./client"; 

/**
 * Login - Authenticate user
 * @param {object} data - { email, password }
 * @returns {Promise} - { access_token, token_type }
 */
export async function login(data) {
  return apiCall("POST", "/auth/login", null, data);
}

/**
 * Fetch current user profile (protected)
 * @param {string} token - JWT token
 * @returns {Promise} - User object { id, email, username, ... }
 */
export async function fetchCurrentUser(token) {
  return apiCall("GET", "/profile/me", token);
}

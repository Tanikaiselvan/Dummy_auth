// src/lib/api/client.js

const API_URL = "http://localhost:8000";

/**
 * Generic API call function
 * @param {string} method - HTTP method (GET, POST, PUT, DELETE)
 * @param {string} endpoint - API endpoint (e.g., "/auth/login")
 * @param {string|null} token - JWT token (optional)
 * @param {object|null} data - Request body data (optional)
 * @returns {Promise} - Response JSON
 */
export async function apiCall(method, endpoint, token = null, data = null) {
  // Setup headers
  const headers = {
    "Content-Type": "application/json",
  };

  // Add Authorization header if token provided
  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  // Setup request options
  const options = {
    method,
    headers,
  };

  // Add body for POST/PUT requests
  if (data) {
    options.body = JSON.stringify(data);
  }

  try {
    // Make the API call
    const response = await fetch(`${API_URL}${endpoint}`, options);

    // Handle non-OK responses
    if (!response.ok) {
      const error = await response.json().catch(() => ({}));

      // Special handling for 401 Unauthorized
      if (response.status === 401) {
        throw new Error("UNAUTHORIZED");
      }

      // Throw error with detail from backend
      throw new Error(
        error.detail || `Request failed with status ${response.status}`
      );
    }

    // Return parsed JSON
    return await response.json();
  } catch (error) {
    // Re-throw error to be handled by caller
    throw error;
  }
}

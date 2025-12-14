import { apiCall } from "./client";

/**
 * Create a new workout
 */
export async function createWorkout(workoutData, token) {
  return apiCall("POST", "/workouts", token, workoutData);
}

/**
 * Get all workouts for the authenticated user
 */
export async function fetchWorkouts(token) {
  return apiCall("GET", "/workouts", token);
}

/**
 * Get a specific workout by ID
 */
export async function fetchWorkoutById(workoutId, token) {
  return apiCall("GET", `/workouts/${workoutId}`, token);
}

/**
 * Update a workout
 */
export async function updateWorkout(workoutId, workoutData, token) {
  return apiCall("PUT", `/workouts/${workoutId}`, token, workoutData);
}

/**
 * Delete a workout
 */
export async function deleteWorkout(workoutId, token) {
  return apiCall("DELETE", `/workouts/${workoutId}`, token);
}

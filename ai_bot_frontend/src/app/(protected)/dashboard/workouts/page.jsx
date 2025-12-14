"use client";

import { useState, useEffect } from "react";
import { useAuth } from "@/app/contexts/AuthContext";
import {
  createWorkout,
  fetchWorkouts,
  deleteWorkout,
} from "@/app/lib/api/workoutApi";

export default function WorkoutsPage() {
  const { user, token } = useAuth();

  const [workouts, setWorkouts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);

  // Form state
  const [formData, setFormData] = useState({
    workout_type: "",
    sets: "",
    reps: "",
    calories_burnt: "",
  });

  // Fetch workouts on component mount
  useEffect(() => {
    loadWorkouts();
  }, [token]);

  const loadWorkouts = async () => {
    try {
      setLoading(true);
      const data = await fetchWorkouts(token);
      setWorkouts(data);
    } catch (error) {
      console.error("Failed to fetch workouts:", error);
      alert("Failed to load workouts");
    } finally {
      setLoading(false);
    }
  };

  // Handle form input changes
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  // Handle form submission
  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      setSubmitting(true);

      // Convert strings to numbers
      const payload = {
        workout_type: formData.workout_type,
        sets: parseInt(formData.sets),
        reps: parseInt(formData.reps),
        calories_burnt: parseInt(formData.calories_burnt),
      };

      await createWorkout(payload, token);

      // Reset form
      setFormData({
        workout_type: "",
        sets: "",
        reps: "",
        calories_burnt: "",
      });

      // Reload workouts
      loadWorkouts();

      alert("Workout added successfully!");
    } catch (error) {
      console.error("Failed to create workout:", error);
      alert("Failed to add workout");
    } finally {
      setSubmitting(false);
    }
  };

  // Handle delete
  const handleDelete = async (workoutId) => {
    if (!confirm("Are you sure you want to delete this workout?")) {
      return;
    }

    try {
      await deleteWorkout(workoutId, token);
      loadWorkouts();
      alert("Workout deleted successfully!");
    } catch (error) {
      console.error("Failed to delete workout:", error);
      alert("Failed to delete workout");
    }
  };

  return (
    <div style={{ padding: "20px", maxWidth: "1200px", margin: "0 auto" }}>
      <h1>Gym Workout Tracker</h1>
      <p>Welcome, {user?.username}!</p>

      {/* Create Workout Form */}
      <div
        style={{
          backgroundColor: "#f5f5f5",
          padding: "20px",
          borderRadius: "8px",
                  marginBottom: "30px",
          color:"black"
        }}
      >
        <h2>Add New Workout</h2>
        <form onSubmit={handleSubmit}>
          <div style={{ marginBottom: "15px" }}>
            <label style={{ display: "block", marginBottom: "5px" }}>
              Workout Type:
            </label>
            <input
              type="text"
              name="workout_type"
              value={formData.workout_type}
              onChange={handleChange}
              placeholder="e.g., Push Day, Leg Day, Cardio"
              required
              style={{
                width: "100%",
                padding: "8px",
                borderRadius: "4px",
                border: "1px solid #ccc",
              }}
            />
          </div>

          <div style={{ marginBottom: "15px" }}>
            <label style={{ display: "block", marginBottom: "5px" }}>
              Sets:
            </label>
            <input
              type="number"
              name="sets"
              value={formData.sets}
              onChange={handleChange}
              placeholder="e.g., 4"
              min="1"
              required
              style={{
                width: "100%",
                padding: "8px",
                borderRadius: "4px",
                border: "1px solid #ccc",
              }}
            />
          </div>

          <div style={{ marginBottom: "15px" }}>
            <label style={{ display: "block", marginBottom: "5px" }}>
              Reps:
            </label>
            <input
              type="number"
              name="reps"
              value={formData.reps}
              onChange={handleChange}
              placeholder="e.g., 12"
              min="1"
              required
              style={{
                width: "100%",
                padding: "8px",
                borderRadius: "4px",
                border: "1px solid #ccc",
              }}
            />
          </div>

          <div style={{ marginBottom: "15px" }}>
            <label style={{ display: "block", marginBottom: "5px" }}>
              Calories Burnt:
            </label>
            <input
              type="number"
              name="calories_burnt"
              value={formData.calories_burnt}
              onChange={handleChange}
              placeholder="e.g., 300"
              min="0"
              required
              style={{
                width: "100%",
                padding: "8px",
                borderRadius: "4px",
                border: "1px solid #ccc",
              }}
            />
          </div>

          <button
            type="submit"
            disabled={submitting}
            style={{
              padding: "10px 20px",
              backgroundColor: "#007bff",
              color: "white",
              border: "none",
              borderRadius: "4px",
              cursor: submitting ? "not-allowed" : "pointer",
              opacity: submitting ? 0.6 : 1,
            }}
          >
            {submitting ? "Adding..." : "Add Workout"}
          </button>
        </form>
      </div>

      {/* Workouts List */}
      <h2>Your Workouts</h2>

      {loading ? (
        <p>Loading workouts...</p>
      ) : workouts.length === 0 ? (
        <p>No workouts yet. Add your first workout above!</p>
      ) : (
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(auto-fill, minmax(300px, 1fr))",
            gap: "20px",
          }}
        >
          {workouts.map((workout) => (
            <div
              key={workout.id}
              style={{
                backgroundColor: "white",
                border: "1px solid #ddd",
                borderRadius: "8px",
                padding: "20px",
                boxShadow: "0 2px 4px rgba(0,0,0,0.1)",
              }}
            >
              <h3 style={{ marginTop: 0, color: "#333" }}>
                {workout.workout_type}
              </h3>

              <div style={{ marginBottom: "10px" }}>
                <strong>Sets:</strong> {workout.sets}
              </div>

              <div style={{ marginBottom: "10px" }}>
                <strong>Reps:</strong> {workout.reps}
              </div>

              <div style={{ marginBottom: "10px" }}>
                <strong>Calories Burnt:</strong> {workout.calories_burnt}
              </div>

              <div
                style={{
                  fontSize: "12px",
                  color: "#666",
                  marginBottom: "15px",
                }}
              >
                Created: {new Date(workout.created_at).toLocaleDateString()}
              </div>

              <button
                onClick={() => handleDelete(workout.id)}
                style={{
                  padding: "8px 16px",
                  backgroundColor: "#dc3545",
                  color: "white",
                  border: "none",
                  borderRadius: "4px",
                  cursor: "pointer",
                }}
              >
                Delete
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List

from app.models.workout import Workout
from app.schemas.workout import WorkoutCreate, WorkoutUpdate


def create_workout(data: WorkoutCreate, user_id: int, db: Session) -> Workout:
    """
    Create a new workout for the authenticated user
    """
    new_workout = Workout(
        user_id=user_id,
        workout_type=data.workout_type,
        sets=data.sets,
        reps=data.reps,
        calories_burnt=data.calories_burnt
    )
    
    db.add(new_workout)
    db.commit()
    db.refresh(new_workout)
    
    return new_workout


def get_user_workouts(user_id: int, db: Session) -> List[Workout]:
    """
    Get all workouts for a specific user
    """
    workouts = db.query(Workout)\
        .filter(Workout.user_id == user_id)\
        .order_by(Workout.created_at.desc())\
        .all()
    
    return workouts


def get_workout_by_id(workout_id: int, user_id: int, db: Session) -> Workout:
    """
    Get a specific workout (only if it belongs to the user)
    """
    workout = db.query(Workout).filter(
        Workout.id == workout_id,
        Workout.user_id == user_id
    ).first()
    
    if not workout:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout not found or you don't have permission to access it"
        )
    
    return workout


def update_workout(workout_id: int, data: WorkoutUpdate, user_id: int, db: Session) -> Workout:
    """
    Update a workout (only if it belongs to the user)
    """
    workout = get_workout_by_id(workout_id, user_id, db)
    
    # Update only provided fields
    if data.workout_type is not None:
        workout.workout_type = data.workout_type
    if data.sets is not None:
        workout.sets = data.sets
    if data.reps is not None:
        workout.reps = data.reps
    if data.calories_burnt is not None:
        workout.calories_burnt = data.calories_burnt
    
    db.commit()
    db.refresh(workout)
    
    return workout


def delete_workout(workout_id: int, user_id: int, db: Session) -> dict:
    """
    Delete a workout (only if it belongs to the user)
    """
    workout = get_workout_by_id(workout_id, user_id, db)
    
    db.delete(workout)
    db.commit()
    
    return {"message": "Workout deleted successfully"}

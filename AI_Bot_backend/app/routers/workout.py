from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.db.db import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.workout import WorkoutCreate, WorkoutUpdate, WorkoutResponse
from app.services.workout_service import (
    create_workout,
    get_user_workouts,
    get_workout_by_id,
    update_workout,
    delete_workout
)

router = APIRouter(prefix="/workouts", tags=["workouts"])


@router.post("/", response_model=WorkoutResponse, status_code=status.HTTP_201_CREATED)
def create_workout_endpoint(
    data: WorkoutCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new workout for the authenticated user
    """
    return create_workout(data, current_user.id, db)


@router.get("/", response_model=List[WorkoutResponse])
def get_my_workouts(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all workouts for the authenticated user
    """
    return get_user_workouts(current_user.id, db)


@router.get("/{workout_id}", response_model=WorkoutResponse)
def get_workout(
    workout_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific workout by ID (only if it belongs to the user)
    """
    return get_workout_by_id(workout_id, current_user.id, db)


@router.put("/{workout_id}", response_model=WorkoutResponse)
def update_workout_endpoint(
    workout_id: int,
    data: WorkoutUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update a workout (only if it belongs to the user)
    """
    return update_workout(workout_id, data, current_user.id, db)


@router.delete("/{workout_id}", status_code=status.HTTP_200_OK)
def delete_workout_endpoint(
    workout_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a workout (only if it belongs to the user)
    """
    return delete_workout(workout_id, current_user.id, db)

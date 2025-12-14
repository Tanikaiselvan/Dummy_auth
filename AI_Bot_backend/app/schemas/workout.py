from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class WorkoutCreate(BaseModel):
    """Schema for creating a new workout (request from frontend)"""
    workout_type: str = Field(..., min_length=1, max_length=100)
    sets: int = Field(..., ge=1)
    reps: int = Field(..., ge=1)
    calories_burnt: int = Field(..., ge=0)
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "workout_type": "Push Day",
                "sets": 4,
                "reps": 12,
                "calories_burnt": 300
            }
        }
    }


class WorkoutUpdate(BaseModel):
    """Schema for updating an existing workout (all fields optional)"""
    workout_type: Optional[str] = Field(None, min_length=1, max_length=100)
    sets: Optional[int] = Field(None, ge=1)
    reps: Optional[int] = Field(None, ge=1)
    calories_burnt: Optional[int] = Field(None, ge=0)


class WorkoutResponse(BaseModel):
    """Schema for workout response (sent to frontend)"""
    id: int
    user_id: int
    workout_type: str
    sets: int
    reps: int
    calories_burnt: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    model_config = {
        "from_attributes": True  # Allows conversion from SQLAlchemy model
    }

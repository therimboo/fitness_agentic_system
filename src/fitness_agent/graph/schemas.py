from typing import Literal, Optional

from pydantic import BaseModel, Field


class UserProfile(BaseModel):
    name: Optional[str] = Field(None, description="Client's full or first name")
    weight: Optional[float] = Field(None, description="Weight in kg")
    height: Optional[float] = Field(None, description="Height in cm as a number")
    age: Optional[int] = Field(None, description="Age in years")
    conditions: Optional[str] = Field(
        None,
        description=(
            "Any medical or physical conditions, injuries, or limitations. "
            "If the client explicitly states they have no conditions/injuries or says they are healthy, "
            "strictly output 'none'."
        ),
    )
    training_history: Optional[
        Literal["none", "beginner", "intermediate", "advanced"]
    ] = Field(None, description="Past workout experience")
    daily_activity: Optional[Literal["high", "medium", "low"]] = Field(
        None, description="General daily activity level: high, medium, or low"
    )
    goals: Optional[str] = Field(None, description="Primary fitness or health goals")


class IntakeResponse(BaseModel):
    extracted: UserProfile = Field(
        default_factory=UserProfile,
        description="Newly extracted client profile fields from the latest turn.",
    )
    reply: str = Field(
        description="Warm response asking for ONE missing field. If there is no missing field, reply with a friendly confirmation message."
    )

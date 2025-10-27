from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import Column, JSON
from sqlmodel import Field, Relationship, SQLModel


class HouseholdMember(SQLModel, table=True):
    """Family member profile with dietary restrictions and preferences."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    name: str
    allergies: list[str] = Field(
        default=[], sa_column=Column(JSON)
    )  # Critical restrictions
    dietary_preferences: list[str] = Field(
        default=[], sa_column=Column(JSON)
    )  # e.g., ["vegetarian", "vegan"]
    dislikes: str = ""  # Free-text dislikes
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: "User" = Relationship(back_populates="household_members")

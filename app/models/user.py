from datetime import datetime
from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class User(SQLModel, table=True):
    """User account model for authentication and multi-user support."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    household_members: list["HouseholdMember"] = Relationship(
        back_populates="user"
    )
    meal_plans: list["MealPlan"] = Relationship(back_populates="user")
    shopping_lists: list["ShoppingList"] = Relationship(back_populates="user")
    chat_messages: list["ChatMessage"] = Relationship(back_populates="user")

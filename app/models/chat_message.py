from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class ChatMessage(SQLModel, table=True):
    """Chat message with conversation history per user."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    meal_plan_id: Optional[UUID] = Field(
        foreign_key="mealplan.id", index=True, nullable=True, default=None
    )
    role: str  # Enum: "user", "ai"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: "User" = Relationship(back_populates="chat_messages")
    meal_plan: Optional["MealPlan"] = Relationship(back_populates="chat_messages")

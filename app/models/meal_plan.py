from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class MealPlan(SQLModel, table=True):
    """Container for meals with draft/confirmed status."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    name: str  # e.g., "Semana del 15 de enero"
    status: str = "borrador"  # Enum: "borrador" (draft), "confirmado" (confirmed)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    confirmed_at: Optional[datetime] = None

    # Relationships
    user: "User" = Relationship(back_populates="meal_plans")
    meals: list["Meal"] = Relationship(
        back_populates="meal_plan", cascade_delete=True
    )
    shopping_list: "ShoppingList" = Relationship(back_populates="meal_plan")
    chat_messages: list["ChatMessage"] = Relationship(back_populates="meal_plan")

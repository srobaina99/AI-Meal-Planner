from datetime import datetime
from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class ShoppingList(SQLModel, table=True):
    """Shopping list generated from a confirmed meal plan."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    meal_plan_id: UUID = Field(
        foreign_key="mealplan.id", unique=True, index=True
    )
    user_id: UUID = Field(foreign_key="user.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    meal_plan: "MealPlan" = Relationship(back_populates="shopping_list")
    user: "User" = Relationship(back_populates="shopping_lists")
    items: list["ShoppingListItem"] = Relationship(
        back_populates="shopping_list", cascade_delete=True
    )

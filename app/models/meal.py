from datetime import date, datetime
from uuid import UUID, uuid4

from sqlalchemy import Column, JSON
from sqlmodel import Field, Relationship, SQLModel


class Meal(SQLModel, table=True):
    """Individual meal with date, type, and ingredients."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    meal_plan_id: UUID = Field(foreign_key="mealplan.id", index=True)
    title: str  # e.g., "Tacos de Pollo"
    description: str
    scheduled_date: date  # When it will be eaten
    meal_type: str  # Enum: "desayuno", "almuerzo", "cena"
    instructions: list[str] = Field(
        default=[], sa_column=Column(JSON)
    )  # Step-by-step
    image_url: str = "/placeholder.svg"
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    meal_plan: "MealPlan" = Relationship(back_populates="meals")
    meal_ingredients: list["MealIngredient"] = Relationship(
        back_populates="meal", cascade_delete=True
    )

from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class MealIngredient(SQLModel, table=True):
    """Junction table linking meals to ingredients with quantity and unit."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    meal_id: UUID = Field(foreign_key="meal.id", index=True)
    ingredient_id: UUID = Field(foreign_key="ingredient.id", index=True)
    quantity: float  # e.g., 2.0
    unit: str  # e.g., "kg", "taza", "cucharada"
    preparation_notes: str = ""  # e.g., "picada", "en cubos", "pequeña"
    order: int = 0  # Display order

    # Relationships
    meal: "Meal" = Relationship(back_populates="meal_ingredients")
    ingredient: "Ingredient" = Relationship(back_populates="meal_ingredients")

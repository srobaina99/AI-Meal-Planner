from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import Column, JSON
from sqlmodel import Field, Relationship, SQLModel


class Ingredient(SQLModel, table=True):
    """Normalized ingredient database to prevent duplicates."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str = Field(
        unique=True, index=True
    )  # e.g., "papa", "cebolla" (Spanish names)
    category: str  # Verduras, Proteínas, Lácteos, Despensa, Especias, Frutas, Otros
    default_unit: str  # kg, unidades, taza, cucharada
    aliases: list[str] = Field(
        default=[], sa_column=Column(JSON)
    )  # e.g., ["papas", "patata", "patatas"]
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    meal_ingredients: list["MealIngredient"] = Relationship(
        back_populates="ingredient"
    )
    shopping_list_items: list["ShoppingListItem"] = Relationship(
        back_populates="ingredient"
    )

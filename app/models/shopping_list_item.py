from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class ShoppingListItem(SQLModel, table=True):
    """Consolidated ingredient in a shopping list."""

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    shopping_list_id: UUID = Field(foreign_key="shoppinglist.id", index=True)
    ingredient_id: UUID = Field(foreign_key="ingredient.id", index=True)
    consolidated_quantity: float  # Sum of all meals
    unit: str  # e.g., "kg"
    is_checked: bool = False  # Track shopping progress
    notes: str = ""  # e.g., "from 2 recipes"

    # Relationships
    shopping_list: "ShoppingList" = Relationship(back_populates="items")
    ingredient: "Ingredient" = Relationship(back_populates="shopping_list_items")

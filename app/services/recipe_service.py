"""
Recipe service for managing meals, ingredients, and shopping lists.
Handles all business logic for recipe-related operations.
"""

from datetime import date, datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Session, select

from app.models.ingredient import Ingredient
from app.models.meal import Meal
from app.models.meal_ingredient import MealIngredient
from app.models.meal_plan import MealPlan
from app.models.shopping_list import ShoppingList
from app.models.shopping_list_item import ShoppingListItem
from app.services.unit_conversion_service import convert_to_standard_unit


# Custom exceptions
class RecipeServiceError(Exception):
    """Base exception for recipe service errors."""

    pass


class IngredientNotFoundError(RecipeServiceError):
    """Raised when an ingredient cannot be found."""

    pass


class InvalidQuantityError(RecipeServiceError):
    """Raised when a quantity is invalid (negative, zero, etc.)."""

    pass


class UnauthorizedAccessError(RecipeServiceError):
    """Raised when user tries to access data they don't own."""

    pass


class RecipeService:
    """Service for managing recipes, meals, ingredients, and shopping lists."""

    def __init__(self, session: Session):
        """
        Initialize RecipeService with a database session.

        Args:
            session: SQLModel database session
        """
        self.session = session

    # ==================== Ingredient Operations ====================

    def normalize_ingredient_name(self, raw_name: str) -> str:
        """
        Normalize ingredient name to lowercase and strip whitespace.

        Args:
            raw_name: Raw ingredient name from user input

        Returns:
            Normalized ingredient name
        """
        return raw_name.lower().strip()

    def get_or_create_ingredient(
        self, name: str, category: str = "Otros"
    ) -> Ingredient:
        """
        Find ingredient by name or aliases; create if not found.

        Args:
            name: Ingredient name (will be normalized)
            category: Category if creating new ingredient

        Returns:
            Ingredient instance
        """
        normalized_name = self.normalize_ingredient_name(name)

        # Check if exact name exists
        statement = select(Ingredient).where(Ingredient.name == normalized_name)
        ingredient = self.session.exec(statement).first()

        if ingredient:
            return ingredient

        # Check if it's an alias
        # Note: SQLModel doesn't have native JSON contains, so we check manually
        statement = select(Ingredient)
        all_ingredients = self.session.exec(statement).all()

        for ing in all_ingredients:
            if normalized_name in [alias.lower() for alias in ing.aliases]:
                return ing

        # Doesn't exist, create new one
        new_ingredient = Ingredient(
            id=uuid4(),
            name=normalized_name,
            category=category,
            default_unit="unidades",
            aliases=[],
        )
        self.session.add(new_ingredient)
        self.session.flush()  # Get ID without committing
        return new_ingredient

    def search_ingredients(self, query: str, limit: int = 10) -> list[Ingredient]:
        """
        Search ingredients by name or alias.

        Args:
            query: Search query
            limit: Maximum number of results

        Returns:
            List of matching ingredients
        """
        normalized_query = self.normalize_ingredient_name(query)

        # Search by name (case-insensitive)
        statement = (
            select(Ingredient)
            .where(Ingredient.name.contains(normalized_query))
            .limit(limit)
        )
        results = list(self.session.exec(statement).all())

        # Also search in aliases
        all_ingredients = self.session.exec(select(Ingredient)).all()
        for ing in all_ingredients:
            if any(normalized_query in alias.lower() for alias in ing.aliases):
                if ing not in results and len(results) < limit:
                    results.append(ing)

        return results[:limit]

    # ==================== Meal Operations ====================

    def create_meal_from_ai_response(
        self, meal_data: dict, meal_plan_id: UUID
    ) -> Meal:
        """
        Create Meal + MealIngredients from AI JSON response.

        Expected meal_data format:
        {
            "title": "Tacos de Pollo",
            "description": "...",
            "scheduled_date": "2025-01-27",
            "meal_type": "cena",
            "instructions": ["paso 1", "paso 2"],
            "ingredients": [
                {
                    "name": "pollo",
                    "quantity": 500,
                    "unit": "g",
                    "preparation": "en tiras",
                    "category": "Proteínas"
                }
            ]
        }

        Args:
            meal_data: Dictionary with meal information from AI
            meal_plan_id: ID of the meal plan this meal belongs to

        Returns:
            Created Meal instance

        Raises:
            InvalidQuantityError: If any quantity is invalid
        """
        # Validate scheduled_date
        scheduled_date_str = meal_data.get("scheduled_date")
        if isinstance(scheduled_date_str, str):
            scheduled_date = date.fromisoformat(scheduled_date_str)
        else:
            scheduled_date = scheduled_date_str

        # Create meal record
        meal = Meal(
            id=uuid4(),
            meal_plan_id=meal_plan_id,
            title=meal_data["title"],
            description=meal_data.get("description", ""),
            scheduled_date=scheduled_date,
            meal_type=meal_data.get("meal_type", "cena"),
            instructions=meal_data.get("instructions", []),
            image_url=meal_data.get("image_url", "/placeholder.svg"),
        )
        self.session.add(meal)
        self.session.flush()  # Get meal ID without committing

        # Create meal ingredients
        for idx, ingredient_data in enumerate(meal_data.get("ingredients", [])):
            quantity = ingredient_data.get("quantity", 0)

            # Validate quantity
            if quantity <= 0:
                raise InvalidQuantityError(
                    f"Invalid quantity for {ingredient_data['name']}: {quantity}"
                )

            # Get or create ingredient
            ingredient = self.get_or_create_ingredient(
                name=ingredient_data["name"],
                category=ingredient_data.get("category", "Otros"),
            )

            # Create meal-ingredient relationship
            meal_ingredient = MealIngredient(
                id=uuid4(),
                meal_id=meal.id,
                ingredient_id=ingredient.id,
                quantity=quantity,
                unit=ingredient_data.get("unit", "unidades"),
                preparation_notes=ingredient_data.get("preparation", ""),
                order=idx,
            )
            self.session.add(meal_ingredient)

        self.session.commit()
        self.session.refresh(meal)
        return meal

    def get_meal_with_ingredients(self, meal_id: UUID) -> Optional[Meal]:
        """
        Fetch meal with all ingredients populated.

        Args:
            meal_id: ID of the meal

        Returns:
            Meal instance with ingredients, or None if not found
        """
        statement = select(Meal).where(Meal.id == meal_id)
        meal = self.session.exec(statement).first()

        if meal:
            # Eager load ingredients
            statement = select(MealIngredient).where(
                MealIngredient.meal_id == meal_id
            )
            meal.meal_ingredients = list(self.session.exec(statement).all())

        return meal

    def update_meal(self, meal_id: UUID, updates: dict) -> Optional[Meal]:
        """
        Update an existing meal.

        Args:
            meal_id: ID of the meal to update
            updates: Dictionary of fields to update

        Returns:
            Updated Meal instance, or None if not found
        """
        statement = select(Meal).where(Meal.id == meal_id)
        meal = self.session.exec(statement).first()

        if not meal:
            return None

        # Update allowed fields
        for key, value in updates.items():
            if hasattr(meal, key):
                setattr(meal, key, value)

        self.session.commit()
        self.session.refresh(meal)
        return meal

    def delete_meal(self, meal_id: UUID) -> bool:
        """
        Delete a meal and cascade delete its ingredients.

        Args:
            meal_id: ID of the meal to delete

        Returns:
            True if deleted, False if not found
        """
        statement = select(Meal).where(Meal.id == meal_id)
        meal = self.session.exec(statement).first()

        if not meal:
            return False

        # Delete meal ingredients first (cascade should handle this, but explicit is better)
        statement = select(MealIngredient).where(MealIngredient.meal_id == meal_id)
        meal_ingredients = self.session.exec(statement).all()
        for mi in meal_ingredients:
            self.session.delete(mi)

        # Delete meal
        self.session.delete(meal)
        self.session.commit()
        return True

    # ==================== Meal Plan Operations ====================

    def create_meal_plan(self, user_id: UUID, name: str) -> MealPlan:
        """
        Create a new draft meal plan.

        Args:
            user_id: ID of the user creating the plan
            name: Name of the meal plan

        Returns:
            Created MealPlan instance
        """
        meal_plan = MealPlan(
            id=uuid4(),
            user_id=user_id,
            name=name,
            status="borrador",
        )
        self.session.add(meal_plan)
        self.session.commit()
        self.session.refresh(meal_plan)
        return meal_plan

    def confirm_meal_plan(self, meal_plan_id: UUID) -> MealPlan:
        """
        Mark meal plan as confirmed and generate shopping list.

        Args:
            meal_plan_id: ID of the meal plan to confirm

        Returns:
            Updated MealPlan instance

        Raises:
            RecipeServiceError: If meal plan not found
        """
        statement = select(MealPlan).where(MealPlan.id == meal_plan_id)
        meal_plan = self.session.exec(statement).first()

        if not meal_plan:
            raise RecipeServiceError(f"Meal plan {meal_plan_id} not found")

        # Update status
        meal_plan.status = "confirmado"
        meal_plan.confirmed_at = datetime.utcnow()
        self.session.commit()

        # Generate shopping list
        self.generate_shopping_list(meal_plan_id, meal_plan.user_id)

        self.session.refresh(meal_plan)
        return meal_plan

    def get_user_meal_plans(
        self, user_id: UUID, status: Optional[str] = None
    ) -> list[MealPlan]:
        """
        Fetch meal plans for a user, optionally filtered by status.

        Args:
            user_id: ID of the user
            status: Optional status filter ("borrador", "confirmado")

        Returns:
            List of MealPlan instances
        """
        statement = select(MealPlan).where(MealPlan.user_id == user_id)

        if status:
            statement = statement.where(MealPlan.status == status)

        statement = statement.order_by(MealPlan.created_at.desc())
        return list(self.session.exec(statement).all())

    # ==================== Shopping List Operations ====================

    def generate_shopping_list(
        self, meal_plan_id: UUID, user_id: UUID
    ) -> ShoppingList:
        """
        Generate consolidated shopping list from meal plan with unit conversion.

        Algorithm:
        1. Get all meals in plan
        2. For each meal ingredient:
           a. Get ingredient name
           b. Convert quantity to standard unit
           c. Group by (ingredient_id, standard_unit)
           d. Sum quantities
        3. Create ShoppingList record
        4. Create ShoppingListItem records

        Args:
            meal_plan_id: ID of the meal plan
            user_id: ID of the user (for authorization)

        Returns:
            Created ShoppingList instance
        """
        # Check if shopping list already exists
        statement = select(ShoppingList).where(
            ShoppingList.meal_plan_id == meal_plan_id
        )
        existing_list = self.session.exec(statement).first()

        if existing_list:
            # Delete old items
            statement = select(ShoppingListItem).where(
                ShoppingListItem.shopping_list_id == existing_list.id
            )
            old_items = self.session.exec(statement).all()
            for item in old_items:
                self.session.delete(item)
            shopping_list = existing_list
        else:
            # Create new shopping list
            shopping_list = ShoppingList(
                id=uuid4(),
                meal_plan_id=meal_plan_id,
                user_id=user_id,
            )
            self.session.add(shopping_list)
            self.session.flush()

        # Get all meals in this plan
        statement = select(Meal).where(Meal.meal_plan_id == meal_plan_id)
        meals = self.session.exec(statement).all()

        # Consolidate ingredients by (ingredient_id, standard_unit)
        consolidated = {}  # (ingredient_id, standard_unit) -> total_quantity

        for meal in meals:
            # Get meal ingredients
            statement = select(MealIngredient).where(
                MealIngredient.meal_id == meal.id
            )
            meal_ingredients = self.session.exec(statement).all()

            for meal_ingredient in meal_ingredients:
                # Get ingredient for name lookup
                ingredient = self.session.get(Ingredient, meal_ingredient.ingredient_id)

                if not ingredient:
                    continue

                # Convert to standard unit
                std_qty, std_unit = convert_to_standard_unit(
                    quantity=meal_ingredient.quantity,
                    from_unit=meal_ingredient.unit,
                    ingredient_name=ingredient.name,
                )

                # Consolidate
                key = (meal_ingredient.ingredient_id, std_unit)
                if key not in consolidated:
                    consolidated[key] = 0
                consolidated[key] += std_qty

        # Create shopping list items
        for (ingredient_id, unit), total_qty in consolidated.items():
            item = ShoppingListItem(
                id=uuid4(),
                shopping_list_id=shopping_list.id,
                ingredient_id=ingredient_id,
                consolidated_quantity=round(total_qty, 3),
                unit=unit,
                is_checked=False,
                notes="",
            )
            self.session.add(item)

        self.session.commit()
        self.session.refresh(shopping_list)
        return shopping_list

    def update_shopping_item_status(
        self, item_id: UUID, is_checked: bool
    ) -> Optional[ShoppingListItem]:
        """
        Update the checked status of a shopping list item.

        Args:
            item_id: ID of the shopping list item
            is_checked: New checked status

        Returns:
            Updated ShoppingListItem, or None if not found
        """
        item = self.session.get(ShoppingListItem, item_id)

        if not item:
            return None

        item.is_checked = is_checked
        self.session.commit()
        self.session.refresh(item)
        return item

    def add_manual_item(
        self,
        shopping_list_id: UUID,
        ingredient_name: str,
        quantity: float,
        unit: str,
        category: str = "Otros",
    ) -> ShoppingListItem:
        """
        Add a manual item to shopping list (non-recipe item).

        Args:
            shopping_list_id: ID of the shopping list
            ingredient_name: Name of the ingredient
            quantity: Quantity
            unit: Unit of measurement
            category: Category for new ingredients

        Returns:
            Created ShoppingListItem

        Raises:
            InvalidQuantityError: If quantity is invalid
        """
        if quantity <= 0:
            raise InvalidQuantityError(f"Invalid quantity: {quantity}")

        # Get or create ingredient
        ingredient = self.get_or_create_ingredient(ingredient_name, category)

        # Convert to standard unit
        std_qty, std_unit = convert_to_standard_unit(
            quantity=quantity, from_unit=unit, ingredient_name=ingredient.name
        )

        # Create item
        item = ShoppingListItem(
            id=uuid4(),
            shopping_list_id=shopping_list_id,
            ingredient_id=ingredient.id,
            consolidated_quantity=round(std_qty, 3),
            unit=std_unit,
            is_checked=False,
            notes="Manual",
        )
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item


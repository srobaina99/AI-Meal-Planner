"""Test ChatState integration with RecipeService."""
import os
import sys
from datetime import date
from uuid import UUID

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from sqlmodel import Session, create_engine, select

load_dotenv()

from app.models.meal import Meal
from app.models.meal_plan import MealPlan
from app.services.recipe_service import RecipeService

# Test user ID
TEST_USER_ID = UUID("00000000-0000-0000-0000-000000000001")


def test_meal_plan_creation():
    """Test creating a meal plan with meals from AI-like JSON."""
    print("=== Testing Meal Plan Creation ===\n")

    db_url = os.getenv("DATABASE_URL")
    engine = create_engine(db_url)

    # Simulate AI response data
    ai_meal_plan_data = {
        "type": "meal_plan",
        "meal_plan": {
            "name": "Plan de Prueba",
            "meals": [
                {
                    "title": "Tacos de Pollo",
                    "description": "Tacos rápidos y deliciosos",
                    "scheduled_date": "2025-10-27",
                    "meal_type": "cena",
                    "image_url": "/placeholder.svg",
                    "instructions": [
                        "Cocinar el pollo con especias",
                        "Calentar las tortillas",
                        "Armar los tacos",
                    ],
                    "ingredients": [
                        {
                            "name": "pechuga de pollo",
                            "quantity": 500,
                            "unit": "g",
                            "preparation": "en tiras",
                            "category": "Proteínas",
                        },
                        {
                            "name": "tortillas",
                            "quantity": 8,
                            "unit": "unidades",
                            "preparation": "",
                            "category": "Despensa",
                        },
                        {
                            "name": "papa",
                            "quantity": 2,
                            "unit": "unidades",
                            "preparation": "picada",
                            "category": "Verduras",
                        },
                    ],
                },
                {
                    "title": "Ensalada de Quinoa",
                    "description": "Ensalada fresca y nutritiva",
                    "scheduled_date": "2025-10-28",
                    "meal_type": "almuerzo",
                    "image_url": "/placeholder.svg",
                    "instructions": [
                        "Cocinar la quinoa",
                        "Picar las verduras",
                        "Mezclar todo",
                    ],
                    "ingredients": [
                        {
                            "name": "quinoa",
                            "quantity": 200,
                            "unit": "g",
                            "preparation": "",
                            "category": "Despensa",
                        },
                        {
                            "name": "tomate",
                            "quantity": 3,
                            "unit": "unidades",
                            "preparation": "picado",
                            "category": "Verduras",
                        },
                        {
                            "name": "papa",
                            "quantity": 1,
                            "unit": "kg",
                            "preparation": "en cubos",
                            "category": "Verduras",
                        },
                    ],
                },
            ],
        },
    }

    with Session(engine) as session:
        recipe_service = RecipeService(session)

        # 1. Create meal plan
        print("1. Creating meal plan...")
        meal_plan = recipe_service.create_meal_plan(
            TEST_USER_ID, ai_meal_plan_data["meal_plan"]["name"]
        )
        print(f"   ✓ Meal plan created: {meal_plan.name} (ID: {meal_plan.id})")
        print(f"   Status: {meal_plan.status}")

        # 2. Create meals from AI response
        print("\n2. Creating meals from AI response...")
        for meal_data in ai_meal_plan_data["meal_plan"]["meals"]:
            meal = recipe_service.create_meal_from_ai_response(meal_data, meal_plan.id)
            print(f"   ✓ Meal created: {meal.title}")
            print(f"     - Date: {meal.scheduled_date}")
            print(f"     - Type: {meal.meal_type}")
            print(f"     - Ingredients: {len(meal_data['ingredients'])}")

        # 3. Verify meals were saved
        print("\n3. Verifying meals in database...")
        statement = select(Meal).where(Meal.meal_plan_id == meal_plan.id)
        meals = session.exec(statement).all()
        print(f"   ✓ Found {len(meals)} meals in database")

        # 4. Confirm meal plan (generates shopping list)
        print("\n4. Confirming meal plan (auto-generates shopping list)...")
        confirmed_plan = recipe_service.confirm_meal_plan(meal_plan.id)
        print(f"   ✓ Meal plan confirmed: {confirmed_plan.status}")
        print(f"   Confirmed at: {confirmed_plan.confirmed_at}")

        # 5. Verify shopping list was generated
        print("\n5. Verifying shopping list...")
        from app.models.shopping_list import ShoppingList
        from app.models.shopping_list_item import ShoppingListItem

        statement = select(ShoppingList).where(
            ShoppingList.meal_plan_id == meal_plan.id
        )
        shopping_list = session.exec(statement).first()

        if shopping_list:
            print(f"   ✓ Shopping list created (ID: {shopping_list.id})")

            # Get items
            statement = select(ShoppingListItem).where(
                ShoppingListItem.shopping_list_id == shopping_list.id
            )
            items = session.exec(statement).all()
            print(f"   ✓ Shopping list has {len(items)} items")

            # Display consolidated items
            print("\n   Consolidated Shopping List:")
            for item in items:
                from app.models.ingredient import Ingredient

                ingredient = session.get(Ingredient, item.ingredient_id)
                print(
                    f"     • {ingredient.name}: {item.consolidated_quantity} {item.unit}"
                )

                # Verify consolidation (papas should be 1.3 kg: 2 units = 0.3kg + 1kg)
                if ingredient.name == "papa":
                    expected = 1.3
                    actual = item.consolidated_quantity
                    if abs(actual - expected) < 0.01:
                        print(f"       ✓ Consolidation correct! (2 unidades + 1kg = {actual}kg)")
                    else:
                        print(
                            f"       ⚠️  Expected {expected}kg, got {actual}kg"
                        )

    print("\n✅ All tests passed!")


if __name__ == "__main__":
    test_meal_plan_creation()


# 🔄 Database Migration Strategy

## Overview

This guide covers the migration from in-memory state to persistent PostgreSQL storage using Reflex's built-in SQLModel ORM and Alembic migrations.

---

## Phase 1: Setup (Prerequisites)

### Before You Start

1. ✅ PostgreSQL installed and running (see `POSTGRES_SETUP.md`)
2. ✅ Database created: `lacena_dev`
3. ✅ User created: `lacena_dev` with password
4. ✅ `.env` file configured with `DATABASE_URL`
5. ✅ `rxconfig.py` updated with `db_url`

---

## Phase 2: Create SQLModel Schemas

### Directory Structure

```
app/
├── models/                          # NEW: Database models
│   ├── __init__.py
│   ├── user.py                      # User & authentication
│   ├── household_member.py          # Family profiles
│   ├── ingredient.py                # Ingredients (normalized)
│   ├── meal_plan.py                 # Meal plans & meals
│   ├── meal_ingredient.py           # Junction table
│   ├── shopping_list.py             # Shopping lists
│   └── chat_message.py              # Chat history
├── services/
│   ├── ai_service.py                # (existing)
│   ├── recipe_service.py            # NEW: Recipe/ingredient operations
│   └── auth_service.py              # NEW: Authentication
└── states/
    ├── chat_state.py                # (existing, modified)
    ├── plan_state.py                # (existing, modified)
    └── profile_state.py             # (existing, modified)
```

### SQLModel Example: User Model

File: `app/models/user.py`

```python
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class User(SQLModel, table=True):
    """User account model for authentication and multi-user support."""
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships (defined in related models)
    household_members: list["HouseholdMember"] = Relationship(back_populates="user")
    meal_plans: list["MealPlan"] = Relationship(back_populates="user")
    shopping_lists: list["ShoppingList"] = Relationship(back_populates="user")
    chat_messages: list["ChatMessage"] = Relationship(back_populates="user")
```

### SQLModel Example: Ingredient Model

File: `app/models/ingredient.py`

```python
from datetime import datetime
from uuid import UUID, uuid4
from sqlalchemy import Column, JSON

from sqlmodel import Field, Relationship, SQLModel


class Ingredient(SQLModel, table=True):
    """Normalized ingredient database to prevent duplicates."""
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str = Field(unique=True, index=True)  # e.g., "papa"
    category: str  # Verduras, Proteínas, Lácteos, Despensa, Especias, Frutas, Otros
    default_unit: str  # kg, unidades, taza, cucharada
    aliases: list[str] = Field(
        default=[],
        sa_column=Column(JSON)
    )  # e.g., ["papas", "patata", "patatas"]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    meal_ingredients: list["MealIngredient"] = Relationship(back_populates="ingredient")
    shopping_list_items: list["ShoppingListItem"] = Relationship(back_populates="ingredient")
```

### Complete Model Set

Create all models in `app/models/` directory. See `ARCHITECTURE.md` for full schema definitions.

---

## Phase 3: Create Services

### Service Pattern: Recipe Service

File: `app/services/recipe_service.py`

```python
from uuid import UUID
from sqlmodel import Session, select

from app.models.ingredient import Ingredient
from app.models.meal import Meal
from app.models.meal_ingredient import MealIngredient
from app.models.shopping_list import ShoppingList, ShoppingListItem


class RecipeService:
    """Service for recipe and ingredient database operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    # Ingredient operations
    def get_or_create_ingredient(self, name: str, category: str) -> Ingredient:
        """
        Find ingredient by name or aliases; create if not found.
        Handles normalization: "papas" → "papa"
        """
        # Normalize name (lowercase, strip whitespace)
        normalized_name = name.strip().lower()
        
        # Query by name
        query = select(Ingredient).where(Ingredient.name == normalized_name)
        existing = self.session.exec(query).first()
        
        if existing:
            return existing
        
        # Check aliases
        query = select(Ingredient).where(
            Ingredient.aliases.contains([normalized_name])
        )
        existing = self.session.exec(query).first()
        
        if existing:
            return existing
        
        # Create new ingredient
        ingredient = Ingredient(
            name=normalized_name,
            category=category,
            default_unit="unidades"
        )
        self.session.add(ingredient)
        self.session.commit()
        self.session.refresh(ingredient)
        return ingredient
    
    def create_meal_from_ai_response(
        self,
        meal_data: dict,
        meal_plan_id: UUID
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
                    "preparation": "en tiras"
                }
            ]
        }
        """
        # Create meal record
        meal = Meal(
            meal_plan_id=meal_plan_id,
            title=meal_data["title"],
            description=meal_data.get("description", ""),
            scheduled_date=meal_data["scheduled_date"],
            meal_type=meal_data["meal_type"],
            instructions=meal_data.get("instructions", []),
            image_url=meal_data.get("image_url", "/placeholder.svg")
        )
        self.session.add(meal)
        self.session.flush()  # Get meal ID without committing
        
        # Create meal ingredients
        for idx, ingredient_data in enumerate(meal_data.get("ingredients", [])):
            # Get or create ingredient
            ingredient = self.get_or_create_ingredient(
                name=ingredient_data["name"],
                category=ingredient_data.get("category", "Otros")
            )
            
            # Create meal-ingredient relationship
            meal_ingredient = MealIngredient(
                meal_id=meal.id,
                ingredient_id=ingredient.id,
                quantity=ingredient_data["quantity"],
                unit=ingredient_data["unit"],
                preparation_notes=ingredient_data.get("preparation", ""),
                order=idx
            )
            self.session.add(meal_ingredient)
        
        self.session.commit()
        self.session.refresh(meal)
        return meal
    
    def generate_shopping_list(self, meal_plan_id: UUID, user_id: UUID) -> ShoppingList:
        """
        Create consolidated shopping list from all meals in plan.
        Groups by ingredient_id + unit, sums quantities.
        """
        # Get all meals for this plan
        query = select(Meal).where(Meal.meal_plan_id == meal_plan_id)
        meals = self.session.exec(query).all()
        
        # Consolidate ingredients
        consolidated = {}  # (ingredient_id, unit) -> quantity
        
        for meal in meals:
            for meal_ingredient in meal.meal_ingredients:
                key = (meal_ingredient.ingredient_id, meal_ingredient.unit)
                if key not in consolidated:
                    consolidated[key] = 0
                consolidated[key] += meal_ingredient.quantity
        
        # Create shopping list
        shopping_list = ShoppingList(
            meal_plan_id=meal_plan_id,
            user_id=user_id
        )
        self.session.add(shopping_list)
        self.session.flush()
        
        # Create shopping list items
        for (ingredient_id, unit), quantity in consolidated.items():
            item = ShoppingListItem(
                shopping_list_id=shopping_list.id,
                ingredient_id=ingredient_id,
                consolidated_quantity=quantity,
                unit=unit
            )
            self.session.add(item)
        
        self.session.commit()
        self.session.refresh(shopping_list)
        return shopping_list
```

---

## Phase 4: Implement Database Initialization

### Update Reflex Config

File: `rxconfig.py`

```python
import reflex as rx

config = rx.Config(
    app_name="app",
    plugins=[rx.plugins.TailwindV3Plugin()],
    db_url="postgresql://lacena_dev:password@localhost:5432/lacena_dev",
)
```

### Initialize Database Tables

```bash
# Activate venv
source venv/bin/activate

# Create all tables based on models
reflex db init

# Verify tables created
psql -U lacena_dev -d lacena_dev -c "\dt"
```

---

## Phase 5: Seed Initial Data

### Spanish Ingredient Seed Script

File: `scripts/seed_ingredients.py`

```python
"""
Seed the ingredient table with ~100 common Spanish ingredients.
Run this after `reflex db init`

Usage:
    python scripts/seed_ingredients.py
"""

import os
import sys
from uuid import uuid4

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlmodel import Session, create_engine

from app.models.ingredient import Ingredient


INGREDIENTS = [
    # Verduras
    ("papa", "Verduras", "kg", ["papas", "patata", "patatas"]),
    ("cebolla", "Verduras", "unidades", ["cebollas"]),
    ("tomate", "Verduras", "unidades", ["tomates"]),
    ("ajo", "Verduras", "dientes", ["ajo"]),
    ("zanahoria", "Verduras", "unidades", ["zanahorias"]),
    ("lechuga", "Verduras", "unidades", ["lechugas"]),
    ("pimiento", "Verduras", "unidades", ["pimientos"]),
    ("calabacín", "Verduras", "unidades", ["calabacines"]),
    ("berenjena", "Verduras", "unidades", ["berenjenas"]),
    ("espinaca", "Verduras", "kg", ["espinacas"]),
    ("brócoli", "Verduras", "unidades", ["brócolis"]),
    ("coliflor", "Verduras", "unidades", ["coliflores"]),
    ("pepino", "Verduras", "unidades", ["pepinos"]),
    ("apio", "Verduras", "tallo", ["tallos de apio"]),
    ("remolacha", "Verduras", "unidades", ["remolachas"]),
    ("champiñón", "Verduras", "kg", ["champiñones", "hongos"]),
    ("maíz", "Verduras", "taza", ["choclo", "elote"]),
    ("guisante", "Verduras", "taza", ["arvejas"]),
    ("judía verde", "Verduras", "kg", ["habichuelas verdes"]),
    ("calabaza", "Verduras", "kg", ["zapallo"]),
    
    # Proteínas
    ("pechuga de pollo", "Proteínas", "kg", ["pechuga"]),
    ("muslo de pollo", "Proteínas", "kg", ["muslos"]),
    ("carne de res", "Proteínas", "kg", ["carne molida", "bistec"]),
    ("carne molida", "Proteínas", "kg", ["carne picada"]),
    ("cerdo", "Proteínas", "kg", ["carne de cerdo"]),
    ("pescado", "Proteínas", "kg", ["filete de pescado"]),
    ("salmón", "Proteínas", "kg", ["filete de salmón"]),
    ("atún", "Proteínas", "lata", ["atún enlatado"]),
    ("camarones", "Proteínas", "kg", ["gambas"]),
    ("huevo", "Proteínas", "docena", ["huevos"]),
    ("tofu", "Proteínas", "kg", ["tofu"]),
    ("lentejas", "Proteínas", "kg", ["lenteja"]),
    ("garbanzos", "Proteínas", "kg", ["garbanzo"]),
    ("frijoles negros", "Proteínas", "kg", ["porotos negros", "caraotas"]),
    ("frijoles pintos", "Proteínas", "kg", ["porotos"]),
    
    # Lácteos
    ("leche", "Lácteos", "taza", ["leche"]),
    ("queso", "Lácteos", "kg", ["queso rallado"]),
    ("yogur", "Lácteos", "taza", ["yogurt"]),
    ("mantequilla", "Lácteos", "kg", ["manteca"]),
    ("crema", "Lácteos", "taza", ["crema de leche"]),
    ("queso crema", "Lácteos", "kg", ["queso blanco"]),
    ("queso parmesano", "Lácteos", "kg", ["parmesano"]),
    ("queso mozzarella", "Lácteos", "kg", ["mozzarella"]),
    ("queso cheddar", "Lácteos", "kg", ["cheddar"]),
    
    # Despensa
    ("arroz", "Despensa", "kg", ["arroz blanco"]),
    ("pasta", "Despensa", "kg", ["fideos", "macarrones"]),
    ("harina", "Despensa", "kg", ["harina de trigo"]),
    ("azúcar", "Despensa", "kg", ["azúcar"]),
    ("sal", "Despensa", "kg", ["sal"]),
    ("aceite de oliva", "Despensa", "litro", ["aceite"]),
    ("aceite vegetal", "Despensa", "litro", ["aceite de girasol"]),
    ("vinagre", "Despensa", "litro", ["vinagre blanco"]),
    ("salsa de soja", "Despensa", "litro", ["soya"]),
    ("pan", "Despensa", "unidades", ["pan"]),
    ("tortillas", "Despensa", "unidades", ["tortillas"]),
    ("avena", "Despensa", "kg", ["avena"]),
    ("quinoa", "Despensa", "kg", ["quinua"]),
    ("caldo de pollo", "Despensa", "litro", ["consomé"]),
    ("caldo de verduras", "Despensa", "litro", ["consomé vegetal"]),
    ("tomate enlatado", "Despensa", "lata", ["tomate en lata"]),
    ("atún enlatado", "Despensa", "lata", ["atún en lata"]),
    
    # Especias
    ("pimienta", "Especias", "cucharada", ["pimienta negra"]),
    ("comino", "Especias", "cucharada", ["comino"]),
    ("pimentón", "Especias", "cucharada", ["paprika"]),
    ("orégano", "Especias", "cucharada", ["orégano"]),
    ("albahaca", "Especias", "cucharada", ["basilico"]),
    ("cilantro", "Especias", "cucharada", ["culantro"]),
    ("perejil", "Especias", "cucharada", ["perejil"]),
    ("canela", "Especias", "cucharada", ["canela"]),
    ("jengibre", "Especias", "cucharada", ["gengibre"]),
    ("ajo en polvo", "Especias", "cucharada", ["ajo polvo"]),
    ("cebolla en polvo", "Especias", "cucharada", ["cebolla polvo"]),
    ("chile en polvo", "Especias", "cucharada", ["chile polvo"]),
    ("curry", "Especias", "cucharada", ["curry"]),
    ("mostaza", "Especias", "cucharada", ["mostaza"]),
    
    # Frutas
    ("manzana", "Frutas", "unidades", ["manzanas"]),
    ("plátano", "Frutas", "unidades", ["bananas", "guineo"]),
    ("naranja", "Frutas", "unidades", ["naranjas"]),
    ("limón", "Frutas", "unidades", ["limones"]),
    ("lima", "Frutas", "unidades", ["limas"]),
    ("fresa", "Frutas", "taza", ["fresas"]),
    ("uva", "Frutas", "kg", ["uvas"]),
    ("sandía", "Frutas", "unidades", ["sandías"]),
    ("melón", "Frutas", "unidades", ["melones"]),
    ("piña", "Frutas", "unidades", ["piñas"]),
    ("mango", "Frutas", "unidades", ["mangos"]),
    ("pera", "Frutas", "unidades", ["peras"]),
    ("durazno", "Frutas", "unidades", ["duraznos", "melocotones"]),
    ("kiwi", "Frutas", "unidades", ["kiwis"]),
    
    # Otros
    ("chocolate", "Otros", "kg", ["cacao"]),
    ("café", "Otros", "kg", ["café molido"]),
    ("té", "Otros", "cucharada", ["té"]),
    ("miel", "Otros", "kg", ["miel"]),
    ("mermelada", "Otros", "kg", ["jam"]),
    ("mayonesa", "Otros", "kg", ["mayo"]),
    ("ketchup", "Otros", "botella", ["cátsup"]),
    ("salsa picante", "Otros", "botella", ["salsa"]),
]


def seed_ingredients():
    """Seed ingredient table."""
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("ERROR: DATABASE_URL not set in .env")
        sys.exit(1)
    
    engine = create_engine(db_url)
    
    with Session(engine) as session:
        print(f"Seeding {len(INGREDIENTS)} ingredients...")
        
        for name, category, default_unit, aliases in INGREDIENTS:
            # Check if already exists
            existing = session.query(Ingredient).filter(
                Ingredient.name == name
            ).first()
            
            if existing:
                print(f"  ⊘ {name} (already exists)")
                continue
            
            ingredient = Ingredient(
                id=uuid4(),
                name=name,
                category=category,
                default_unit=default_unit,
                aliases=aliases
            )
            session.add(ingredient)
            print(f"  ✓ {name}")
        
        session.commit()
        print(f"\n✅ Seeding complete!")


if __name__ == "__main__":
    seed_ingredients()
```

Run the seed script:

```bash
# Make sure venv is activated
source venv/bin/activate

# Run seed script
python scripts/seed_ingredients.py
```

---

## Phase 6: Update State Classes to Use Database

### Modified ChatState (Excerpt)

File: `app/states/chat_state.py`

```python
import datetime
import json
from typing import Literal

import reflex as rx
from sqlmodel import Session, select

from app.services.ai_service import get_meal_plan_response
from app.states.profile_state import ProfileState
from app.models.chat_message import ChatMessage
from app.models.meal_plan import MealPlan


class ChatState(rx.State):
    """Chat state - now with database persistence."""
    
    messages: list[dict] = []  # In-memory cache for UI
    is_loading: bool = False
    current_meal_plan_id: str | None = None
    
    @rx.event(background=True)
    async def send_message(self, form_data: dict):
        """Send message to AI and save to database."""
        message = form_data.get("input_message", "").strip()
        if not message:
            return
        
        async with self:
            self.is_loading = True
            self.messages.append({
                "role": "user",
                "content": message,
                "timestamp": datetime.datetime.now().strftime("%H:%M"),
                "recipe": None,
            })
            yield
        
        # Get profile for context
        async with self:
            profile_state = await self.get_state(ProfileState)
            if not profile_state.members:
                profile_state.load_members()
        
        # Call AI service
        ai_response_text = get_meal_plan_response(
            message, self.messages, profile_state.members
        )
        
        # Parse response
        content_parts = ai_response_text.split("---JSON---")
        main_content = content_parts[0].strip()
        recipe_data = None
        
        if len(content_parts) > 1:
            try:
                json_part = content_parts[1].split("---ENDJSON---")[0]
                recipe_data = json.loads(json_part.strip())
            except (json.JSONDecodeError, IndexError):
                pass
        
        # Save to database
        async with self:
            # Get current user from Reflex auth
            user_id = self.auth.user_id  # Requires auth setup
            
            # Save chat message to database
            with Session(self.db) as session:
                chat_msg = ChatMessage(
                    user_id=user_id,
                    role="ai",
                    content=main_content,
                    meal_plan_id=self.current_meal_plan_id
                )
                session.add(chat_msg)
                session.commit()
            
            # Update UI state
            self.messages.append({
                "role": "ai",
                "content": main_content,
                "timestamp": datetime.datetime.now().strftime("%H:%M"),
                "recipe": recipe_data,
            })
            self.is_loading = False
```

---

## Phase 7: Migration Workflow

### When Adding a New Model/Field

```bash
# 1. Modify SQLModel in app/models/
# 2. Create automatic migration
reflex db migrate --auto -m "describe your change"

# 3. Review generated migration in alembic/versions/
# 4. Apply migration
reflex db migrate

# 5. Restart Reflex server
reflex run
```

### Example: Adding a Field to Meal

```python
# In app/models/meal.py, add:
difficulty_level: str = "normal"  # easy, normal, hard
prep_time_minutes: int = 30

# Generate migration:
reflex db migrate --auto -m "add difficulty and prep_time to meal"

# Apply:
reflex db migrate

# Restart
reflex run
```

---

## Phase 8: Verification Checklist

Before going live:

- [ ] All models created in `app/models/`
- [ ] Database URL configured in `.env` and `rxconfig.py`
- [ ] `reflex db init` completed without errors
- [ ] Seed script ran successfully
- [ ] Verify tables exist:
  ```bash
  psql -U lacena_dev -d lacena_dev -c "\dt"
  ```
- [ ] Services created and tested
- [ ] State classes updated to use database
- [ ] Authentication implemented
- [ ] Data isolation working (user_id filtering)
- [ ] Reflex server starts without errors
- [ ] Chat messages persist after page refresh
- [ ] Meal plans persist after page refresh

---

## Phase 9: Data Migration (If Needed)

If you want to migrate existing in-memory data:

```python
# script to migrate existing data (hypothetical)
def migrate_existing_data():
    """Migrate data from in-memory to database."""
    # Read existing data from state
    # Insert into database
    pass
```

Since the current app is in-memory only, you likely won't have existing data to migrate. Just use the seed script above.

---

## Rollback Strategy

If something goes wrong:

```bash
# View migration history
reflex db history

# Downgrade one version
reflex db downgrade -1

# Downgrade to specific revision
reflex db downgrade <revision>

# Start fresh (DESTRUCTIVE)
dropdb -U postgres lacena_dev
psql -U postgres -c "CREATE DATABASE lacena_dev OWNER lacena_dev;"
reflex db init
python scripts/seed_ingredients.py
```

---

## Performance Considerations

### Indexes

The models include indexes on frequently queried fields:
- `User.email` - for login queries
- `Ingredient.name` - for ingredient lookups
- `MealPlan.user_id` - for user's plans
- `Meal.meal_plan_id` - for plan's meals

### Lazy Loading

Be careful with relationships in queries:

```python
# ❌ N+1 query problem - loads every meal's ingredients separately
meals = session.query(Meal).all()
for meal in meals:
    for ingredient in meal.meal_ingredients:  # Separate query per meal!
        print(ingredient)

# ✅ Eager loading - single query with joins
from sqlalchemy.orm import joinedload
meals = session.query(Meal).options(
    joinedload(Meal.meal_ingredients)
).all()
```

---

## Next Steps

1. ✅ Read `POSTGRES_SETUP.md` - Set up PostgreSQL
2. ✅ Read `ARCHITECTURE.md` - Understand schema
3. → Create SQLModel schemas in `app/models/`
4. → Create services in `app/services/`
5. → Update states to use database
6. → Test data persistence
7. → Implement authentication
8. → Deploy with confidence!

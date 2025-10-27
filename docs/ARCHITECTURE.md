# 🏗️ Lacena AI Meal Planner - Architecture

## Table of Contents

1. [System Architecture](#system-architecture)
2. [Database Schema](#database-schema)
3. [Service Layer](#service-layer)
4. [State Management](#state-management)
5. [Feature Mapping](#feature-mapping)
6. [Authentication & Multi-User](#authentication--multi-user)
7. [Data Flow Examples](#data-flow-examples)
8. [Gaps & Future Considerations](#gaps--future-considerations)

---

## System Architecture

### High-Level 3-Tier Design

```
┌─────────────────────────────────────────────────────────┐
│           PRESENTATION LAYER                            │
│  (UI Components - Reflex React Components)              │
├─────────────────────────────────────────────────────────┤
│  • chat.py - Chat interface with message bubbles        │
│  • dashboard.py - Weekly meal calendar grid             │
│  • profile.py - Family member management                │
│  • shopping.py - Categorized shopping list              │
│  • recipe_details.py - Full recipe view                 │
│  • navbar.py - Navigation                               │
└─────────────────┬───────────────────────────────────────┘
                  │ Event handlers trigger
                  ↓
┌─────────────────────────────────────────────────────────┐
│        BUSINESS LOGIC LAYER                             │
│  (State Classes & Services)                             │
├─────────────────────────────────────────────────────────┤
│  State Classes (Event Routing):                         │
│  • ChatState - Message management, AI interaction       │
│  • PlanState - Meal plan CRUD, shopping list gen        │
│  • ProfileState - Family member management              │
│                                                          │
│  Services (Business Rules & Data Operations):           │
│  • ai_service.py - Google Gemini API integration        │
│  • recipe_service.py - Recipe/Ingredient CRUD           │
│  • auth_service.py - User authentication                │
└─────────────────┬───────────────────────────────────────┘
                  │ Query/Persist
                  ↓
┌─────────────────────────────────────────────────────────┐
│              DATA LAYER                                 │
│  (PostgreSQL Database via SQLModel ORM)                 │
├─────────────────────────────────────────────────────────┤
│  Tables:                                                 │
│  • users - Authentication & user accounts               │
│  • household_members - Family member profiles           │
│  • ingredients - Normalized ingredient database         │
│  • meal_plans - Plan containers (draft/confirmed)       │
│  • meals - Individual meals with dates                  │
│  • meal_ingredients - Junction table (quantity/unit)    │
│  • shopping_lists - Generated from meal plans           │
│  • shopping_list_items - Consolidated ingredients       │
│  • chat_messages - Conversation history                 │
└─────────────────────────────────────────────────────────┘
```

### Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | Reflex 0.8.17a1 | Full-stack Python web framework, real-time reactivity |
| Backend | Python 3.12 | Application logic and business rules |
| Database | PostgreSQL 12+ | Persistent data storage, multi-user support |
| ORM | SQLModel | Type-safe database models with Pydantic validation |
| AI | Google Gemini 2.5 Flash | Meal planning intelligence |
| Auth | Reflex Auth | Built-in session management |
| Styling | Tailwind CSS v3 | UI styling via Reflex plugin |

---

## Database Schema

### Core Models & Relationships

#### 1. **User** (Authentication)
```python
class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    household_members: list["HouseholdMember"] = Relationship(back_populates="user")
    meal_plans: list["MealPlan"] = Relationship(back_populates="user")
    shopping_lists: list["ShoppingList"] = Relationship(back_populates="user")
    chat_messages: list["ChatMessage"] = Relationship(back_populates="user")
```

#### 2. **HouseholdMember** (Family Profiles)
```python
class HouseholdMember(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    name: str
    allergies: list[str] = Field(default=[], sa_column=Column(JSON))  # Critical restrictions
    dietary_preferences: list[str] = Field(default=[], sa_column=Column(JSON))  # e.g., ["vegetarian", "vegan"]
    dislikes: str = ""  # Free-text dislikes
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    user: User = Relationship(back_populates="household_members")
```

#### 3. **Ingredient** (Normalized Ingredient Database - Spanish)
```python
class Ingredient(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str = Field(unique=True, index=True)  # e.g., "papa", "cebolla"
    category: str  # Verduras, Proteínas, Lácteos, Despensa, Especias, Frutas, Otros
    default_unit: str  # "kg", "unidades", "taza", "cucharada"
    aliases: list[str] = Field(default=[], sa_column=Column(JSON))  # e.g., ["papas", "patata", "patatas"]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    meal_ingredients: list["MealIngredient"] = Relationship(back_populates="ingredient")
    shopping_list_items: list["ShoppingListItem"] = Relationship(back_populates="ingredient")
```

#### 4. **MealPlan** (Plan Container)
```python
class MealPlan(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    name: str  # e.g., "Semana del 15 de enero"
    status: str = "borrador"  # Enum: "borrador" (draft), "confirmado" (confirmed)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    confirmed_at: datetime | None = None
    
    # Relationships
    user: User = Relationship(back_populates="meal_plans")
    meals: list["Meal"] = Relationship(back_populates="meal_plan", cascade_delete=True)
    shopping_list: "ShoppingList" = Relationship(back_populates="meal_plan")
    chat_messages: list["ChatMessage"] = Relationship(back_populates="meal_plan")
```

#### 5. **Meal** (Individual Meal)
```python
class Meal(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    meal_plan_id: UUID = Field(foreign_key="mealplan.id", index=True)
    title: str  # e.g., "Tacos de Pollo"
    description: str
    scheduled_date: date  # When it will be eaten
    meal_type: str  # Enum: "desayuno", "almuerzo", "cena"
    instructions: list[str] = Field(default=[], sa_column=Column(JSON))  # Step-by-step
    image_url: str = "/placeholder.svg"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    meal_plan: MealPlan = Relationship(back_populates="meals")
    meal_ingredients: list["MealIngredient"] = Relationship(back_populates="meal", cascade_delete=True)
```

#### 6. **MealIngredient** (Junction Table - Quantity + Unit)
```python
class MealIngredient(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    meal_id: UUID = Field(foreign_key="meal.id", index=True)
    ingredient_id: UUID = Field(foreign_key="ingredient.id", index=True)
    quantity: float  # e.g., 2.0
    unit: str  # e.g., "kg", "taza", "cucharada"
    preparation_notes: str = ""  # e.g., "picada", "en cubos", "pequeña"
    order: int = 0  # Display order
    
    # Relationships
    meal: Meal = Relationship(back_populates="meal_ingredients")
    ingredient: Ingredient = Relationship(back_populates="meal_ingredients")
```

#### 7. **ShoppingList** (Generated from MealPlan)
```python
class ShoppingList(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    meal_plan_id: UUID = Field(foreign_key="mealplan.id", unique=True, index=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    meal_plan: MealPlan = Relationship(back_populates="shopping_list")
    user: User = Relationship(back_populates="shopping_lists")
    items: list["ShoppingListItem"] = Relationship(back_populates="shopping_list", cascade_delete=True)
```

#### 8. **ShoppingListItem** (Consolidated Ingredients)
```python
class ShoppingListItem(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    shopping_list_id: UUID = Field(foreign_key="shoppinglist.id", index=True)
    ingredient_id: UUID = Field(foreign_key="ingredient.id", index=True)
    consolidated_quantity: float  # Sum of all meals
    unit: str  # e.g., "kg"
    is_checked: bool = False  # Track shopping progress
    notes: str = ""  # e.g., "from 2 recipes"
    
    # Relationships
    shopping_list: ShoppingList = Relationship(back_populates="items")
    ingredient: Ingredient = Relationship(back_populates="shopping_list_items")
```

#### 9. **ChatMessage** (Conversation History)
```python
class ChatMessage(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    meal_plan_id: UUID | None = Field(foreign_key="mealplan.id", index=True, nullable=True)
    role: str  # Enum: "user", "ai"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    user: User = Relationship(back_populates="chat_messages")
    meal_plan: MealPlan | None = Relationship(back_populates="chat_messages")
```

### Spanish Ingredient Categories

- **Verduras** - Potatoes, onions, tomatoes, carrots, lettuce, peppers, etc.
- **Proteínas** - Chicken, beef, pork, fish, seafood, eggs, tofu, legumes
- **Lácteos** - Milk, cheese, yogurt, butter, cream
- **Despensa** - Rice, pasta, flour, oil, spices, canned goods
- **Especias** - Pepper, cumin, paprika, oregano, basil, cilantro, etc.
- **Frutas** - Apples, bananas, oranges, strawberries, mangos, etc.
- **Otros** - Coffee, tea, chocolate, honey, etc.

### Key Design Decisions

1. **Ingredient Normalization**: Separate table prevents duplicates ("papa" vs "papas"). Aliases field handles variations.
2. **MealIngredient Junction**: Captures quantity + unit per meal. Enables accurate consolidation in shopping lists.
3. **ShoppingList Generation**: Auto-generated from confirmed MealPlan. One list per plan.
4. **User Isolation**: All tables have `user_id` foreign key for complete data separation.
5. **JSON Fields**: Allergies, preferences, aliases, instructions stored as JSON for flexibility.

---

## Service Layer

### Current Services

#### `ai_service.py` (Google Gemini Integration)
**Responsibility**: AI meal planning through Google Gemini API

**Key Functions**:
- `get_meal_plan_response(message, history, profile)` → Generates structured meal plan JSON
- Formats household profile as system prompt context
- Parses AI-returned JSON (delimited by `---JSON---` markers)

**Input**: User message + household dietary profile
**Output**: Structured meal plan JSON with meals and ingredients

**Future Enhancement**: Update to use structured output format from AI

---

#### `recipe_service.py` (Planned - Recipe & Ingredient CRUD)
**Responsibility**: Recipe and ingredient database operations

**Key Functions**:
```python
# Ingredient operations
def get_or_create_ingredient(name: str, category: str) -> Ingredient
    """Find ingredient by name or aliases; create if not found"""

def normalize_ingredient_name(raw_name: str) -> str
    """Normalize ingredient names (handle aliases like "papas" → "papa")"""

def parse_ingredient_from_string(raw_string: str) -> dict
    """Parse "2 kg papas picadas" → {quantity: 2, unit: "kg", name: "papa", prep: "picada"}"""

# Meal operations
def create_meal_from_ai_response(meal_data: dict, meal_plan_id: UUID) -> Meal
    """Create Meal + MealIngredients from AI JSON"""

def get_meal_with_ingredients(meal_id: UUID) -> Meal
    """Fetch meal with all ingredients populated"""

# Shopping list operations
def generate_shopping_list(meal_plan_id: UUID) -> ShoppingList
    """Create consolidated shopping list from meal ingredients"""

def consolidate_ingredients(ingredients: list[MealIngredient]) -> list[ShoppingListItem]
    """Group by ingredient_id, sum quantities"""
```

---

#### `auth_service.py` (Planned - Authentication)
**Responsibility**: User registration, login, password management

**Key Functions**:
```python
def register_user(email: str, password: str) -> User
    """Create new user account"""

def authenticate_user(email: str, password: str) -> User | None
    """Validate credentials"""

def hash_password(password: str) -> str
    """Secure password hashing"""

def verify_password(plain: str, hashed: str) -> bool
    """Verify password matches hash"""
```

### Service Layer Principles

- **No UI Logic**: Services are pure business logic, completely independent of Reflex
- **Database Only**: Services are the only layer that directly accesses database
- **Testable**: Can be tested independently with mock data
- **Type-Safe**: Use TypedDict/Pydantic for validation
- **Error Handling**: Raise descriptive exceptions for state management to handle

---

## State Management

### State Classes (Event Routing & UI State)

#### 1. **ChatState**
**Responsibility**: Manage chat messages, route AI calls, parse responses

**Properties**:
- `messages: list[ChatMessage]` - Chat history
- `is_loading: bool` - Loading indicator

**Event Handlers**:
```python
@rx.event(background=True)
async def send_message(self, form_data: dict):
    """
    Flow:
    1. Add user message to state
    2. Call ai_service.get_meal_plan_response()
    3. Parse structured JSON response
    4. Extract meals and ingredients
    5. Add AI response to state
    """

@rx.event
def add_to_plan(self, recipe_data: dict):
    """Route recipe to PlanState for adding to calendar"""
```

#### 2. **PlanState**
**Responsibility**: Manage meal plans, meals, shopping lists

**Properties**:
- `current_meal_plan: MealPlan | None` - Active plan
- `weekly_plan: dict[str, list[Meal]]` - Grouped by date (for dashboard)
- `shopping_list: ShoppingList` - Current shopping list

**Event Handlers**:
```python
@rx.event
def create_meal_plan(self, name: str):
    """Create new draft MealPlan"""

@rx.event
def add_meal_to_plan(self, meal_data: dict, scheduled_date: date, meal_type: str):
    """Create Meal + MealIngredients, call recipe_service"""

@rx.event
def confirm_plan(self):
    """Mark plan as confirmed, generate shopping list"""

@rx.event
def toggle_shopping_item(self, item_id: UUID):
    """Check off ingredient from shopping list"""
```

#### 3. **ProfileState**
**Responsibility**: Manage household member profiles

**Properties**:
- `members: list[HouseholdMember]` - Family members
- `editing_member: HouseholdMember` - Form state

**Event Handlers**:
```python
@rx.event
def save_member(self, form_data: dict):
    """Create/update HouseholdMember via recipe_service"""

@rx.event
def delete_member(self, member_id: UUID):
    """Delete HouseholdMember"""
```

### State → Service → Database Flow

```
User clicks "Add to Plan"
            ↓
ChatState.add_to_plan(recipe_data)
            ↓
PlanState.add_meal_to_plan(meal_data, date, meal_type)
            ↓
recipe_service.create_meal_from_ai_response(meal_data, plan_id)
            ↓
Normalize ingredients, find/create in Ingredient table
            ↓
Create Meal record
            ↓
Create MealIngredient records (quantity, unit, prep notes)
            ↓
Update shopping_list (consolidate ingredients)
            ↓
Return to State
            ↓
State updates UI (triggers re-render)
```

---

## Feature Mapping

| Feature | Component | State | Service | Database |
|---------|-----------|-------|---------|----------|
| **AI Chat Planner** | chat.py | ChatState | ai_service | ChatMessage |
| **Meal Plan Definition** | chat.py | ChatState, PlanState | recipe_service | MealPlan, Meal |
| **Family Profiles** | profile.py | ProfileState | recipe_service | HouseholdMember |
| **Weekly Dashboard** | dashboard.py | PlanState | recipe_service | Meal, MealIngredient |
| **Shopping List** | shopping.py | PlanState | recipe_service | ShoppingList, ShoppingListItem |
| **Recipe Details** | recipe_details.py | PlanState | recipe_service | Meal, MealIngredient, Ingredient |
| **User Authentication** | (auth flow) | (Reflex Auth) | auth_service | User |

---

## Authentication & Multi-User

### User Isolation Strategy

Every data record has a `user_id` foreign key:

```python
# Only fetch data for current user
meals = db.query(Meal).join(MealPlan).filter(MealPlan.user_id == current_user.id)
```

This prevents users from seeing each other's data even if they find object IDs.

### Session Management

Reflex provides built-in session management:
- User login creates session cookie
- `rx.State` automatically includes current user context
- Redirect to `/login` if not authenticated

### Protected Routes

```python
@rx.page(on_load=check_auth)
def profile() -> rx.Component:
    """Only accessible after login"""
```

### Data Access Pattern

```python
class PlanState(rx.State):
    @property
    def current_user_id(self) -> UUID:
        return self.auth.user_id  # From Reflex auth
    
    @rx.event
    def load_meal_plans(self):
        # Automatically filtered by user
        plans = db.query(MealPlan).filter(
            MealPlan.user_id == self.current_user_id
        ).all()
```

---

## Data Flow Examples

### Flow 1: User Creates a Meal Plan

```
1. User types in chat: "Plan meals for this week"
2. ChatState.send_message() fires
3. Calls ai_service.get_meal_plan_response(message, household_profile)
4. AI returns structured JSON:
   {
     "meal_plan": {
       "name": "Semana del 27 de enero",
       "meals": [
         {
           "title": "Tacos de Pollo",
           "scheduled_date": "2025-01-27",
           "meal_type": "cena",
           "ingredients": [
             {"name": "pollo", "quantity": 500, "unit": "g", "prep": "en tiras"}
           ]
         }
       ]
     }
   }
5. ChatState parses JSON, shows meal cards
6. User clicks "Add to Plan"
7. PlanState.add_meal_to_plan() calls recipe_service
8. Service normalizes "pollo" → finds/creates Ingredient record
9. Creates Meal record linked to MealPlan
10. Creates MealIngredient record (500 g, prep: "en tiras")
11. Regenerates ShoppingList (consolidates all ingredients)
12. Dashboard updates automatically
13. Shopping list updates automatically
```

### Flow 2: Shopping List Consolidation

```
Meal 1 (Monday): 2 kg potatoes
Meal 2 (Tuesday): 1.5 kg potatoes
Meal 3 (Wednesday): needs 1 potato

Shopping List shows:
  papa - 3.5 kg + 1 unidad
```

**Implementation**:
```python
def generate_shopping_list(meal_plan_id: UUID):
    # Get all meals for this plan
    meals = db.query(Meal).filter(Meal.meal_plan_id == meal_plan_id).all()
    
    # Consolidate ingredients by ID + unit
    consolidated = {}
    for meal in meals:
        for mi in meal.meal_ingredients:
            key = (mi.ingredient_id, mi.unit)
            if key not in consolidated:
                consolidated[key] = 0
            consolidated[key] += mi.quantity
    
    # Create ShoppingListItems
    for (ingredient_id, unit), total_qty in consolidated.items():
        ShoppingListItem(
            ingredient_id=ingredient_id,
            consolidated_quantity=total_qty,
            unit=unit
        )
```

---

## Gaps & Future Considerations

### High Priority (v2)

- **Recipe Favorites & History**: Allow users to save and reuse recipes
- **Meal Plan Templates**: Save a week as a template to reuse
- **Ingredient Substitutions**: "Out of chicken? Try turkey" suggestions
- **Unit Conversion**: Auto-convert between metric/imperial
- **Nutritional Tracking**: Calorie/macro summaries per day

### Medium Priority (v3)

- **Batch Cooking**: "This recipe makes 8 servings, freeze half"
- **Prep Schedule**: "Prep chicken tonight for 3 recipes this week"
- **Cost Estimation**: Track ingredient prices, estimate weekly cost
- **Seasonal Suggestions**: Highlight in-season produce
- **Recipe Ratings**: Users rate recipes after cooking

### Low Priority (v4+)

- **Collaborative Planning**: Family votes on meals before confirming
- **Grocery Integration**: Direct links to buy ingredients
- **Meal Prep Instructions**: Video/photo tutorials
- **PWA Mobile App**: Installable on home screen
- **Offline Support**: View plans without internet
- **Export/Import**: PDF meal plans, recipe sharing

### Known Limitations

1. **No Real-Time Collaboration**: Multiple users can't edit same plan simultaneously
2. **AI Hallucination**: May suggest non-existent ingredient combinations
3. **Language Support**: Currently Spanish only
4. **No Image Generation**: Uses placeholder.svg for all recipes
5. **Single AI Model**: Can't switch between different AI providers
6. **No Inventory Management**: Doesn't track what's already at home

---

## Summary

The Lacena architecture is built on three clean layers:

1. **Presentation** (Reflex Components) - Pure UI, no logic
2. **Business Logic** (Services + State) - All rules & validation
3. **Data** (PostgreSQL + SQLModel) - Persistent multi-user storage

This separation enables:
- ✅ Easy testing (test services independently)
- ✅ Easy scaling (add database replicas, caching)
- ✅ Easy collaboration (clear ownership boundaries)
- ✅ Easy maintenance (bug fixes in one place)

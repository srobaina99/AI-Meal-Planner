# Agent Resources - Lacena AI Meal Planner

Quick reference for AI agents working on this codebase.

## Project Overview

**Lacena** - AI-powered meal planning assistant for busy families built with Reflex (pure Python web framework).

### Core Features
- **AI Chat Planner**: Conversational meal planning (Google Gemini 2.0 Flash)
- **Family Profile Management**: Dietary restrictions and food preferences
- **Weekly Meal Dashboard**: 7-day calendar view
- **Smart Shopping List**: Auto-generated, categorized grocery list
- **Recipe Details**: Full recipe views with ingredients and instructions

## Tech Stack

### Framework & Core
- **Reflex 0.8.17a1** - Full-stack Python web framework
- **Python 3.10+** (3.12 recommended)
- **SQLModel** - Database ORM (built into Reflex)
- **Tailwind CSS** - Styling via Reflex plugin

### AI & Services
- **Google Gemini 2.0 Flash** (`gemini-2.0-flash-exp`) - AI meal planning
- **google-genai SDK** - Python client for Gemini API
- **Environment**: `GOOGLE_API_KEY` required

### Development Tools
- **Ruff 0.9.1** - Linting and formatting
- **Virtual Environment** - `venv/` directory

## Design System: "Nourish"

### Colors
```python
action = "#F28482"   # Coral - Primary actions, user chat bubbles
sage = "#84A59D"     # Green - Accents (currently unused)
cream = "#FDF8F2"    # Background - Main page background
card = "#FFFCF9"     # Card background, AI chat bubbles
espresso = "#4A4442" # Text - Primary text color
```

### Tailwind Classes
```python
# Backgrounds
class_name="bg-cream"      # Page background
class_name="bg-card"       # Card/panel background
class_name="bg-action"     # Primary buttons, accents

# Text
class_name="text-espresso" # Primary text
```

### Typography
- **Headings**: Poppins (400, 500, 600, 700)
- **Body**: Inter (400, 500, 600)
- Applied via: `class_name="font-['Poppins']"` or `font-['Inter']`

## Project Architecture

### Directory Structure
```
app/
├── components/          # UI components (pure functions returning rx.Component)
│   ├── chat.py         # Chat interface with message bubbles
│   ├── dashboard.py    # Weekly meal calendar grid
│   ├── navbar.py       # Top navigation bar
│   ├── profile.py      # Family profile management
│   ├── recipe_details.py  # Full recipe view
│   └── shopping.py     # Categorized shopping list
├── services/           # Business logic (no UI)
│   └── ai_service.py   # Google Gemini API integration
├── states/             # Reflex state management
│   ├── chat_state.py   # Chat messages and AI interaction
│   ├── plan_state.py   # Weekly meal plan and shopping list
│   └── profile_state.py # Family member profiles
└── app.py              # Main app, routing, page definitions

assets/                 # Static files
├── favicon.ico
└── placeholder.svg     # Used for recipe images

rxconfig.py            # Reflex configuration
requirements.txt       # Production dependencies
requirements-dev.txt   # Development dependencies
ruff.toml             # Linter configuration
```

### State Management Pattern

**Three focused state classes:**

1. **ChatState** (`chat_state.py`)
   - Manages chat messages and AI interaction
   - Background event handler for async AI calls
   - Parses JSON recipe data from AI responses

2. **ProfileState** (`profile_state.py`)
   - CRUD operations for household members
   - Dietary restrictions: Vegetarian, Vegan, Gluten-Free, Dairy-Free, Nut Allergy
   - Dislikes (free-text)

3. **PlanState** (`plan_state.py`)
   - Weekly meal plan (dict: day -> list of recipes)
   - Shopping list generation (categorized by ingredient type)
   - Recipe details for navigation

### Component Pattern

Components are pure functions returning `rx.Component`:

```python
def my_component(data: dict) -> rx.Component:
    return rx.box(
        rx.heading(data["title"]),
        rx.text(data["description"]),
        class_name="bg-card p-6 rounded-lg"
    )
```

### Routing

Pages defined in `app/app.py`:
```python
app.add_page(index, route="/")                    # Chat interface
app.add_page(profile, route="/profile")           # Family profiles
app.add_page(dashboard, route="/dashboard")       # Weekly meal plan
app.add_page(shopping, route="/shopping")         # Shopping list
app.add_page(recipe_details, route="/recipe/[recipe_id]")  # Recipe details
```

## AI Integration

### System Prompt Strategy
- Includes full family profile context (dietary restrictions, dislikes)
- Requests structured JSON responses for recipes
- JSON format: `---JSON---` ... `---ENDJSON---` delimiters

### Recipe JSON Schema
```python
{
    "title": str,
    "description": str,
    "image_url": str,  # Always "/placeholder.svg"
    "ingredients": list[str],
    "instructions": list[str],
    "category": str  # "Produce" | "Protein" | "Dairy" | "Pantry" | "Other"
}
```

### Background Event Handler Pattern
```python
@rx.background
async def send_message(self):
    async with self:  # Lock state for updates
        user_msg = self.current_message
        self.messages.append({"role": "user", "content": user_msg})
    
    # Slow operation outside lock
    response = get_meal_plan_response(user_msg, self.messages, profile)
    
    async with self:  # Lock again to update
        self.messages.append({"role": "ai", "content": response})
```

## Common Patterns

### Conditional Rendering
```python
rx.cond(
    State.is_loading,
    rx.spinner(),
    rx.text(State.data)
)
```

### List Rendering
```python
rx.foreach(
    State.items,
    lambda item: item_component(item)
)
```

### State Updates (Lists/Dicts)
```python
# ✅ Correct: Reassign to trigger UI update
self.recipes = [*self.recipes, new_recipe]

# ❌ Wrong: Mutation doesn't trigger update
self.recipes.append(new_recipe)
```

## Development Commands

```bash
# Activate venv (ALWAYS FIRST!)
source venv/bin/activate

# Run app
reflex run

# Code quality
ruff check --fix .
ruff format .

# Add dependency
pip install package-name
pip freeze > requirements.txt
```

## Key Reflex Gotchas

1. **State mutations**: Lists/dicts need reassignment to trigger updates
2. **Conditionals**: Use `rx.cond()`, not Python `if/else` in render
3. **API calls**: Never in component render, always in event handlers
4. **Background tasks**: Use `@rx.background` for slow operations (AI, API calls)
5. **Type hints**: Required for proper state serialization

## Data Flow

1. **User Input** → Event Handler → State Update → UI Re-render
2. **AI Chat**: User message → Background handler → API call → Parse JSON → Update state → Show recipe card
3. **Add to Plan**: Recipe card button → PlanState.add_recipe() → Update weekly_plan dict → Dashboard updates
4. **Shopping List**: Weekly plan changes → PlanState.generate_shopping_list() → Categorize ingredients → Shopping page updates

## Environment Variables

Required in `.env` file:
```bash
GOOGLE_API_KEY=your_actual_api_key_here
```

Get API key: https://aistudio.google.com/apikey

## Testing Checklist

When making changes:
- [ ] Run `ruff check --fix .` and `ruff format .`
- [ ] Test with empty state (no data)
- [ ] Test with populated data
- [ ] Verify design system consistency (colors, fonts)
- [ ] Check mobile viewport (responsive design)
- [ ] Test error cases (API failures)

## Quick Reference

### Import Patterns
```python
import reflex as rx
from app.states.chat_state import ChatState
from app.components.navbar import navbar
```

### Page Template
```python
def my_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        my_content(),
        class_name="font-['Inter'] bg-cream"
    )

app.add_page(my_page, route="/my-route")
```

### Event Handler
```python
class MyState(rx.State):
    value: str = ""
    
    def update_value(self, new_val: str):
        self.value = new_val
```

### Component with State
```python
def my_input() -> rx.Component:
    return rx.input(
        value=MyState.value,
        on_change=MyState.update_value
    )
```

## Resources

- [Reflex Docs](https://reflex.dev/docs)
- [Reflex Examples](https://reflex.dev/docs/library)
- [Google Gemini API](https://ai.google.dev/docs)
- Project docs in `docs/` folder (README, best practices, commands)


# 🍽️ Lacena - AI Meal Planner

AI-powered meal planning assistant for busy families, built entirely in Python using [Reflex](https://reflex.dev).

## Quick Start

```bash
# 1. Set up environment
cp .env.example .env
# Edit .env and add your Google Gemini API key and DATABASE_URL

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up database
reflex db init
reflex db makemigrations
reflex db migrate

# 5. Seed Spanish ingredients (optional but recommended)
python scripts/seed_ingredients.py
python scripts/seed_test_user.py

# 6. Run the app
reflex run
```

Open http://localhost:3000

**Note:** See [POSTGRES_SETUP.md](docs/POSTGRES_SETUP.md) for detailed database setup instructions.

## Documentation

- **[Quick Start Guide](docs/QUICKSTART.md)** - Get running in 3 minutes
- **[Full Documentation](docs/README.md)** - Complete setup and usage guide
- **[Development Commands](docs/DEV_COMMANDS.md)** - Command reference
- **[Reflex Best Practices](docs/REFLEX_BEST_PRACTICES.md)** - Framework-specific tips

## For AI Agents

- **[Agent Resources](AGENT_RESOURCES.md)** - Technical reference for coding

## Tech Stack

- **Reflex** - Full-stack Python framework
- **Google Gemini 2.5 Flash** - AI meal planning
- **PostgreSQL** - Database for persistent storage
- **SQLModel** - ORM for database interactions
- **Python 3.10+** - Language
- **Tailwind CSS** - Styling

## Features

### 🤖 AI-Powered Meal Planning
- **Conversational Interface** - Chat with Lacena in Spanish to plan your meals
- **Context-Aware Planning** - AI considers family dietary restrictions and preferences
- **Multi-Meal Plans** - Generate complete weekly meal plans in one conversation
- **Structured Recipes** - Get detailed ingredients with quantities, units, and preparation notes

### 👨‍👩‍👧‍👦 Family Management
- **Household Profiles** - Add family members with individual preferences
- **Dietary Restrictions** - Track allergies, intolerances, and dietary requirements
- **Dislikes Tracking** - Remember what each family member doesn't like
- **Personalized Suggestions** - AI adapts recipes to accommodate everyone

### 📅 Meal Planning & Organization
- **Weekly Dashboard** - Visual 7-day meal calendar
- **Meal Scheduling** - Assign meals to specific dates and meal types (breakfast, lunch, dinner)
- **Draft & Confirmed Plans** - Review plans before finalizing
- **Recipe Details** - Full cooking instructions and ingredient lists
- **Persistent Storage** - All meal plans saved to PostgreSQL database

### 🛒 Smart Shopping Lists
- **Auto-Generation** - Shopping lists created automatically when you confirm a meal plan
- **Intelligent Consolidation** - Combines ingredients across multiple recipes
  - Example: 3kg papas + 2 unidades papas = 3.3kg papas
- **Unit Conversion** - Automatically converts between kg, g, units, cups, etc.
- **Category Organization** - Ingredients grouped by type (Produce, Proteins, Dairy, etc.)
- **Check-Off Items** - Track what you've purchased
- **Manual Additions** - Add extra items not in recipes

### 🔧 Technical Features
- **Multi-User Support** - Independent accounts with data isolation
- **Spanish Ingredient Database** - 97+ common Spanish ingredients pre-loaded
- **Ingredient Normalization** - Handles variations (papas/patatas → papa)
- **Alias Matching** - Recognizes different names for the same ingredient
- **Real-Time Updates** - Instant UI updates with Reflex state management
- **Type-Safe** - Full type hints throughout codebase

### 🎯 Current Capabilities
- ✅ Create meal plans with AI assistance
- ✅ Save meals to database with ingredients
- ✅ Generate consolidated shopping lists
- ✅ Convert units automatically (kg, g, units, etc.)
- ✅ Match ingredient aliases
- ✅ Track family dietary preferences
- ✅ View recipes with full instructions
- ✅ Organize shopping by category

### 🚧 Coming Soon
- 🔐 User authentication and login
- 📊 Meal plan history and analytics
- 🔄 Recipe modifications and substitutions
- 📱 Mobile-optimized interface
- 🌐 Multi-language support (currently Spanish)
- 📤 Export shopping lists (PDF, email)

## Project Structure

```
app/
├── components/          # UI components
├── models/              # SQLModel database schemas
├── services/            # Business logic layer
│   ├── ai_service.py           # Google Gemini integration
│   ├── recipe_service.py       # Meal & shopping list logic
│   └── unit_conversion_service.py  # Unit conversion & consolidation
├── states/              # Reflex state management
└── app.py               # Main app and routing

docs/                    # Architecture & setup documentation
scripts/                 # Database seeding & utilities
assets/                  # Static files
```

## Development

```bash
# Activate venv
source venv/bin/activate

# Run app
reflex run

# Database commands
reflex db makemigrations  # Create migration after model changes
reflex db migrate         # Apply migrations
python scripts/seed_ingredients.py  # Seed Spanish ingredients

# Code quality
ruff check --fix .
ruff format .

# Testing
python scripts/test_chatstate_integration.py  # Test meal plan creation
```

## License

[Add your license here]

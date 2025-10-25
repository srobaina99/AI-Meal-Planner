# 🍽️ Lacena - AI Meal Planner

AI-powered meal planning assistant for busy families, built entirely in Python using [Reflex](https://reflex.dev).

## Quick Start

```bash
# 1. Set up environment
cp .env.example .env
# Edit .env and add your Google Gemini API key

# 2. Activate virtual environment
source venv/bin/activate

# 3. Run the app
reflex run
```

Open http://localhost:3000

## Documentation

- **[Quick Start Guide](docs/QUICKSTART.md)** - Get running in 3 minutes
- **[Full Documentation](docs/README.md)** - Complete setup and usage guide
- **[Development Commands](docs/DEV_COMMANDS.md)** - Command reference
- **[Reflex Best Practices](docs/REFLEX_BEST_PRACTICES.md)** - Framework-specific tips

## For AI Agents

- **[Agent Resources](AGENT_RESOURCES.md)** - Technical reference for coding

## Tech Stack

- **Reflex** - Full-stack Python framework
- **Google Gemini 2.0 Flash** - AI meal planning
- **Python 3.10+** - Language
- **Tailwind CSS** - Styling

## Features

- 💬 AI Chat Planner - Conversational meal planning
- 👨‍👩‍👧‍👦 Family Profiles - Dietary restrictions and preferences
- 📅 Weekly Dashboard - 7-day meal calendar
- 🛒 Smart Shopping List - Auto-generated, categorized
- 📖 Recipe Details - Full instructions and ingredients

## Project Structure

```
app/
├── components/     # UI components
├── services/       # Business logic (AI service)
├── states/         # State management
└── app.py          # Main app and routing

docs/               # Documentation
assets/             # Static files
```

## Development

```bash
# Activate venv
source venv/bin/activate

# Run app
reflex run

# Code quality
ruff check --fix .
ruff format .
```

## License

[Add your license here]

# 🚀 Quick Start Guide

Get your AI Meal Planner running in 3 minutes!

## Prerequisites

- ✅ Python 3.10+ installed
- ✅ Git repository cloned
- ✅ Google Gemini API key ([Get one here](https://aistudio.google.com/apikey))

## Setup (First Time Only)

### Step 1: Create Your Environment File

```bash
# Copy the example
cp .env.example .env

# Edit .env and add your API key
# Replace 'your_api_key_here' with your actual Google Gemini API key
```

Your `.env` file should look like:
```
GOOGLE_API_KEY=AIzaSyC...your_actual_key_here
```

### Step 2: Activate Virtual Environment

```bash
# Activate the virtual environment
source venv/bin/activate

# You should see (venv) in your terminal prompt
```

### Step 3: Run the App

```bash
reflex run
```

That's it! Open your browser to **http://localhost:3000**

## Daily Workflow

Every time you start working:

```bash
# 1. Navigate to project directory
cd /Users/santiago/Documents/Personal/AI-Meal-Planner

# 2. Activate virtual environment
source venv/bin/activate

# 3. Start the app
reflex run
```

## Common Commands

```bash
# Start app
reflex run

# Stop app
# Press Ctrl+C

# Check code quality
ruff check .

# Fix code issues
ruff check --fix .

# Format code
ruff format .
```

## Troubleshooting

**Problem**: "Command not found: reflex"
**Solution**: Activate venv first: `source venv/bin/activate`

**Problem**: "GOOGLE_API_KEY is not set"
**Solution**: Create `.env` file with your API key (see Step 1)

**Problem**: App won't start
**Solution**: Clear cache: `rm -rf .web .states && reflex run`

## Next Steps

- 📖 Read [README.md](./README.md) for full documentation
- 🎯 Check [REFLEX_BEST_PRACTICES.md](./REFLEX_BEST_PRACTICES.md) for tips
- 🛠️ See [DEV_COMMANDS.md](./DEV_COMMANDS.md) for more commands

## Need Help?

- [Reflex Documentation](https://reflex.dev/docs)
- [Reflex Discord Community](https://discord.gg/reflex-dev)
- [Google Gemini API Docs](https://ai.google.dev/docs)

---

**Happy cooking! 🍽️**


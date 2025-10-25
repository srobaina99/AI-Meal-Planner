# 🛠️ Development Commands Reference

Quick reference for common development tasks.

## Virtual Environment

```bash
# Activate virtual environment (do this FIRST every time!)
source venv/bin/activate

# Deactivate when done
deactivate

# Verify venv is active (should show path to venv/bin/python)
which python
```

## Running the App

```bash
# Start development server (with hot reload)
reflex run

# Run on different port
reflex run --port 3001

# Stop the server
# Press Ctrl+C or:
reflex stop
```

## Code Quality

```bash
# Check for issues (doesn't modify files)
ruff check .

# Fix issues automatically
ruff check --fix .

# Format code
ruff format .

# Do everything at once
ruff check --fix . && ruff format .
```

## Dependencies

```bash
# Install production dependencies
pip install -r requirements.txt

# Install development dependencies (includes ruff)
pip install -r requirements-dev.txt

# Add a new package
pip install package-name
pip freeze > requirements.txt  # Update requirements

# Update all packages (be careful!)
pip install --upgrade -r requirements.txt
```

## Reflex Commands

```bash
# Initialize new Reflex app (already done)
reflex init

# Export static site
reflex export

# Deploy to Reflex hosting
reflex deploy

# Clear cache (if things act weird)
rm -rf .web
reflex run
```

## Git Workflow

```bash
# Check status
git status

# Stage changes
git add .

# Commit with message
git commit -m "Your message here"

# Push to remote
git push

# Create new branch
git checkout -b feature-name
```

## Troubleshooting

```bash
# Verify Python version (should be 3.10+)
python --version

# Check if venv is active
echo $VIRTUAL_ENV  # Should show path to venv

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Clear Reflex cache
rm -rf .web .states

# Check for Python syntax errors
python -m py_compile app/app.py
```

## Environment Variables

```bash
# Check if .env exists
ls -la .env

# View environment variables (don't commit this output!)
cat .env

# Copy example to create your .env
cp .env.example .env
# Then edit .env with your actual API key
```

## Quick Start Checklist

Every time you start working:

1. ✅ `cd /Users/santiago/Documents/Personal/AI-Meal-Planner`
2. ✅ `source venv/bin/activate`
3. ✅ Verify `.env` file exists with your API key
4. ✅ `reflex run`

Before committing:

1. ✅ `ruff check --fix .`
2. ✅ `ruff format .`
3. ✅ Test the app works
4. ✅ `git add .`
5. ✅ `git commit -m "Description"`


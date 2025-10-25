# 🍽️ Lacena - AI Meal Planner

An intelligent meal planning assistant for busy families, built entirely in Python using [Reflex](https://reflex.dev).

## ✨ Features

- **AI Chat Planner**: Conversational meal planning powered by Google Gemini 2.0 Flash
- **Family Profile Management**: Track dietary restrictions and food preferences for each family member
- **Weekly Meal Dashboard**: Visual calendar view of your planned meals
- **Smart Shopping List**: Auto-generated, categorized grocery list from your meal plan
- **Recipe Details**: Full recipe views with ingredients and step-by-step instructions

## 🎨 Design System

**"Nourish" Design Language**
- **Colors**: Coral (#F28482), Sage (#84A59D), Cream (#FDF8F2), Card (#FFFCF9), Espresso (#4A4442)
- **Fonts**: Poppins (headings), Inter (body text)

## 📋 Prerequisites

- **Python 3.10 or higher** (Python 3.12 recommended)
- **Google Gemini API Key** ([Get one here](https://aistudio.google.com/apikey))

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd AI-Meal-Planner
```

### 2. Create Virtual Environment

**Important**: Always use a virtual environment to avoid dependency conflicts!

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt when activated.

### 3. Install Dependencies

```bash
# Install production dependencies
pip install -r requirements.txt

# For development (includes linting tools):
pip install -r requirements-dev.txt
```

### 4. Set Up Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Google Gemini API key
# GOOGLE_API_KEY=your_actual_api_key_here
```

**Never commit your `.env` file!** It's already in `.gitignore`.

### 5. Run the Application

```bash
reflex run
```

The app will be available at `http://localhost:3000`

## 📁 Project Structure

```
AI-Meal-Planner/
├── app/
│   ├── components/          # UI components
│   │   ├── chat.py         # Chat interface
│   │   ├── dashboard.py    # Weekly meal dashboard
│   │   ├── navbar.py       # Navigation bar
│   │   ├── profile.py      # Family profile management
│   │   ├── recipe_details.py  # Recipe detail view
│   │   └── shopping.py     # Shopping list
│   ├── services/           # Business logic
│   │   └── ai_service.py   # Google Gemini AI integration
│   ├── states/             # State management
│   │   ├── chat_state.py   # Chat conversation state
│   │   ├── plan_state.py   # Meal plan state
│   │   └── profile_state.py  # Family profile state
│   └── app.py              # Main application & routing
├── assets/                 # Static assets
├── requirements.txt        # Production dependencies
├── requirements-dev.txt    # Development dependencies
├── rxconfig.py            # Reflex configuration
├── ruff.toml              # Code quality configuration
└── README.md              # This file
```

## 🛠️ Development Workflow

### Activating Virtual Environment

**Always activate your venv before working:**

```bash
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows
```

### Running the Development Server

```bash
reflex run
```

Reflex will automatically reload when you make changes to Python files.

### Code Quality

This project uses [Ruff](https://docs.astral.sh/ruff/) for linting and formatting.

```bash
# Check for issues
ruff check .

# Auto-fix issues
ruff check --fix .

# Format code
ruff format .
```

### Adding New Dependencies

```bash
# Make sure venv is activated!
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt
```

## 🧩 Key Technologies

- **[Reflex](https://reflex.dev)**: Full-stack Python web framework
- **[Google Gemini 2.0 Flash](https://ai.google.dev/)**: AI-powered meal planning
- **[SQLModel](https://sqlmodel.tiangolo.com/)**: Database ORM (built into Reflex)
- **[Tailwind CSS](https://tailwindcss.com/)**: Styling (via Reflex plugin)

## 🔑 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google Gemini API key for AI features | Yes |

## 📝 Common Tasks

### Adding a New Page

1. Create component in `app/components/`
2. Create state (if needed) in `app/states/`
3. Add route in `app/app.py`:

```python
def my_new_page() -> rx.Component:
    return rx.el.div(navbar(), my_component(), class_name="font-['Inter'] bg-cream")

app.add_page(my_new_page, route="/my-route")
```

### Modifying the AI Prompt

Edit the system prompt in `app/services/ai_service.py` in the `get_meal_plan_response()` function.

### Changing Design Colors

Update the Tailwind classes in components. Main colors:
- `bg-cream` (#FDF8F2) - Background
- `bg-card` (#FFFCF9) - Cards
- `bg-action` (#F28482) - Buttons/accents
- `text-espresso` (#4A4442) - Text

## 🐛 Troubleshooting

### "GOOGLE_API_KEY is not set"
- Make sure you created `.env` file from `.env.example`
- Verify the API key is correct
- Restart the Reflex server after adding the key

### "Module not found" errors
- Activate your virtual environment: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

### Port already in use
- Stop other Reflex instances: `reflex stop`
- Or change the port: `reflex run --port 3001`

### Virtual environment issues
- Delete `venv/` folder
- Recreate: `python -m venv venv`
- Reinstall: `pip install -r requirements.txt`

## 📚 Learn More

- [Reflex Documentation](https://reflex.dev/docs)
- [Reflex Examples](https://reflex.dev/docs/library)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Reflex Best Practices](./REFLEX_BEST_PRACTICES.md) (see this file for Reflex-specific tips)

## 🤝 Contributing

1. Create a new branch for your feature
2. Make your changes
3. Run `ruff check --fix .` to ensure code quality
4. Test your changes thoroughly
5. Submit a pull request

## 📄 License

[Add your license here]

## 🙏 Acknowledgments

- Built with [Reflex](https://reflex.dev)
- AI powered by [Google Gemini](https://ai.google.dev/)
- Design inspired by modern kitchen management tools


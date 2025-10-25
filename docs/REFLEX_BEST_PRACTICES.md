# 🎯 Reflex Best Practices Guide

A guide to writing clean, maintainable Reflex applications based on lessons learned from building Lacena.

## 📚 Table of Contents

1. [State Management](#state-management)
2. [Component Organization](#component-organization)
3. [Event Handlers](#event-handlers)
4. [Common Pitfalls](#common-pitfalls)
5. [Performance Tips](#performance-tips)
6. [Styling Best Practices](#styling-best-practices)

---

## State Management

### ✅ Keep State Classes Focused

**Good**: Separate concerns into different state classes

```python
# chat_state.py
class ChatState(rx.State):
    messages: list[dict] = []
    current_message: str = ""

# profile_state.py
class ProfileState(rx.State):
    members: list[dict] = []
    
# plan_state.py
class PlanState(rx.State):
    weekly_plan: dict[str, list] = {}
```

**Bad**: One giant state class for everything

```python
class AppState(rx.State):
    messages: list[dict] = []
    members: list[dict] = []
    weekly_plan: dict = {}
    shopping_list: list = []
    # ... 50 more attributes
```

### ✅ Use Computed Vars for Derived Data

**Good**: Calculate derived values with `@rx.var`

```python
class PlanState(rx.State):
    weekly_plan: dict[str, list] = {}
    
    @rx.var
    def total_recipes(self) -> int:
        return sum(len(recipes) for recipes in self.weekly_plan.values())
    
    @rx.var
    def has_meals_planned(self) -> bool:
        return self.total_recipes > 0
```

**Bad**: Storing computed values in state

```python
class PlanState(rx.State):
    weekly_plan: dict[str, list] = {}
    total_recipes: int = 0  # Don't do this!
    
    def add_recipe(self, day, recipe):
        self.weekly_plan[day].append(recipe)
        self.total_recipes += 1  # Easy to get out of sync
```

### ✅ Mutate State Directly (Not Like React!)

**Good**: Direct assignment triggers updates

```python
class ChatState(rx.State):
    message: str = ""
    
    def update_message(self, new_value: str):
        self.message = new_value  # ✅ This works!
```

**Bad**: Trying to use React patterns

```python
def update_message(self, new_value: str):
    # ❌ Don't do this - not React!
    self.setState({"message": new_value})
```

### ⚠️ Be Careful with Mutable Types

**Important**: For lists and dicts, reassign to trigger updates

```python
class PlanState(rx.State):
    recipes: list[dict] = []
    
    def add_recipe(self, recipe: dict):
        # ✅ Good: Create new list
        self.recipes = self.recipes + [recipe]
        # or
        self.recipes = [*self.recipes, recipe]
        
        # ❌ Bad: Mutating in place (won't trigger UI update)
        # self.recipes.append(recipe)
```

---

## Component Organization

### ✅ Break Down Large Components

**Good**: Small, focused components

```python
def recipe_card(recipe: dict) -> rx.Component:
    return rx.box(
        rx.image(src=recipe["image_url"]),
        rx.heading(recipe["title"]),
        rx.text(recipe["description"]),
    )

def recipe_list(recipes: list[dict]) -> rx.Component:
    return rx.vstack(
        *[recipe_card(recipe) for recipe in recipes]
    )
```

**Bad**: Everything in one giant function

```python
def dashboard() -> rx.Component:
    return rx.box(
        # 500 lines of nested components...
    )
```

### ✅ Use Type Hints

**Good**: Clear types help IDE and catch errors

```python
def chat_bubble(
    message: str,
    is_user: bool,
    timestamp: str
) -> rx.Component:
    return rx.box(...)
```

**Bad**: No type hints

```python
def chat_bubble(message, is_user, timestamp):
    return rx.box(...)
```

### ✅ Extract Reusable Patterns

If you're repeating the same structure, extract it:

```python
def card_container(children: list[rx.Component]) -> rx.Component:
    """Reusable card with consistent styling"""
    return rx.box(
        *children,
        class_name="bg-card rounded-lg shadow-sm p-6"
    )

# Use it everywhere
def profile_card():
    return card_container([
        rx.heading("Profile"),
        rx.text("Content here")
    ])
```

---

## Event Handlers

### ✅ Use Background Event Handlers for Slow Operations

**Good**: Background handler for AI calls

```python
class ChatState(rx.State):
    @rx.background
    async def send_message(self):
        async with self:  # Lock state for updates
            user_msg = self.current_message
            self.messages.append({"role": "user", "content": user_msg})
            self.current_message = ""
        
        # Slow operation outside the lock
        response = await call_ai_api(user_msg)
        
        async with self:  # Lock again to update
            self.messages.append({"role": "assistant", "content": response})
```

**Bad**: Blocking the main thread

```python
def send_message(self):
    # ❌ This will freeze the UI!
    response = call_slow_api()
    self.messages.append(response)
```

### ✅ Yield for Progress Updates

Show progress during long operations:

```python
@rx.background
async def process_recipes(self):
    async with self:
        self.processing = True
        self.progress = 0
    
    for i, recipe in enumerate(recipes):
        process_recipe(recipe)
        
        async with self:
            self.progress = (i + 1) / len(recipes) * 100
            yield  # Update UI with progress
    
    async with self:
        self.processing = False
```

### ✅ Handle Errors Gracefully

```python
@rx.background
async def fetch_data(self):
    try:
        async with self:
            self.loading = True
            self.error = ""
        
        data = await api_call()
        
        async with self:
            self.data = data
            self.loading = False
            
    except Exception as e:
        async with self:
            self.error = f"Failed to load: {str(e)}"
            self.loading = False
```

---

## Common Pitfalls

### ❌ Don't Call APIs in Component Render

**Bad**: API call during render

```python
def my_component() -> rx.Component:
    data = call_api()  # ❌ Called every render!
    return rx.text(data)
```

**Good**: Use event handlers and state

```python
class MyState(rx.State):
    data: str = ""
    
    def load_data(self):
        self.data = call_api()

def my_component() -> rx.Component:
    return rx.box(
        rx.text(MyState.data),
        on_mount=MyState.load_data  # Load once on mount
    )
```

### ❌ Don't Store Large Data in State

**Bad**: Storing megabytes in state

```python
class State(rx.State):
    all_recipes: list[dict] = []  # 10,000 recipes!
```

**Good**: Use a database and load what you need

```python
class State(rx.State):
    current_recipes: list[dict] = []  # Just what's visible
    
    def load_page(self, page: int):
        # Load from database
        self.current_recipes = db.get_recipes(page, limit=20)
```

### ❌ Don't Forget to Use `rx.cond()` for Conditionals

**Bad**: Python if/else in render (won't update reactively)

```python
def my_component() -> rx.Component:
    if MyState.is_loading:  # ❌ Evaluated once at definition
        return rx.spinner()
    return rx.text("Done")
```

**Good**: Use `rx.cond()`

```python
def my_component() -> rx.Component:
    return rx.cond(
        MyState.is_loading,
        rx.spinner(),
        rx.text("Done")
    )
```

### ❌ Don't Use Global Variables for State

**Bad**: Global state outside Reflex

```python
current_user = None  # ❌ Won't trigger UI updates

class MyState(rx.State):
    def login(self, username):
        global current_user
        current_user = username
```

**Good**: Everything in Reflex state

```python
class MyState(rx.State):
    current_user: str = ""
    
    def login(self, username: str):
        self.current_user = username
```

---

## Performance Tips

### 1. Use `rx.foreach()` for Lists

**Good**: Efficient list rendering

```python
def recipe_list() -> rx.Component:
    return rx.vstack(
        rx.foreach(
            PlanState.recipes,
            lambda recipe: recipe_card(recipe)
        )
    )
```

### 2. Avoid Expensive Computed Vars

Computed vars are recalculated on every state change:

```python
class State(rx.State):
    items: list[dict] = []
    
    @rx.var
    def expensive_calculation(self) -> int:
        # ⚠️ This runs on EVERY state change
        return sum(complex_operation(item) for item in self.items)
```

Consider caching or moving to a regular method called only when needed.

### 3. Lazy Load Images

```python
rx.image(
    src="/large-image.jpg",
    loading="lazy",  # Browser lazy loading
)
```

---

## Styling Best Practices

### ✅ Use Tailwind Classes (Consistent with Reflex)

```python
rx.box(
    class_name="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow"
)
```

### ✅ Define Color Variables in Config

In `rxconfig.py`:

```python
config = rx.Config(
    app_name="app",
    plugins=[
        rx.plugins.TailwindV3Plugin(
            config={
                "theme": {
                    "extend": {
                        "colors": {
                            "action": "#F28482",
                            "sage": "#84A59D",
                            "cream": "#FDF8F2",
                            "card": "#FFFCF9",
                            "espresso": "#4A4442",
                        }
                    }
                }
            }
        )
    ]
)
```

Then use: `class_name="bg-action text-white"`

### ✅ Responsive Design

```python
rx.box(
    class_name="w-full md:w-1/2 lg:w-1/3"  # Mobile, tablet, desktop
)
```

---

## Environment Variables

### ✅ Access Environment Variables Safely

```python
import os

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable is required")
```

### ✅ Never Hardcode Secrets

**Bad**:
```python
api_key = "AIzaSyC..."  # ❌ Never!
```

**Good**:
```python
api_key = os.getenv("GOOGLE_API_KEY")  # ✅
```

---

## Testing Tips

### Manual Testing Checklist

1. ✅ Test with empty state (no data)
2. ✅ Test with lots of data (performance)
3. ✅ Test error cases (API failures)
4. ✅ Test on mobile viewport
5. ✅ Test with slow network (throttle in DevTools)

### Debugging

```python
class State(rx.State):
    def my_handler(self):
        print(f"Debug: {self.some_value}")  # Shows in terminal
        self.some_value = "new value"
```

Check the terminal where `reflex run` is running for print statements.

---

## Quick Reference

### State Updates
```python
self.value = new_value  # ✅ Direct assignment
self.list = [*self.list, item]  # ✅ Lists need reassignment
```

### Conditionals
```python
rx.cond(condition, true_component, false_component)
```

### Loops
```python
rx.foreach(state_list, lambda item: component(item))
```

### Background Tasks
```python
@rx.background
async def long_task(self):
    async with self:
        # Update state
```

### Loading States
```python
rx.cond(
    State.is_loading,
    rx.spinner(),
    rx.text(State.data)
)
```

---

## Resources

- [Official Reflex Docs](https://reflex.dev/docs)
- [Reflex GitHub](https://github.com/reflex-dev/reflex)
- [Reflex Discord Community](https://discord.gg/reflex-dev)
- [Reflex Examples Gallery](https://reflex.dev/docs/library)

---

**Remember**: Reflex is not React! While it's inspired by React, it has its own patterns and idioms. When in doubt, check the official docs or ask in the Discord community.


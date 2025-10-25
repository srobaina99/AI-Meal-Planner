import reflex as rx
from typing import TypedDict, Literal


class Recipe(TypedDict):
    id: str
    title: str
    description: str
    image_url: str
    ingredients: list[str]
    instructions: list[str]
    category: str


class PlanState(rx.State):
    weekly_plan: dict[str, list[Recipe]] = {
        "Monday": [],
        "Tuesday": [],
        "Wednesday": [],
        "Thursday": [],
        "Friday": [],
        "Saturday": [],
        "Sunday": [],
    }
    shopping_list: dict[str, list[dict[str, bool | str]]] = {}

    @rx.var
    def sorted_shopping_list(self) -> list[tuple[str, list[dict[str, bool | str]]]]:
        category_order = ["Produce", "Protein", "Dairy", "Pantry", "Other"]
        shopping_dict = dict(self.shopping_list)
        sorted_categories = sorted(
            shopping_dict.keys(),
            key=lambda k: category_order.index(k)
            if k in category_order
            else len(category_order),
        )
        return [(category, shopping_dict[category]) for category in sorted_categories]

    @rx.var
    def get_all_recipes(self) -> list[Recipe]:
        all_recipes = []
        for day_recipes in self.weekly_plan.values():
            all_recipes.extend(day_recipes)
        return all_recipes

    @rx.var
    def recipe_by_id(self) -> Recipe | None:
        recipe_id = self.router.page.params.get("recipe_id", "")
        for recipe in self.get_all_recipes:
            if recipe["id"] == recipe_id:
                return recipe
        return None

    @rx.event
    def add_recipe_to_plan(self, recipe_data: dict, day: str):
        if day in self.weekly_plan:
            import uuid

            recipe_data["id"] = str(uuid.uuid4())
            recipe = Recipe(**recipe_data)
            self.weekly_plan[day].append(recipe)
            self._generate_shopping_list()

    def _generate_shopping_list(self):
        new_list = {}
        for day_recipes in self.weekly_plan.values():
            for recipe in day_recipes:
                category = recipe.get("category", "Other")
                if category not in new_list:
                    new_list[category] = []
                for ingredient in recipe["ingredients"]:
                    if not any(
                        (item["name"] == ingredient for item in new_list[category])
                    ):
                        new_list[category].append(
                            {"name": ingredient, "checked": False}
                        )
        self.shopping_list = new_list

    @rx.event
    def toggle_ingredient(self, category: str, ingredient_name: str):
        for i, item in enumerate(self.shopping_list[category]):
            if item["name"] == ingredient_name:
                self.shopping_list[category][i]["checked"] = not self.shopping_list[
                    category
                ][i]["checked"]
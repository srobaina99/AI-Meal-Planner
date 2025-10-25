import reflex as rx

from app.states.plan_state import PlanState, Recipe


def dashboard_recipe_card(recipe: Recipe) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.image(
                src=recipe["image_url"],
                class_name="w-full h-32 object-cover rounded-t-lg",
            ),
            rx.el.div(
                rx.el.h4(
                    recipe["title"],
                    class_name="font-['Poppins'] font-semibold text-espresso truncate",
                ),
                rx.el.p(
                    recipe["description"],
                    class_name="text-xs text-gray-500 line-clamp-2",
                ),
                class_name="p-3",
            ),
            class_name="bg-card rounded-lg shadow-md hover:shadow-lg transition-shadow duration-300",
        ),
        href=f"/recipe/{recipe['id']}",
    )


def day_column(day: str, recipes: list[Recipe]) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            day, class_name="font-['Poppins'] font-bold text-lg text-espresso mb-4"
        ),
        rx.cond(
            recipes.length() > 0,
            rx.el.div(
                rx.foreach(recipes, dashboard_recipe_card),
                class_name="flex flex-col gap-4",
            ),
            rx.el.div(
                rx.el.p("No meals planned.", class_name="text-sm text-gray-400"),
                class_name="flex items-center justify-center h-32 bg-gray-50 rounded-lg",
            ),
        ),
        class_name="bg-cream p-4 rounded-xl border border-gray-100",
    )


def dashboard_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.h2(
                "Your Weekly Dashboard",
                class_name="font-['Poppins'] text-2xl font-bold text-espresso mb-6",
            ),
            rx.el.div(
                rx.foreach(
                    PlanState.weekly_plan.keys(),
                    lambda day: day_column(day, PlanState.weekly_plan[day]),
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-7 gap-4",
            ),
            class_name="container mx-auto p-6",
        )
    )

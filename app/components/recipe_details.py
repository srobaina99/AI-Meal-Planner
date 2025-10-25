import reflex as rx
from app.states.plan_state import PlanState, Recipe


def recipe_details_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.a(
                rx.icon("arrow-left", class_name="mr-2"),
                "Back to Dashboard",
                href="/dashboard",
                class_name="flex items-center text-sm font-medium text-gray-500 hover:text-espresso mb-6",
            ),
            rx.cond(
                PlanState.recipe_by_id.is_not_none(),
                rx.el.div(
                    rx.image(
                        src=PlanState.recipe_by_id["image_url"],
                        class_name="w-full h-64 object-cover rounded-xl mb-6",
                    ),
                    rx.el.h2(
                        PlanState.recipe_by_id["title"],
                        class_name="font-['Poppins'] text-3xl font-bold text-espresso mb-2",
                    ),
                    rx.el.p(
                        PlanState.recipe_by_id["description"],
                        class_name="text-gray-600 mb-6",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                "Ingredients",
                                class_name="font-['Poppins'] font-semibold text-xl text-espresso mb-3",
                            ),
                            rx.el.ul(
                                rx.foreach(
                                    PlanState.recipe_by_id["ingredients"],
                                    lambda ingredient: rx.el.li(
                                        ingredient, class_name="list-disc list-inside"
                                    ),
                                ),
                                class_name="space-y-1 text-gray-700",
                            ),
                            class_name="bg-cream p-6 rounded-lg",
                        ),
                        rx.el.div(
                            rx.el.h3(
                                "Instructions",
                                class_name="font-['Poppins'] font-semibold text-xl text-espresso mb-3",
                            ),
                            rx.el.ol(
                                rx.foreach(
                                    PlanState.recipe_by_id["instructions"],
                                    lambda instruction: rx.el.li(
                                        instruction,
                                        class_name="list-decimal list-inside",
                                    ),
                                ),
                                class_name="space-y-2 text-gray-700",
                            ),
                            class_name="bg-cream p-6 rounded-lg",
                        ),
                        class_name="grid md:grid-cols-2 gap-6 mt-6",
                    ),
                    class_name="bg-card p-8 rounded-xl shadow-md",
                ),
                rx.el.div(
                    rx.el.p(
                        "Recipe not found or still loading...",
                        class_name="text-center text-gray-500",
                    ),
                    class_name="bg-card p-12 rounded-xl shadow-md",
                ),
            ),
            class_name="container mx-auto p-6",
        )
    )
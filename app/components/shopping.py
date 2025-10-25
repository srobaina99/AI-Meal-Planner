import reflex as rx

from app.states.plan_state import PlanState


def shopping_list_item(item: dict, category: str) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            rx.el.input(
                type="checkbox",
                class_name="mr-3 h-5 w-5 rounded text-[#F28482] focus:ring-[#F28482]",
                on_change=lambda _: PlanState.toggle_ingredient(category, item["name"]),
                is_checked=item["checked"],
            ),
            rx.el.span(
                item["name"],
                class_name=rx.cond(
                    item["checked"], "line-through text-gray-400", "text-espresso"
                ),
            ),
            class_name="flex items-center text-sm font-medium cursor-pointer",
        )
    )


def shopping_category(category_data: rx.Var[tuple[str, list[dict]]]) -> rx.Component:
    category_name = category_data[0]
    items = category_data[1]
    return rx.el.div(
        rx.el.h3(
            category_name,
            class_name="font-['Poppins'] font-semibold text-lg text-espresso mt-6 mb-3",
        ),
        rx.el.div(
            rx.foreach(items, lambda item: shopping_list_item(item, category_name)),
            class_name="space-y-2",
        ),
    )


def shopping_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.h2(
                "Your Shopping List",
                class_name="font-['Poppins'] text-2xl font-bold text-espresso mb-6",
            ),
            rx.cond(
                PlanState.shopping_list.keys().length() > 0,
                rx.el.div(
                    rx.foreach(PlanState.sorted_shopping_list, shopping_category),
                    class_name="bg-card p-6 rounded-xl shadow-md",
                ),
                rx.el.div(
                    rx.el.p(
                        "Your shopping list is empty. Add recipes to your plan to see ingredients here.",
                        class_name="text-center text-gray-500",
                    ),
                    class_name="bg-card p-12 rounded-xl shadow-md",
                ),
            ),
            class_name="container mx-auto p-6",
        )
    )

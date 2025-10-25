import reflex as rx

from app.states.profile_state import HouseholdMember, ProfileState

DIETARY_OPTIONS = ["Vegetarian", "Vegan", "Gluten-Free", "Dairy-Free", "Nut Allergy"]


def member_card(member: HouseholdMember) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.image(
                src=f"https://api.dicebear.com/9.x/notionists/svg?seed={member['name']}",
                class_name="w-16 h-16 rounded-full",
            ),
            rx.el.div(
                rx.el.h3(
                    member["name"],
                    class_name="font-['Poppins'] font-semibold text-lg text-espresso",
                ),
                rx.el.p(
                    "Dislikes: " + member["dislikes"],
                    class_name="text-sm text-gray-500",
                ),
                class_name="flex-grow",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="w-4 h-4"),
                    on_click=lambda: ProfileState.start_editing(member),
                    class_name="p-2 text-gray-500 hover:text-espresso",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="w-4 h-4"),
                    on_click=lambda: ProfileState.delete_member(member["id"]),
                    class_name="p-2 text-gray-500 hover:text-[#F28482]",
                ),
                class_name="flex items-center",
            ),
            class_name="flex items-center gap-4",
        ),
        rx.el.div(
            rx.foreach(
                member["restrictions"],
                lambda restriction: rx.el.span(
                    restriction,
                    class_name="bg-sage/20 text-sage-dark rounded-full px-3 py-1 text-xs font-medium",
                ),
            ),
            class_name="flex flex-wrap gap-2 pt-3 mt-3 border-t border-gray-100",
        ),
        class_name="bg-card p-6 rounded-xl shadow-md",
    )


def member_form() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(
                rx.icon("plus", class_name="mr-2"),
                "Add Person",
                class_name="bg-[#F28482] text-white px-4 py-2 rounded-lg font-medium hover:opacity-90 flex items-center",
            )
        ),
        rx.radix.primitives.dialog.content(
            rx.el.form(
                rx.el.h3(
                    rx.cond(ProfileState.is_editing, "Edit Member", "Add New Member"),
                    class_name="font-['Poppins'] text-lg font-semibold text-espresso mb-4",
                ),
                rx.el.label("Name", class_name="text-sm font-medium text-gray-700"),
                rx.el.input(
                    name="name",
                    default_value=ProfileState.editing_member["name"],
                    key=ProfileState.editing_member["id"].to_string(),
                    class_name="w-full mt-1 mb-4 p-2 border rounded-md",
                    required=True,
                ),
                rx.el.label(
                    "Dietary Restrictions",
                    class_name="text-sm font-medium text-gray-700",
                ),
                rx.el.div(
                    rx.foreach(
                        DIETARY_OPTIONS,
                        lambda option: rx.el.div(
                            rx.el.input(
                                type="checkbox",
                                name="restrictions",
                                class_name="mr-2",
                                on_change=lambda checked: ProfileState.toggle_restriction(
                                    option, checked
                                ),
                                default_value=option,
                            ),
                            rx.el.label(option, class_name="text-sm"),
                            class_name="flex items-center",
                        ),
                    ),
                    class_name="grid grid-cols-2 gap-2 mt-1 mb-4",
                ),
                rx.el.label(
                    "Dislikes (comma-separated)",
                    class_name="text-sm font-medium text-gray-700",
                ),
                rx.el.textarea(
                    name="dislikes",
                    default_value=ProfileState.editing_member["dislikes"],
                    key=f"{ProfileState.editing_member['id']}-dislikes",
                    class_name="w-full mt-1 mb-4 p-2 border rounded-md h-24",
                ),
                rx.el.div(
                    rx.radix.primitives.dialog.close(
                        rx.el.button(
                            "Cancel",
                            class_name="px-4 py-2 rounded-lg text-gray-600 hover:bg-gray-100",
                            type="button",
                            on_click=ProfileState.reset_form,
                        )
                    ),
                    rx.el.button(
                        "Save Changes",
                        type="submit",
                        class_name="bg-[#F28482] text-white px-4 py-2 rounded-lg font-medium hover:opacity-90",
                    ),
                    class_name="flex justify-end gap-2 mt-4",
                ),
                on_submit=ProfileState.save_member,
            )
        ),
    )


def profile_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Family Profile",
                    class_name="font-['Poppins'] text-2xl font-bold text-espresso",
                ),
                member_form(),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.foreach(ProfileState.members, member_card),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-6",
            ),
            class_name="container mx-auto p-6",
        )
    )

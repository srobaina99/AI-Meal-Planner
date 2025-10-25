import reflex as rx

from app.states.chat_state import ChatState, Message


def recipe_card(recipe: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.image(
                src=recipe["image_url"], class_name="rounded-lg w-24 h-24 object-cover"
            ),
            rx.el.div(
                rx.el.h3(
                    recipe["title"],
                    class_name="font-['Poppins'] font-semibold text-espresso",
                ),
                rx.el.p(recipe["description"], class_name="text-sm text-gray-600"),
                rx.el.button(
                    "Add to Plan",
                    on_click=lambda: ChatState.add_to_plan(recipe),
                    class_name="mt-2 bg-[#F28482] text-white px-3 py-1 rounded-lg text-sm font-medium hover:opacity-90",
                ),
                class_name="flex flex-col justify-center",
            ),
            class_name="flex items-center gap-4",
        ),
        class_name="border border-gray-100 rounded-xl p-4 mt-2",
    )


def user_bubble(message: Message) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            message["content"],
            class_name="bg-[#F28482] text-white rounded-b-2xl rounded-tl-2xl p-4",
        ),
        rx.el.span(
            message["timestamp"],
            class_name="text-xs text-gray-400 px-4 pb-2",
            text_align="right",
        ),
        class_name="flex flex-col self-end max-w-[70%]",
    )


def ai_bubble(message: Message) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(message["content"]),
            rx.cond(
                message["recipe"].is_not_null,
                recipe_card(message["recipe"]),
                rx.fragment(),
            ),
            class_name="bg-[#FFFCF9] text-[#4A4442] rounded-b-2xl rounded-tr-2xl shadow-sm p-4",
        ),
        rx.el.span(
            message["timestamp"],
            class_name="text-xs text-gray-400 px-4 pb-2",
            text_align="left",
        ),
        class_name="flex flex-col self-start max-w-[70%]",
    )


def message_bubble(message: Message) -> rx.Component:
    return rx.cond(message["role"] == "user", user_bubble(message), ai_bubble(message))


def chat_interface() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "Chat Planner",
                class_name="font-['Poppins'] text-xl font-bold text-espresso",
            ),
            class_name="p-4 border-b border-gray-200 bg-card/80 backdrop-blur-sm sticky top-0 z-10",
        ),
        rx.el.div(
            rx.foreach(ChatState.messages, message_bubble),
            rx.cond(
                ChatState.is_loading,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(class_name="h-2 bg-gray-200 rounded-full w-10"),
                        class_name="flex space-x-2 justify-center items-center",
                    ),
                    class_name="self-start bg-[#FFFCF9] text-[#4A4442] rounded-b-2xl rounded-tr-2xl shadow-sm p-4 w-16",
                ),
                rx.fragment(),
            ),
            class_name="flex-grow p-6 flex flex-col gap-4 overflow-y-auto",
        ),
        rx.el.div(
            rx.el.form(
                rx.el.input(
                    placeholder="Ask Lacena to plan your meals...",
                    name="input_message",
                    class_name="w-full rounded-full py-3 px-5 border-none focus:outline-none focus:ring-2 focus:ring-[#84A59D]",
                    disabled=ChatState.is_loading,
                ),
                rx.el.button(
                    rx.icon("send-horizontal", class_name="text-white"),
                    type="submit",
                    class_name="absolute right-2 top-1/2 -translate-y-1/2 bg-[#F28482] rounded-full p-2.5 hover:opacity-90",
                    disabled=ChatState.is_loading,
                ),
                on_submit=ChatState.send_message,
                reset_on_submit=True,
                class_name="relative w-full",
                width="100%",
            ),
            class_name="p-4 bg-card shadow-lg sticky bottom-0",
        ),
        class_name="flex flex-col h-screen bg-cream",
    )

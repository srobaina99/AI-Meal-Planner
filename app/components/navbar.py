import reflex as rx

from app.states.profile_state import ProfileState


def nav_link(text: str, href: str) -> rx.Component:
    return rx.el.a(
        text,
        href=href,
        class_name=rx.cond(
            ProfileState.router.page.path == href.lower(),
            "font-semibold text-espresso border-b-2 border-[#F28482]",
            "text-gray-500 hover:text-espresso",
        ),
    )


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.a(
                rx.el.div(
                    rx.icon("bot-message-square", class_name="text-[#F28482]"),
                    rx.el.h1(
                        "Lacena",
                        class_name="font-['Poppins'] font-bold text-xl text-espresso",
                    ),
                    class_name="flex items-center gap-2",
                ),
                href="/",
            ),
            rx.el.nav(
                nav_link("Chat", "/chat"),
                nav_link("Dashboard", "/dashboard"),
                nav_link("Shopping List", "/shopping"),
                nav_link("Profile", "/profile"),
                class_name="flex items-center gap-6 text-sm font-medium",
            ),
            rx.el.div(
                rx.image(
                    src="https://api.dicebear.com/9.x/notionists/svg?seed=user",
                    class_name="w-8 h-8 rounded-full",
                ),
                class_name="w-8 h-8",
            ),
            class_name="container mx-auto flex items-center justify-between p-4",
        ),
        class_name="bg-card/80 backdrop-blur-sm border-b border-gray-100 sticky top-0 z-50",
    )

import reflex as rx

from app.components.chat import chat_interface
from app.components.dashboard import dashboard_page
from app.components.landing import landing_page
from app.components.navbar import navbar
from app.components.profile import profile_page
from app.components.recipe_details import recipe_details_page
from app.components.shopping import shopping_page
from app.states.profile_state import ProfileState


def index() -> rx.Component:
    return landing_page()


def chat() -> rx.Component:
    return rx.el.div(navbar(), chat_interface(), class_name="font-['Inter'] bg-cream")


def profile() -> rx.Component:
    return rx.el.div(navbar(), profile_page(), class_name="font-['Inter'] bg-cream")


def dashboard() -> rx.Component:
    return rx.el.div(navbar(), dashboard_page(), class_name="font-['Inter'] bg-cream")


def shopping() -> rx.Component:
    return rx.el.div(navbar(), shopping_page(), class_name="font-['Inter'] bg-cream")


def recipe_details() -> rx.Component:
    return rx.el.div(
        navbar(), recipe_details_page(), class_name="font-['Inter'] bg-cream"
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
app.add_page(chat, route="/chat")
app.add_page(profile, route="/profile", on_load=ProfileState.load_members)
app.add_page(dashboard, route="/dashboard")
app.add_page(shopping, route="/shopping")
app.add_page(recipe_details, route="/recipe/[recipe_id]")

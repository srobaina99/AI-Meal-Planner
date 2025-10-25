import datetime
import json
from typing import Literal, TypedDict

import reflex as rx

from app.services.ai_service import get_meal_plan_response
from app.states.profile_state import ProfileState


class Message(TypedDict):
    role: Literal["user", "ai"]
    content: str
    timestamp: str
    recipe: dict | None


class ChatState(rx.State):
    messages: list[Message] = []
    is_loading: bool = False

    def _add_message(
        self, role: Literal["user", "ai"], content: str, recipe: dict | None = None
    ):
        self.messages.append(
            {
                "role": role,
                "content": content,
                "timestamp": datetime.datetime.now().strftime("%H:%M"),
                "recipe": recipe,
            }
        )

    @rx.event(background=True)
    async def send_message(self, form_data: dict):
        message = form_data.get("input_message", "").strip()
        if not message:
            return
        async with self:
            self.is_loading = True
            self._add_message("user", message)
            yield
        async with self:
            profile_state = await self.get_state(ProfileState)
            if not profile_state.members:
                profile_state.load_members()
            ai_response_text = get_meal_plan_response(
                message, self.messages, profile_state.members
            )
        content_parts = ai_response_text.split("---JSON---")
        main_content = content_parts[0].strip()
        recipe_data = None
        if len(content_parts) > 1:
            try:
                json_part = content_parts[1].split("---ENDJSON---")[0]
                recipe_data = json.loads(json_part.strip())
            except (json.JSONDecodeError, IndexError) as e:
                import logging

                logging.exception(f"Failed to parse recipe JSON from AI response: {e}")
        async with self:
            self._add_message("ai", main_content, recipe_data)
            self.is_loading = False

    @rx.event
    def add_to_plan(self, recipe_data: dict):
        print(f"Adding {recipe_data['title']} to plan.")

import datetime
import json
import logging
from typing import Literal, TypedDict, Optional
from uuid import UUID, uuid4

import reflex as rx
from sqlmodel import Session

from app.services.ai_service import get_meal_plan_response
from app.services.recipe_service import RecipeService
from app.states.profile_state import ProfileState

logger = logging.getLogger(__name__)


class Message(TypedDict):
    role: Literal["user", "ai"]
    content: str
    timestamp: str
    recipe: dict | None


class ChatState(rx.State):
    messages: list[Message] = []
    is_loading: bool = False
    current_meal_plan_id: Optional[str] = None  # Track current draft meal plan
    current_meal_plan_name: str = ""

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
        """
        Send a message to the AI and save any meal plans to the database.
        
        Flow:
        1. User sends message
        2. AI responds with text + optional JSON (recipe or meal_plan)
        3. If meal_plan: save to database using RecipeService
        4. If recipe: keep in memory for backward compatibility
        """
        message = form_data.get("input_message", "").strip()
        if not message:
            return
            
        async with self:
            self.is_loading = True
            self._add_message("user", message)
            yield
            
        # Get AI response
        async with self:
            profile_state = await self.get_state(ProfileState)
            if not profile_state.members:
                profile_state.load_members()
            ai_response_text = get_meal_plan_response(
                message, self.messages, profile_state.members
            )
            
        # Parse response
        content_parts = ai_response_text.split("---JSON---")
        main_content = content_parts[0].strip()
        recipe_data = None
        
        if len(content_parts) > 1:
            try:
                json_part = content_parts[1].split("---ENDJSON---")[0]
                parsed_data = json.loads(json_part.strip())
                
                # Check if it's a meal plan or single recipe
                if parsed_data.get("type") == "meal_plan":
                    # Save meal plan to database
                    await self._save_meal_plan_to_db(parsed_data)
                    recipe_data = parsed_data  # Still pass to UI for display
                else:
                    # Single recipe (backward compatibility)
                    recipe_data = parsed_data
                    
            except (json.JSONDecodeError, IndexError) as e:
                logger.exception(f"Failed to parse recipe JSON from AI response: {e}")
                
        async with self:
            self._add_message("ai", main_content, recipe_data)
            self.is_loading = False

    async def _save_meal_plan_to_db(self, parsed_data: dict):
        """
        Save a meal plan to the database using RecipeService.
        
        Args:
            parsed_data: Parsed JSON from AI with type="meal_plan"
        """
        try:
            # TODO: Get actual user_id from authentication
            # For now, use a hardcoded test user
            user_id = UUID("00000000-0000-0000-0000-000000000001")
            
            meal_plan_data = parsed_data.get("meal_plan", {})
            plan_name = meal_plan_data.get("name", "Plan AI")
            
            with rx.session() as session:
                recipe_service = RecipeService(session)
                
                # Create or reuse current draft meal plan
                if not self.current_meal_plan_id:
                    meal_plan = recipe_service.create_meal_plan(user_id, plan_name)
                    async with self:
                        self.current_meal_plan_id = str(meal_plan.id)
                        self.current_meal_plan_name = plan_name
                else:
                    meal_plan_id = UUID(self.current_meal_plan_id)
                    
                # Create meals from AI response
                for meal_data in meal_plan_data.get("meals", []):
                    try:
                        recipe_service.create_meal_from_ai_response(
                            meal_data,
                            UUID(self.current_meal_plan_id)
                        )
                        logger.info(f"✓ Saved meal: {meal_data.get('title')}")
                    except Exception as e:
                        logger.error(f"Failed to save meal {meal_data.get('title')}: {e}")
                        
            logger.info(f"✓ Meal plan saved to database: {plan_name}")
            
        except Exception as e:
            logger.exception(f"Error saving meal plan to database: {e}")

    @rx.event
    def confirm_current_plan(self):
        """
        Confirm the current draft meal plan.
        This will:
        1. Mark the plan as "confirmado"
        2. Auto-generate the shopping list with consolidation
        3. Reset current_meal_plan_id for next conversation
        """
        if not self.current_meal_plan_id:
            logger.warning("No current meal plan to confirm")
            return
            
        try:
            with rx.session() as session:
                recipe_service = RecipeService(session)
                meal_plan = recipe_service.confirm_meal_plan(
                    UUID(self.current_meal_plan_id)
                )
                logger.info(f"✓ Meal plan confirmed: {meal_plan.name}")
                
            # Reset for next conversation
            self.current_meal_plan_id = None
            self.current_meal_plan_name = ""
            
        except Exception as e:
            logger.exception(f"Error confirming meal plan: {e}")

    @rx.event
    def add_to_plan(self, recipe_data: dict):
        """
        Legacy method for adding single recipes to plan.
        Kept for backward compatibility with existing UI.
        """
        print(f"Adding {recipe_data.get('title', 'recipe')} to plan.")
        # This will be handled by PlanState for now

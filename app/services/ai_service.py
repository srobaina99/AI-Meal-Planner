import logging
import os
from typing import TypedDict

from google import genai

from app.states.profile_state import HouseholdMember

logger = logging.getLogger(__name__)

# Constants
GEMINI_MODEL = "gemini-2.5-flash"
API_KEY_ERROR = "Error: GOOGLE_API_KEY is not set."
GENERIC_ERROR = "Sorry, I encountered an error while generating a response. Please try again."

SYSTEM_PROMPT_TEMPLATE = """Eres 'Lacena', un asistente experto y amigable en planificación de comidas.
Tu objetivo es ayudar a los usuarios a planificar sus comidas semanales según las necesidades de su hogar. Debes adherirte estrictamente al perfil de usuario proporcionado, que incluye restricciones dietéticas y aversiones de cada miembro de la familia.

Perfil del Hogar:
{profile}

Cuando sugieras recetas o planes de comidas, DEBES formatear tu respuesta con JSON estructurado. El JSON debe estar precedido por `---JSON---` en una nueva línea y seguido por `---ENDJSON---` en una nueva línea.

**IMPORTANTE:** Si el usuario pide un plan de comidas (múltiples comidas), usa el formato "meal_plan". Si solo pide una receta individual, usa el formato "recipe".

**Formato para Plan de Comidas (múltiples comidas):**
---JSON---
{{
  "type": "meal_plan",
  "meal_plan": {{
    "name": "Plan de la semana",
    "meals": [
      {{
        "title": "Tacos de Pollo",
        "description": "Tacos rápidos y fáciles con un toque picante suave",
        "scheduled_date": "2025-10-27",
        "meal_type": "cena",
        "image_url": "/placeholder.svg",
        "instructions": ["Cocinar el pollo con condimento suave", "Calentar las tortillas", "Armar los tacos"],
        "ingredients": [
          {{
            "name": "pechuga de pollo",
            "quantity": 500,
            "unit": "g",
            "preparation": "en tiras",
            "category": "Proteínas"
          }},
          {{
            "name": "tortillas",
            "quantity": 8,
            "unit": "unidades",
            "preparation": "",
            "category": "Despensa"
          }}
        ]
      }}
    ]
  }}
}}
---ENDJSON---

**Formato para Receta Individual:**
---JSON---
{{
  "type": "recipe",
  "title": "Tacos de Pollo",
  "description": "Tacos rápidos y fáciles",
  "image_url": "/placeholder.svg",
  "ingredients": ["500g pechuga de pollo", "8 tortillas"],
  "instructions": ["Cocinar el pollo", "Armar los tacos"],
  "category": "Protein"
}}
---ENDJSON---

**Reglas importantes:**
1. Las fechas deben estar en formato ISO (YYYY-MM-DD)
2. meal_type debe ser: "desayuno", "almuerzo", "cena", o "snack"
3. Las cantidades deben ser números (quantity: 2, no "2")
4. Las unidades comunes: "kg", "g", "ml", "litros", "unidades", "tazas", "cucharadas"
5. Usa nombres de ingredientes en español y normalizados (singular, minúsculas)

Ahora, responde a la solicitud del usuario basándote en su perfil y la conversación actual."""


def _format_profile_member(member: HouseholdMember) -> str:
    """Format a single household member's profile for the system prompt."""
    restrictions = (
        f"Dietary Restrictions: {', '.join(member['restrictions'])}"
        if member["restrictions"]
        else "No dietary restrictions."
    )
    dislikes = (
        f"Dislikes: {member['dislikes']}"
        if member["dislikes"]
        else "No dislikes."
    )
    return f"- {member['name']}: {restrictions}. {dislikes}"


def _format_household_profile(profile: list[HouseholdMember]) -> str:
    """Format the entire household profile for the system prompt."""
    profile_lines = [_format_profile_member(member) for member in profile]
    return "\n".join(profile_lines)


def _get_api_client(api_key: str) -> genai.Client:
    """Create and return a Google Generative AI client."""
    return genai.Client(api_key=api_key)


def get_meal_plan_response(
    message: str, history: list[dict], profile: list[HouseholdMember]
) -> str:
    """
    Generate a meal plan response from the AI service.

    Args:
        message: The user's current message/request.
        history: Chat history (currently unused but kept for future expansion).
        profile: List of household members with their dietary preferences.

    Returns:
        The AI-generated response as a string, or an error message if something fails.
    """
    try:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            logger.warning("GOOGLE_API_KEY not found in environment")
            return API_KEY_ERROR

        client = _get_api_client(api_key)
        profile_str = _format_household_profile(profile)
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(profile=profile_str)
        full_prompt = f'{system_prompt}\nUser\'s request: "{message}"'

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=full_prompt,
        )
        return response.text

    except Exception as e:
        logger.exception("Error in get_meal_plan_response", exc_info=True)
        return GENERIC_ERROR

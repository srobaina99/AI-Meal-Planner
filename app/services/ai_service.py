import reflex as rx
import os
from google import genai
import json
import logging
from app.states.profile_state import HouseholdMember


def get_meal_plan_response(
    message: str, history: list[dict], profile: list[HouseholdMember]
) -> str:
    try:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return "Error: GOOGLE_API_KEY is not set."
        client = genai.Client(api_key=api_key)
        profile_descriptions = []
        for member in profile:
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
            profile_descriptions.append(
                f"- {member['name']}: {restrictions}. {dislikes}"
            )
        profile_str = """
""".join(profile_descriptions)
        system_prompt = f"""You are 'Lacena', a friendly and expert AI meal planning assistant.\nYour goal is to help users plan their weekly meals based on their household's needs. You must strictly adhere to the provided user profile, which includes dietary restrictions and dislikes for each family member.\n\nHere is the user's Household Profile:\n{profile_str}\n\nWhen you suggest a recipe, you MUST format it as a JSON object embedded in your response. The JSON must be preceded by the text `---JSON---` on a new line and followed by `---ENDJSON---` on a new line. The JSON object must have these keys:\n- "title" (string)\n- "description" (string)\n- "image_url" (string, always use "/placeholder.svg")\n- "ingredients" (list of strings)\n- "instructions" (list of strings)\n- "category" (string, one of: "Produce", "Protein", "Dairy", "Pantry", "Other")\n\nExample Response Format:\nHere is a great recipe that everyone can enjoy!\n\n---JSON---\n{{\n  "title": "Spicy Chicken Tacos",\n  "description": "Quick and easy tacos with a spicy kick, modified to be mild for Jane Doe.",\n  "image_url": "/placeholder.svg",\n  "ingredients": ["1 lb chicken breast", "1 packet taco seasoning (mild)", "8 small tortillas", "1 cup shredded lettuce"],\n  "instructions": ["Cook the chicken with mild seasoning.", "Warm the tortillas.", "Assemble the tacos."],\n  "category": "Protein"\n}}\n---ENDJSON---\n\nNow, respond to the user's request based on their profile and the current conversation.\n"""
        full_prompt = f'''{system_prompt}\nUser's request: "{message}"'''
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp", contents=full_prompt
        )
        return response.text
    except Exception as e:
        logging.exception(f"Error in get_meal_plan_response: {e}")
        return "Sorry, I encountered an error while generating a response. Please try again."
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_recipe(ingredients):

    prompt = f"""
    You are an expert chef and nutritionist.

    Available ingredients:
    {ingredients}

    Create the following:

    1. Recipe Name
    2. Ingredients Used
    3. Cooking Instructions (step-by-step)
    4. Estimated Nutrition Information:
       - Calories
       - Protein
       - Carbs
       - Fat
    5. Cooking Time
    6. Difficulty Level
    7. Tips to make the dish better.

    Make the response neat and well formatted.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
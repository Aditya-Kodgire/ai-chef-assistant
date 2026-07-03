import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NUTRITION_API_KEY")


def get_total_nutrition(ingredients):

    total = {
        "calories": 0.0,
        "protein": 0.0,
        "carbs": 0.0,
        "fat": 0.0
    }

    ingredient_list = ingredients.split(",")

    for ingredient in ingredient_list:

        ingredient = ingredient.strip()

        if not ingredient:
            continue

        url = f"https://api.api-ninjas.com/v1/nutrition?query={ingredient}"

        headers = {
            "X-Api-Key": API_KEY
        }

        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=10
            )

            if response.status_code == 200:

                data = response.json()

                if len(data) > 0:

                    food = data[0]

                    # Uncomment this line if you want to debug
                    # print(food)

                    total["calories"] += float(
                        food.get("calories", 0) or 0
                    )

                    total["protein"] += float(
                        food.get("protein_g", 0) or 0
                    )

                    total["carbs"] += float(
                        food.get("carbohydrates_total_g", 0) or 0
                    )

                    total["fat"] += float(
                        food.get("fat_total_g", 0) or 0
                    )

        except Exception as e:
            print(f"Error processing {ingredient}: {e}")

    return total
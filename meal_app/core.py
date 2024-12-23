import requests
import random
import string

def load_list(file_path):
    """Load data from a text file into a list."""
    try:
        with open(file_path, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        print(f"File {file_path} not found.")
        return []

def fetch_single_menu(allergy=None, cuisine=None, main_ingredient=None):
    """Fetch a random menu with filtering criteria."""
    while True:
        try:
            # สุ่มตัวอักษรเพื่อค้นหาเมนู
            random_letter = random.choice(string.ascii_lowercase)
            url = f"https://www.themealdb.com/api/json/v1/1/search.php?f={random_letter}"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            meals = data.get("meals", [])

            if meals:
                for meal in meals:
                    # ดึงข้อมูลส่วนผสมจากเมนู
                    ingredients = [
                        meal.get(f"strIngredient{i}", "").lower()
                        for i in range(1, 21)
                        if meal.get(f"strIngredient{i}")
                    ]

                    # กรองเมนูตามตัวกรองที่ระบุ
                    if (
                        (not allergy or allergy not in ingredients) and
                        (not cuisine or cuisine.lower() in meal.get("strArea", "").lower()) and
                        (not main_ingredient or main_ingredient in ingredients)
                    ):
                        return {
                            "name": meal["strMeal"],
                            "picture": meal["strMealThumb"]
                        }
        except requests.RequestException as e:
            print(f"Error fetching meals: {e}, retrying...")


def fetch_menus_by_country(country):
    """Fetch menus by country."""
    url = f"https://www.themealdb.com/api/json/v1/1/filter.php?a={country}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        return data.get("meals", [])
    except requests.RequestException as e:
        print(f"Error fetching menus by country: {e}")
        return []

def fetch_recipe_by_name(menu_name):
    """Fetch recipe and video link by menu name."""
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={menu_name}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        meals = data.get("meals", [])
        if meals:
            meal = meals[0]
            return {
                "name": meal["strMeal"],
                "instructions": meal["strInstructions"],
                "youtube": meal.get("strYoutube"),
                "ingredients": [
                    (meal.get(f"strIngredient{i}"), meal.get(f"strMeasure{i}"))
                    for i in range(1, 21)
                    if meal.get(f"strIngredient{i}")
                ],
            }
    except requests.RequestException as e:
        print(f"Error fetching recipe: {e}")
        return None

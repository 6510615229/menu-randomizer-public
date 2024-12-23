from flask import Flask, request, render_template
import requests
import random
import string

app = Flask(__name__)

# Function 1: Fetch a single random menu with filtering criteria
def fetch_single_menu(allergy=None, cuisine=None, main_ingredient=None):
    while True:
        try:
            random_letter = random.choice(string.ascii_lowercase)
            url = f"https://www.themealdb.com/api/json/v1/1/search.php?f={random_letter}"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            meals = data.get("meals", [])

            if meals:
                for meal in meals:
                    ingredients = [
                        meal.get(f"strIngredient{i}", "").lower()
                        for i in range(1, 21)
                        if meal.get(f"strIngredient{i}")
                    ]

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

# Function 2: Fetch Menus by Country
def fetch_menus_by_country(country):
    url = f"https://www.themealdb.com/api/json/v1/1/filter.php?a={country}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        return data.get("meals", [])
    except requests.RequestException as e:
        print(f"Error fetching meals by country: {e}")
        return []

# Function 3: Fetch Recipe by Menu Name
def fetch_recipe_by_name(menu_name):
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={menu_name}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        meals = data.get("meals", [])
        if meals:
            meal = meals[0]
            recipe = {
                "name": meal["strMeal"],
                "instructions": meal["strInstructions"],
                "youtube": meal.get("strYoutube"),
                "ingredients": [
                    (meal.get(f"strIngredient{i}"), meal.get(f"strMeasure{i}"))
                    for i in range(1, 21)
                    if meal.get(f"strIngredient{i}")
                ]
            }
            return recipe
    except requests.RequestException as e:
        print(f"Error fetching recipe: {e}")
        return {}

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        action = request.form.get("action")
        if action == "single_menu":
            allergy = request.form.get("allergy", "").lower()
            cuisine = request.form.get("cuisine", "").lower()
            main_ingredient = request.form.get("main_ingredient", "").lower()
            menu = fetch_single_menu(allergy, cuisine, main_ingredient)
            return render_template("index.html", single_menu=menu)
        elif action == "menus_by_country":
            country = request.form.get("country")
            menus = fetch_menus_by_country(country)
            return render_template("index.html", country_menus=menus)
        elif action == "recipe_by_name":
            menu_name = request.form.get("menu_name")
            recipe = fetch_recipe_by_name(menu_name)
            return render_template("index.html", recipe=recipe)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

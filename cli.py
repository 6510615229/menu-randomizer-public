import argparse
from meal_app.core import fetch_single_menu, fetch_menus_by_country, fetch_recipe_by_name, load_list

def main():
    parser = argparse.ArgumentParser(description="Meal Finder CLI")
    parser.add_argument("--list", action="store_true", help="List available categories (countries or ingredients)")
    parser.add_argument("--r_menu", action="store_true", help="Get a random menu based on filters")
    parser.add_argument("--c_menu", type=str, help="Get menus by country (ex. app --c_name american)")
    parser.add_argument("--recipe", type=str, help="Get recipe and video link by menu name (ex. app --recipe 'New York cheesecake')")
    args = parser.parse_args()

    if args.list:
        print("Available lists:")
        print("  - c_list : List of countries (countries_list)")
        print("  - i_list : List of ingredients (ingredients_list)")
        selected_list = input("Enter the list you want to view (c_list or i_list): ").strip()
        if selected_list not in ["c_list", "i_list"]:
            print("Invalid list name. Please choose either 'c_list' or 'i_list'.")
            return
        try:
            if selected_list == "c_list":
                data = load_list("countries_list.txt")
            elif selected_list == "i_list":
                data = load_list("ingredients_list.txt")
            if not data:
                print("No data found in the selected list.")
            else:
                print("\n".join(data))
        except FileNotFoundError:
            print(f"File for {selected_list} not found.")

    elif args.r_menu:
        try:
            invalid_inputs = []

            # รับข้อมูล
            allergy = input("Enter an allergy (leave blank if none): ").strip().lower()
            if not allergy.replace(" ", "").isalpha() and allergy != "":
                invalid_inputs.append("allergy")

            country = input("Enter a country (leave blank if none): ").strip().lower()
            if not country.replace(" ", "").isalpha() and country != "":
                invalid_inputs.append("country")

            main_ingredient = input("Enter a main ingredient (leave blank if none): ").strip().lower()
            if not main_ingredient.replace(" ", "").isalpha() and main_ingredient != "":
                invalid_inputs.append("main ingredient")

            # ตรวจสอบว่ามี invalid input หรือไม่
            if invalid_inputs:
                print(f"Invalid input for: {', '.join(invalid_inputs)}. Please enter valid text or leave blank.")
                return

            # เรียกใช้งาน fetch_single_menu
            menu = fetch_single_menu(allergy=allergy, cuisine=country, main_ingredient=main_ingredient)
            if menu:
                print(f"Menu: {menu['name']}")
                print(f"Image: {menu['picture']}")
            else:
                print("No suitable menu found based on the provided filters.")
        except Exception as e:
            print(f"An error occurred while fetching the random menu: {e}")

    elif args.c_menu:
        try:
            country = args.c_menu.strip().lower()
            if not country.replace(" ", "").isalpha():
                print("Invalid")
                return

            menus = fetch_menus_by_country(country)
            if menus:
                print("\n".join([menu["strMeal"] for menu in menus]))
            else:
                print(f"No menus found for the country '{country}'. Please check the spelling or try another country.")
        except Exception:
            print("Invalid")

    elif args.recipe:
        try:
            menu_name = args.recipe.strip()
            if not menu_name.replace(" ", "").isalpha():
                print("Invalid input for recipe name. Please enter valid text.")
                return

            recipe = fetch_recipe_by_name(menu_name)
            if recipe:
                print(f"Recipe for {recipe['name']}:")
                print(f"Instructions: {recipe['instructions']}")
                print(f"Ingredients:")
                for ingredient, measure in recipe['ingredients']:
                    print(f"  - {measure} {ingredient}")
                if recipe["youtube"]:
                    print(f"Watch on YouTube: {recipe['youtube']}")
            else:
                print("No recipe found for this menu. Please check the spelling or try another menu.")
        except Exception as e:
            print(f"An error occurred while fetching the recipe: {e}")

if __name__ == "__main__":
    main()

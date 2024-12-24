import sys
import io
import typer
from rich.console import Console
from rich.table import Table
from meal_app.core import fetch_single_menu, fetch_menus_by_country, fetch_recipe_by_name, load_list

# ตั้งค่า stdout และ stderr ให้รองรับ UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

# ปิด option completion ใน help
app = typer.Typer(add_completion=False)

# สร้าง Console สำหรับ Rich
console = Console()


@app.command(name="list")
def list_categories(
    list_type: str = typer.Argument(None, help="Choose 'c_list' for countries or 'i_list' for ingredients.")
):
    """List available categories (countries or ingredients)."""
    if list_type is None:
        # แสดงตัวเลือกหลัก
        table = Table(title="Available Lists", style="bold cyan", border_style="cyan")
        table.add_column("Option", justify="left", style="cyan")
        table.add_column("Description", justify="left", style="white")
        table.add_row("c_list", "List of countries (countries_list)")
        table.add_row("i_list", "List of ingredients (ingredients_list)")
        table.add_row(
            "",
            "[bold green]Example: app list c_list[/] or [bold green]app list i_list[/]"
        )
        console.print(table)

    elif list_type == 'c_list':
        # แสดงรายการ countries_list และเรียงลำดับ
        data = load_list("countries_list.txt")
        if data:
            sorted_data = sorted(data)
            table = Table(title="Countries", style="bold cyan", border_style="cyan")
            for i in range(0, len(sorted_data), 5):
                table.add_row(", ".join(sorted_data[i:i+5]))
            console.print(table)
        else:
            console.print("[bold red]No data found in countries list.[/]")

    elif list_type == 'i_list':
        # แสดงรายการ ingredients_list และเรียงลำดับ
        data = load_list("ingredients_list.txt")
        if data:
            sorted_data = sorted(data)
            table = Table(title="Ingredients", style="bold cyan", border_style="cyan")
            for i in range(0, len(sorted_data), 5):
                table.add_row(", ".join(sorted_data[i:i+5]))
            console.print(table)
        else:
            console.print("[bold red]No data found in ingredients list.[/]")

    else:
        console.print("[bold red]Invalid list type. Please choose 'c_list' or 'i_list'.[/]")


@app.command(name="r_menu")
def r_menu(
    allergy: str = typer.Argument("", help="Enter an allergy (leave blank if none)"),
    country: str = typer.Argument("", help="Enter a country (leave blank if none)"),
    main_ingredient: str = typer.Argument("", help="Enter a main ingredient (leave blank if none)")
):
    """Get a random menu. Type 'app r_menu --help' for more available options"""
    console.print("\nFetching menu...", style="bold cyan")
    try:
        menu = fetch_single_menu(allergy=allergy, cuisine=country, main_ingredient=main_ingredient)
        if menu:
            table = Table(title="Menu Details", style="bold green", border_style="cyan")
            table.add_column("Property", style="cyan", justify="left")
            table.add_column("Value", style="white", justify="left")
            table.add_row("Menu Found", menu['name'])
            table.add_row("Image Link", menu['picture'])
            console.print(table)
        else:
            console.print("[bold red]No suitable menu found based on the provided filters.[/]")
    except Exception as e:
        console.print(f"[bold red]An error occurred: {e}[/]")



@app.command(name="c_menu")
def country_menu(
    country: str = typer.Argument(..., help="Enter a country name to fetch menus.")
):
    """Fetch menus for a given country."""
    console.print(f"\nFetching menus for [bold cyan]{country.capitalize()}[/]...", style="bold cyan")
    try:
        country = country.strip().lower()
        if not country.replace(" ", "").isalpha():
            console.print("[bold red]❌ Invalid country name. Please enter valid text.[/]")
            return

        menus = fetch_menus_by_country(country)
        if menus:
            table = Table(title=f"Menus for {country.capitalize()}", style="bold green", border_style="cyan")
            table.add_column("Menu", style="white")
            for menu in menus:
                table.add_row(menu['strMeal'])
            console.print(table)
        else:
            console.print("[bold red]No menus found for the given country.[/]")
    except Exception as e:
        console.print(f"[bold red]An error occurred: {e}[/]")


@app.command(name="recipe")
def recipe(
    menu_name: list[str] = typer.Argument(..., help="Enter the name of the menu to fetch its recipe.")
):
    """Get recipe and video link by menu name."""  
    menu_name = " ".join(menu_name)
    console.print(f"\nFetching recipe for [bold cyan]{menu_name}[/]...", style="bold cyan")
    try:
        recipe = fetch_recipe_by_name(menu_name)
        if recipe:
            table = Table(title=f"Recipe for {recipe['name']}", style="bold green", border_style="cyan")
            table.add_column("Property", style="cyan", justify="left")
            table.add_column("Details", style="white", justify="left")
            table.add_row("Instructions", recipe['instructions'])
            ingredients = "\n".join([f"{measure} {ingredient}" for ingredient, measure in recipe["ingredients"]])
            table.add_row("Ingredients", ingredients)
            if recipe.get("youtube"):
                table.add_row("YouTube", recipe['youtube'])
            console.print(table)
        else:
            console.print(f"[bold red]No recipe found for '{menu_name}'.[/]")
    except Exception as e:
        console.print(f"[bold red]An error occurred while fetching the recipe: {e}[/]")


if __name__ == "__main__":
    app()

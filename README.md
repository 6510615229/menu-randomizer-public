# Menu randomizer

If you all can't decide what to eat,
 Try this!
It will help you figure out what you should eat !!

## Features
- A random food system that will make your life easier

  • Identify foods you are allergic to, dislike, or don't have.

  • Specify the country of the food you want to eat.

  • Identify the ingredient you want to include in the meal.
  
  • RANDOM it!! 

---
### ----------DOCKER----------
## Installation for Docker
How to install for Docker?
1. Clone project:
   ```bash
    git clone https://github.com/cn330/g01-67_08.git
    cd g01-67_08
   ```
2. Setup virtual environment
    ```bash
    python -m venv venv
    . ./venv/Scripts/activate
    pip install -r requirements.txt
   ```
3. Run Docker
   ```bash
   docker compose build
   docker compose up -d
   ```
4. Open a new terminal that is not git bash. 
   ```bash
   docker exec -it meal-app /bin/sh #Now you can use the application through docker
   app --help #for each command detail
   ```
5. To compose down 
   ```bash
   docker compose down
   ```
---
### ======COMMANDLINE======
## Installation for Commandline
How to install Commandline?
1. Clone project:
   ```bash
    git clone https://github.com/cn330/g01-67_08.git
    cd g01-67_08
   ```
2. Setup virtual environment
    ```bash
    python -m venv venv
    . ./venv/Scripts/activate
    pip install -r requirements.txt
    pip install -e .
   ```
3. Run commandline
   ```bash
   app --help #for each command detail
   ```
## Credits
This project uses data provided by [TheMealDB](https://www.themealdb.com/). 

Special thanks to TheMealDB for providing an amazing free API for developers to explore food and recipes.

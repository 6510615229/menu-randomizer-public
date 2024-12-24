# Menu randomnizer

If you all can't decide what to eat,
 try this!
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
how to install for Docker?
1. Clone project:
   ```bash
    git clone https://github.com/cn330/g01-67_08.git
    cd g01-67_08
   ```
2. setup virtual environment
    ```bash
    python -m venv venv
    . ./venv/Scripts/activate
    pip install -r requirements.txt
   ```
3. run docker
   ```bash
   docker compose build
   docker compose up -d
   ```
4. Open new terminal that is not git bash. 
   ```bash
   docker exec -it meal-app /bin/sh #Now you can use application through docker
   app --help #for each command detail
   ```
5. To compose down 
   ```bash
   docker compose down
   ```
---
### ======COMMANDLINE======
## Installation for Commandline
how to install Commandline?
1. Clone project:
   ```bash
    git clone https://github.com/cn330/g01-67_08.git
    cd g01-67_08
   ```
2. setup virtual environment
    ```bash
    python -m venv venv
    . ./venv/Scripts/activate
    pip install -r requirements.txt
    pip install -e .
   ```
3. run commandline
   ```bash
   app --help #for each command detail
   ```
## Credits
This project uses data provided by [TheMealDB](https://www.themealdb.com/). 

Special thanks to TheMealDB for providing an amazing free API for developers to explore food and recipes.

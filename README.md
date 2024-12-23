# Menu randomnizer

If you all can't decide what to eat,
 try this!
It will help you figure out what you should eat !!

![Alt Text](image/image.png)
---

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

2. setup virtual environment
    ```bash
    python -m venv venv
    . ./venv/Scripts/activate
    pip install -r requirements.txt

3. run docker
   ```bash
   docker image build -t imhungry .
   docker run -d -p 8000:8000 imhungry

4. click link and enjoy your meal~❤️
    http://localhost:8000/ (ctrl + click for enter this link)

### ======COMANDLINE======
## Installation for Commandline
how to install Commandline?
1. Clone project:
   ```bash
    git clone https://github.com/cn330/g01-67_08.git
    cd g01-67_08

2. setup virtual environment
    ```bash
    python -m venv venv
    . ./venv/Scripts/activate
    pip install -r requirements.txt
    pip install -e .

3. run commandline
   ```bash
   app --help #for each command detail


# HOW TO USE THIS PROGRAM IN "DOCKER" ?
Our system will random your meal but you can serch for more information

1. First function there will be three boxes.

   First box you can fill an ingredient that you are allergic to, dislike, or don't have (optional).
   
   Second box you can fill your specify the country of the food you want to eat (optional).
   
   The last box you can fill your main ingredient that you want in the meal.

   After fill all three boxes click get menu the program will random a menu based from the info you fill in the boxes.  

2. Second function you will need to fill the box with country name and after click search it will show the list of menus from that country.

3. Third function you will need to fill the box with menu name and it will show a recipe of that menu.
 
*NOTE*
- keywords that you can use to fill in the box is in :

   • [contries_list List](./contries_list.txt)

   • [Ingredients List](./ingredients_list.txt)

- It is not necessary to fill in all boxes and you dont have to fill in anything if you dont want.

## Credits
This project uses data provided by [TheMealDB](https://www.themealdb.com/). 

Special thanks to TheMealDB for providing an amazing free API for developers to explore food and recipes.

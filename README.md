# random food for all hopeless "anything" man
If you all can't decide what to eat,
 try this!
It will help you figure out what you should eat!!

![Alt Text](images/image.png)
---

## Features
- A random food system that will make your life easier
  • Identify foods you are allergic to, dislike, or don't have.
  • Specify the country of the food you want to eat.
  • Identify the ingredient you want to include in the meal.
  • RANDOM it!! 

---

## Installation
how to install ?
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

# HOW TO USE for your hopeless guy?
Our sYsTEm will random your meal but u can serch for more information

1. First box you can fill your foods that you are allergic to, dislike, or don't have (optional).
   Second box you can fill your specify the country of the food you want to eat (optional).
   The last box you can fill your main ingredient that you want in the meal.

2. If your finish for your picky then click serch button for your random meal!

*NOTE*
- keywords that you can use to fill in the box is in :
   • contries_list.txt [contries_list List](./contries_list.txt)

   • ingredients_list.txt [Ingredients List](./ingredients_list.txt)

- It is not necessary to fill in all boxes and you dont have to fill in anything if you dont want.

## Credits
This project uses data provided by [TheMealDB](https://www.themealdb.com/). 

Special thanks to TheMealDB for providing an amazing free API for developers to explore food and recipes.

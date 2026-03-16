# Chapter 11: Magic Recipe Blocks (Functions) 🪄

**Time to complete:** 35 minutes
**Summary:** Learn how to create your own magic words in Python by wrapping code in a reusable **Function**!
**Prerequisites:** Chapters 1-10

---

## What is a Function? 🪄

We have been using built-in magic words this whole time:
- `print()` to show text
- `input()` to ask questions
- `int()` to transform text into numbers

But what if you wanted to build your *own* magic word from scratch?
A **Function** is like a custom recipe block. You write down the steps of the recipe once, give it a name, and then you can use that name over and over again to automatically run the block of code!

### Warm-up Activity 🧠
Imagine you have to ask your computer to draw a square, then color it blue, then spin it around. 
Instead of typing out all three instructions every time you want a square, you could name the recipe `magic_square()`!
Then, whenever you type `magic_square()`, it does all three things instantly!

## Defining Your Recipe: `def` 📝

To create a function, we have to **Define** it. We use the keyword `def`.

```python
def say_hello():
    print("Hello there!")
    print("Welcome to Python!")
    print("============")
```

### The Rules of `def`:
1. Use `def` in lowercase letters.
2. Give your function a name (like `say_hello`). No spaces allowed!
3. Add parentheses `()` and a colon `:` at the end.
4. The code underneath must be **indented**. Only indented code goes into the recipe!

### Running Your Recipe (Calling the Function) 🗣️

Defining a recipe doesn't actually run it. A cookbook doesn't make a cake!
To make it run, we have to **Call** the function by typing its name anywhere in our code.

```python
say_hello()
say_hello()
```
*Because we called it twice, it will run all three `print()` lines twice! That's 6 lines of code for the price of 2!*

---

## Giving Ingredients (Parameters) 🍎

The absolute coolest thing about functions is that we can give them ingredients to work with, right between the parentheses `()`. These ingredients are called **Parameters**.

```python
def greet_person(name):
    print("Hello", name, "it is nice to meet you!")

greet_person("Alex")
greet_person("Sam")
```
*When we call `greet_person("Alex")`, Python temporarily stores the word "Alex" into the `name` variable just for that function block!*

---

## Practice Time! 🏋️

**Exercise 11.1:** What keyword do we use to start building a new function?
A) `func`
B) `make`
C) `def`

**Exercise 11.2:** Look at this code. Will it print anything when I run it?
```python
def make_cake():
    print("Baking a cake!")
```
*(Hint: I wrote the recipe, but did I ever ask the computer to cook it?!)*

**Exercise 11.3:** We made a function: `def pet_dog(dog_name):`. What line of code do we write to call it and pass it the name "Buddy"?

---

## Mini-Project: The Holiday Card Printer 💌

Open `chapter-11-magic-recipe-blocks.py`. We are going to build a piece of code that prints out huge custom holiday cards just by calling one magic function!

```python
# Here is our magic recipe! It takes two ingredients: a name and a holiday!
def print_holiday_card(friend_name, holiday):
    print("*******************************")
    print(" Dear", friend_name, ",")
    print(" Wishing you a wonderful", holiday, "!")
    print(" From: Awesome Alex!")
    print("*******************************\n")

# Now we can print 3 beautiful cards using just 3 lines of code!
print_holiday_card("Sam", "Birthday")
print_holiday_card("Taylor", "Halloween")
print_holiday_card("Jordan", "New Year")
```

---

## 🚀 Extra Challenge!
Change the `print_holiday_card` function so that it takes **three** ingredients! Add a third one called `gift_idea`. Inside the function block, add a `print()` statement that says something like: *"I hope you get a [gift_idea]!"*

---

## 🏁 Recap & Quick Quiz

**Recap:** A **Function** is a reusable block of code that we create using the `def` keyword. We **Call** the function later using its name and parentheses `()`. We can pass **Parameters** inside the parentheses to customize how the function runs!

**Quiz:**
1. Why are functions useful?
2. What happens if you define a function with `def`, but never actually call it using its `name()`?
3. True or False: This is the correct way to call a function: `call my_function()`

You are a true Python wizard now! You have learned every major building block. Next is Chapter 12, our Grand Finale where we put it all together!

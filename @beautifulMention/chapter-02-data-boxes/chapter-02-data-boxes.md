# Chapter 2: Data Boxes (Variables) 📦

**Time to complete:** 30 minutes
**Summary:** Learn how to use "data boxes" (variables) to save words and numbers so you can use them again later!
**Prerequisites:** Chapter 1

---

## What is a Variable? 📦

Imagine you have a magic, labeled cardboard box. In this box, you can store your favorite toy. 
Later, if you want to play with the toy, you just look for the label on the box and take it out!

In Python, this magic box is called a **variable**. 
A variable is just a place to hold some information (like your name or your age) so that the computer can remember it and use it again!

### Warm-up Activity 🧠
What if you wanted to tell the computer your favorite color, your age, and your pet's name, and then ask the computer to print a story using them? If you had to type them out perfectly every single time, it would take super long! 
Instead, we can just save them in a box!

What name would you give a box holding your age? (Maybe `age`?)
What name would you give a box holding your dog's name? (Maybe `dog_name`?)

## How to Make a Data Box (Variable) ✏️

Making a variable is simple. We need two things:
1. The **name** of the box (like `my_name`)
2. The **thing** inside the box (like `"Alex"`)

We use the equals sign `=` to put the thing into the box!

### Tiny Example 1: Words (Strings)
```python
my_name = "Alex"
```
*We just made a box called `my_name` and put the word (String) `"Alex"` inside it!*

Wait, what is a **String**? A String is just computer-speak for a line of text. You always put Strings inside quote marks `""` so the computer knows it's text.

### Tiny Example 2: Numbers (Integers)
```python
my_age = 10
```
*We made a box called `my_age` and put the number `10` inside it! Notice how numbers don't need quote marks `""`? Numbers are called **Integers**.*

---

## Printing Your Variables 🖨️

Once we have our info in the boxes, we can use `print()` to show them!

```python
favorite_food = "Pizza"
print(favorite_food)
```
*This asks the computer to open the box named `favorite_food` and print what is inside: Pizza!*

We can also mix variables and text together to make a sentence! We use a comma `,` to stick things together.

```python
name = "Sam"
print("Hello there,", name)
```
*This will print: Hello there, Sam*

---

## Rules for Naming Your Boxes ⚠️

Computers can be picky about variable names. Let's follow the rules:
- **No spaces allowed!** If you want a space, use an underscore `_` (like `my_name`, not `my name`).
- **Start with a letter!** Don't use a number at the start (use `player1`, not `1player`).
- **Make it make sense!** If the box holds an age, name it `age`. Don't name it `banana`! 🍌

---

## Practice Time! 🏋️

**Exercise 2.1:** Which of these variable names is incorrect? Why?
A) `my_pet = "Dog"`
B) `2nd_pet = "Cat"`
C) `favorite_game = "Minecraft"`

**Exercise 2.2:** What will this code print out?
```python
score = 100
print("Your high score is:", score)
```

**Exercise 2.3:** Create a variable called `school` and set it to the name of your school. Then write the `print()` statement to print it out.

---

## Mini-Project: Mad-Libs Story Template! 📖

Let's write a funny story using variables! Open `chapter-02-data-boxes.py` to play.
You will see some variables at the top. Change what's *inside* the boxes to make the story super silly!

```python
# Create your variables
animal = "elephant"
place = "library"
food = "marshmallows"

# Let's print the story!
print("One day, a giant", animal, "walked into the", place, "!")
print("It was very hungry, so it started eating all the", food, "!")
```
*Try changing the animal to "penguin", the place to "swimming pool", and the food to "spaghetti" to see how the story changes!*

---

## 🏁 Recap & Quick Quiz

**Recap:** A variable is like a labeled box that holds information. We use `=` to put information inside it. Words go in quotes (`"Text"`) and numbers don't (`10`). We can use `print()` to see what is inside the box!

**Quiz:**
1. What does the `=` sign do when making a variable?
2. Why do we write `my_age` instead of `my age`?
3. True or False: This is correct: `age = "10"` (Hint: Is it a number or a string if it has quotes?)

You've learned how to save data in Python! Let's build a calculator in Chapter 3!

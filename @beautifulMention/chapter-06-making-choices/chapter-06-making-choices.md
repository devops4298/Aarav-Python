# Chapter 6: Making Choices (If/Else) 🔀

**Time to complete:** 35 minutes
**Summary:** Learn how to make your code super smart by making decisions using `if` and `else`!
**Prerequisites:** Chapters 1-5

---

## Turning "True" into Action! 🎬

In our last chapter, we learned how Python can calculate `True` or `False`. 
Let's talk about our Rollercoaster checker from before: It was cool to see the word `True` print on the screen if we were tall enough... but wouldn't it be cooler if Python could actually say: *"Please get on the ride!"* or *"Sorry, you are too short!"*

To make the computer do different things depending on whether an answer is True or False, we use something called **if statements**.

### Warm-up Activity 🧠
Think about the rules your parents give you.
**IF** it is raining outside... **THEN** you must wear a raincoat.
**ELSE** (otherwise)... **THEN** you can wear a t-shirt.

You just wrote a piece of programming logic in your head!

## The Magic Word: `if` 🚦

We use the word `if` to check a condition. If the condition is `True`, Python will run a special block of code underneath it. 

Here is what it looks like:
```python
is_raining = True

if is_raining == True:
    print("Put on your raincoat! ☔")
```

### The Rules of `if`:
1. Use the word `if` entirely in lowercase.
2. Put your condition next to it (like `is_raining == True` or `age > 10`).
3. You must put a **colon** `:` at the very end of that line!
4. The line underneath must be **indented** (pushed in with invisible spaces or the **TAB key**). This tells Python: "Only do this stuff if the condition is True!"

### Tiny Example 1: The Score
```python
score = 100

if score == 100:
    print("You won the grand prize! 🏆")
```
*If score is 100 (which it is!), it will print the message. If score was 50, it would just quietly skip the message entirely!*

---

## The Backup Plan: `else` ⬅️

What if the condition is `False`? We can give Python a backup plan using the word `else`! 

```python
score = 50

if score == 100:
    print("You won the grand prize! 🏆")
else:
    print("Nice try! Play again! 🎮")
```

### The Rules of `else`:
1. Use the word `else` exactly lined up with the `if`. 
2. Do not put a condition next to it (it is a catch-all backup plan).
3. Put a colon `:` right after `else:`.
4. Just like `if`, the code underneath must be **indented**!

---

## Multiple Choices with `elif` 🍕

Sometimes you have more than two choices. Python gives us a middle option called `elif` (which stands for Else If). 

```python
color = "purple"

if color == "blue":
    print("The sky is blue!")
elif color == "red":
    print("Tomatoes are red!")
elif color == "purple":
    print("Grapes are purple!")
else:
    print("I do not know that color!")
```
*Python checks them one by one until it finds a True one!*

---

## Practice Time! 🏋️

**Exercise 6.1:** What is missing at the end of the `if` line in this code?
```python
if temperature > 90
    print("It is super hot!")
```
*(Hint: It is two little dots!)*

**Exercise 6.2:** Look at this code. Which sentence will get printed?
```python
has_key = False

if has_key == True:
    print("Opening the treasure chest!")
else:
    print("The chest is locked!")
```

---

## Mini-Project: Text Adventure Choose-Your-Path! 🧗

Open `chapter-06-making-choices.py`. We are going to build a text-based adventure game where the player has to make life-or-death choices!

```python
print("You are walking in a dark forest. You reach a fork in the road.")
choice = input("Do you go 'left' or 'right'? ")

if choice == "left":
    print("You found a treasure chest full of gold! 💰")
elif choice == "right":
    print("Oh no! You woke up a sleeping dragon! 🐉 Run away!")
else:
    print("You stood still and got lost in the woods. Try again.")
```

---

## 🚀 Extra Challenge!
Change the mini-project so that after they go "left", they have to make another choice! Example: *Do you 'open' the chest or 'leave' it?* 
*(Hint: You can put an `if` statement **inside** another `if` statement, as long as you push it further inwards with spaces!)*

---

## 🏁 Recap & Quick Quiz

**Recap:** We use an `if` block to run code only if something is True. We use `else` to catch everything else when it is False. We use `elif` to test multiple conditions one by one. Don't forget your colons `:` and always indent!

**Quiz:**
1. What does the `:` character do in an `if` statement?
2. True or False: `else` always needs to have a condition next to it (like `else score == 0:`).
3. If a player types "up", what keyword would allow you to check for "up" right beneath an `if` statement?

Fantastic! You are building real games now! Get ready to make the computer repeat itself in Chapter 7 with Loops!

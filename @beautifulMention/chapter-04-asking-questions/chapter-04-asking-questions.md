# Chapter 4: The Talking Computer 🗣️

**Time to complete:** 30 minutes
**Summary:** Learn how to make Python listen to YOU by asking for input!
**Prerequisites:** Chapter 1, 2, and 3

---

## Talking Back to the Computer! 🎤

So far, we have been telling the computer to `print()` things for us to read. But what if we want to talk back to it?
Imagine playing a video game where the game asks, "What is your hero's name?" You type in your name, and the game uses it! 

We can do that in Python using a magic word called `input()`.

### Warm-up Activity 🧠
If `print()` is the computer's megaphone 📣 to talk to us...
What do you think `input()` is like? 
If you guessed that it's like a microphone 🎤 or a giant ear 👂 for the computer to listen to us, you are totally correct!

## Using `input()` 👂

When Python sees the word `input()`, it completely stops whatever it is doing and waits for you to type something on the keyboard and press the **ENTER** key.

Here is how we use it:
```python
name = input("What is your name? ")
```
What is happening here? 
1. Python prints out: *What is your name?*
2. Then, Python stops and waits for you to type an answer.
3. If you type "Alex" and press ENTER... Python takes the word "Alex" and stores it right into our data box (variable) called `name`!

### Tiny Example 1: Saying Hello
```python
your_name = input("Who am I talking to? ")
print("Nice to meet you,", your_name)
```
*If you type "Sam", it will print: Nice to meet you, Sam*

---

## ⚠️ A Very Important Warning About Numbers!

When you use `input()`, Python always assumes you are giving it words (a String). 
Even if you type the number `10`, Python thinks you typed the word `"10"`.

If we try to do math with words, things get really weird!
```python
age = input("How old are you? ") # Let's say we type 10
print(age + age)
```
Instead of `20`, Python will print `1010`! Because it just glued the word "10" and "10" together!

### How to Fix It: The `int()` Transformer Robot 🤖

If we want python to know we typed a real number so we can do math, we have to transform the word into an Integer (a number).
We do this using `int()`. Put the `int()` wrap around the `input()` like a big hug:

```python
# Look closely at how many parentheses there are!
age = int(input("How old are you? "))
print(age + 5)
```
*Now, if we type 10, Python transforms it into a real number, and `10 + 5` will print `15`!*

---

## Practice Time! 🏋️

**Exercise 4.1:** Write the code to ask the user "What is your favorite animal?" and store it in a variable called `animal`.

**Exercise 4.2:** True or False? If we want to ask the user for a number to do math with, we just use `input()`.
*(Hint: Remember the Transformer Robot!)*

**Exercise 4.3:** Look at this code. Will it print `15` or `105` if the user types 10?
```python
number = input("Give me a number: ")
print(number + "5")
```

---

## Mini-Project: Interactive Greeting Bot! 🤖

Let's make a bot that asks you questions and talks back to you! Open `chapter-04-asking-questions.py`.

```python
print("🤖 BEEP BOOP! I am the Greeting Bot!")

# Ask for a name (it's a word, so regular input is fine)
user_name = input("What is your name, human? ")

# Ask for an age (it's a number, so we need int! )
user_age = int(input("How old are you? "))

# Let's talk back!
print("Hello,", user_name, "!")
print("In 10 years, you will be", user_age + 10, "years old!")
```

---

## 🏁 Recap & Quick Quiz

**Recap:** `input()` asks the user a question and waits for them to type an answer. We catch their answer inside a variable (`answer = input("?")`). 
If we want them to type a number so we can do math, we have to wrap our input in `int()`.

**Quiz:**
1. What does Python do when it reaches an `input()` on the screen?
2. If I want to save someone's favorite color, what is the correct code?
   A) `input("What is your color?") = color`
   B) `color = input("What is your color?")`
3. Why do we need `int()` sometimes?

Great work! In the next chapter, we will teach the computer how to tell if things are True or False!

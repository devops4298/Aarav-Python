# Chapter 8: Keep Going Until... (While Loops) 🌀

**Time to complete:** 30 minutes
**Summary:** Learn how to make a tricky loop that keeps running forever... until
you tell it to stop using a `while` loop!
**Prerequisites:** Chapters 1-7

---

## What if we don't know how many times to repeat? 🤔

In the last chapter, we used a `for` loop to repeat things when we knew *exactly* how many times we wanted to do it (like counting down from 5). 

But what if we are playing a game of Tag? We don't say "We are going to play exactly 10 games." We say "We keep playing UNTIL it gets dark outside!"

In Python, we use a **while** loop for this.

### Warm-up Activity 🧠
Imagine you are asking your parents "Are we there yet?" in the car. 
You will keep asking them... **WHILE** the answer is "no".
As soon as the answer is "yes," you stop asking! You just invented a `while` loop.

## The `while` Loop 🌀

A `while` loop checks a condition (a Boolean, exactly like our `if` statements). 
If the condition is `True`, it runs the code block. Then it checks again! And it keeps running the code over and over as long as the condition stays `True`.

```python
sugar = 0

while sugar < 3:
    print("Mmm, eating a spoonful of sugar!")
    sugar = sugar + 1
```

Let's trace what happens:
1. `sugar` starts at 0. Is 0 less than 3? Yes (True!). 
2. It prints the message and adds 1 to `sugar`. Now `sugar` is 1.
3. It loops BACK to the top! Is 1 less than 3? Yes! Runs again.
4. When `sugar` hits 3, the loop stops completely!

### The Infinite Loop 😱

Because `while` loops run as long as the condition is True, you have to be careful! If you make a condition that NEVER becomes False, the computer will get stuck repeating it forever and ever! We call this an **Infinite Loop**.

```python
# WARNING! This will print forever!
# while True:
#     print("Ahh! Make it stop!")
```

If you accidentally make an infinite loop, don't worry! Your computer isn't broken. You can just tell the computer to stop the program by pressing **CTRL+C** on your keyboard.

---

## Practice Time! 🏋️

**Exercise 8.1:** Look at this code. How many times will it print "Hello"?
```python
x = 10
while x > 10:
    print("Hello")
```
*(Hint: Is 10 greater than 10? No! So it never even starts! The answer is 0 times!)*

**Exercise 8.2:** Which loop is better if we want to print a list of names exactly 5 times? `for` or `while`?

**Exercise 8.3:** What makes a `while` loop stop running?
A) When it gets tired.
B) When the condition becomes `False`.
C) When the condition becomes `True`.

---

## Mini-Project: Guess the Secret Number! 🔮

Open `chapter-08-keep-going-until.py`. Let's build a game where the computer picks a secret number, and you have to keep guessing UNTIL you get it right!

```python
print("I am thinking of a secret number between 1 and 10!")

secret_number = 7
guess = 0

# We will keep asking the user as long as they are WRONG!
while guess != secret_number:
    guess = int(input("What is your guess? "))
    
    if guess != secret_number:
        print("Incorrect! Try again!")

print("You guessed it! The secret number was 7!")
```
*(Notice the `!=` symbol? That means **NOT EQUAL**! It is the opposite of `==`!)*

---

## 🚀 Extra Challenge!
Can you add an `if / elif` inside the loop to give the player a hint if their guess is too high or too low? 
*(Hint: Use `if guess > secret_number:` to print "Too high!" and `elif guess < secret_number:` to print "Too low!")*

---

## 🏁 Recap & Quick Quiz

**Recap:** We use a `while` loop to repeat code as long as a condition is `True`. We use the `!=` operator to see if two things are NOT equal. We have to be careful not to make Infinite loops that run forever!

**Quiz:**
1. When does a `while` loop stop running?
2. What does `!=` mean?
3. True or False: This code will run forever:
```python
number = 1
while number < 5:
    print("Hello")
# Oh no, we forgot to add 1 to number!
```

You are doing amazing! You mastered the trickiest loop. In Chapter 9, we are going to learn how to store many things inside a single magic backpack called a List!

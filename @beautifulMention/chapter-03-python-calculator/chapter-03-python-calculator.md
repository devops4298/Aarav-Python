# Chapter 3: Python's Calculator 🧮

**Time to complete:** 30 minutes
**Summary:** Learn how to make Python do all your math homework for you! We will use basic math symbols to add, subtract, multiply, and divide.
**Prerequisites:** Chapter 1 and 2

---

## Python is a Super Calculator ⚡

Did you know that computers are basically giant, extremely fast calculators? They love working with numbers!
If you ever need help with math, Python is your best friend. It can add numbers, subtract them, and even do super long multiplication in a blink of an eye.

### Warm-up Activity 🧠
What if you wanted to know what `100 + 50` is? How do you think we can ask Python to figure it out for us? 
If you guessed using our `print()` megaphone and some numbers, you are a genius! 🧠

## The Math Symbols (Operators) ➕➖✖️➗

In math class, you learned symbols like `+` and `-`. Python uses those too, but for multiplying and dividing, it uses special symbols on the keyboard.
These math symbols are called **Operators** in computer-speak.

Here is your secret decoder ring for Python Math:

- **Addition (+):** `5 + 3` (equals 8)
- **Subtraction (-):** `10 - 4` (equals 6)
- **Multiplication (*):** `4 * 2` (equals 8). Notice we use the asterisk `*` (shift+8 on the keyboard) instead of an `x`!
- **Division (/):** `10 / 2` (equals 5). Notice we use the forward slash `/`!

### Tiny Example 1: Simple Math
```python
print(10 + 5)
```
*Python will look at `10 + 5`, solve it, and then print just the answer: `15` on the screen!*

### Tiny Example 2: Math with Variables
Remember our data boxes (variables) from the last chapter? We can do math with them too!
```python
apples = 5
bananas = 3
total_fruit = apples + bananas
print("Total number of fruit:", total_fruit)
```
*First, Python grabs `5` and `3` from the boxes. Then it adds them to make `8`. Then it stores `8` in a new box called `total_fruit`!*

---

## The Order of Math 🚂

Just like reading a book from left to right, Python reads math from left to right.
But, just like in your math class, Multiplication `*` and Division `/` are stronger than Addition `+` and Subtraction `-`. 
Python will always do the stronger math first!

```python
print(10 + 5 * 2)
```
*Python does `5 * 2` first to get `10`, and then adds `10 + 10` to get `20`.*

If you want the addition to happen first, you can use parentheses `()`, just like giving it a hug!
```python
print( (10 + 5) * 2 )
```
*Because `10 + 5` had a hug `()`, Python does it first to get `15`. Then `15 * 2` is `30`!*

---

## Practice Time! 🏋️

**Exercise 3.1:** Write down the Python code to multiply 7 by 8 and print the answer.

**Exercise 3.2:** What will this code print out?
```python
cookies = 12
friends = 4
cookies_per_friend = cookies / friends
print(cookies_per_friend)
```

**Exercise 3.3:** What is wrong with this code? How would you fix it so it multiplies?
`print("10" x "5")`

*(Hint: `x` is a letter! And quotes `""` are for words!)*

---

## Mini-Project: Age in Days Calculator! 🎂

Open our file `chapter-03-python-calculator.py`. We are going to build a calculator that figures out exactly how many days old you are! 

```python
# How many days are in a single year?
days_in_year = 365

# How old are you?
my_age = 10

# Let's let Python do the math!
age_in_days = days_in_year * my_age

# Print out the amazing result!
print("I am", my_age, "years old!")
print("That means I am roughly", age_in_days, "days old!")
```

---

## 🚀 Extra Challenge!
Can you modify the code to figure out how many *hours* old you are? 
*(Hint: First find how many days old you are. Then, since there are 24 hours in a day, multiply your total days by 24!)*

---

## 🏁 Recap & Quick Quiz

**Recap:** Python can do math using operators: `+` for plus, `-` for minus, `*` for times, and `/` for divide. We can do math inside our `print()` or inside variables! We group math up with parentheses `()` if we want it done first.

**Quiz:**
1. What symbol do we use in Python for Multiplication?
2. What symbol do we use in Python for Division?
3. What will `print(10 + 10)` show on the screen? (Will it show `10 + 10` or will it show `20`?)

You are a Python math wizard! 🧙‍♂️ Ready to teach your computer how to ask questions in Chapter 4?

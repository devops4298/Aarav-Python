# Chapter 5: True, False, and Comparing ⚖️

**Time to complete:** 25 minutes
**Summary:** Learn how Python answers yes or no questions using magic words `True` and `False`!
**Prerequisites:** Chapters 1-4

---

## The Computer's "Yes" and "No" 🚦

Up until now, our variables (boxes) could hold words (`"Pizza"`) or numbers (`10`).
Today, we are going to learn a brand-new type of data box called a **Boolean**! 

A **Boolean** (pronounced boo-lee-an) is simply Python's way of saying **True** (Yes) or **False** (No).

### Warm-up Activity 🧠
If I asked you this question: *"Is a dog a type of animal?"*, what would you say? Yes! (True)
If I asked you: *"Is the sky green?"*, what would you say? No! (False)

Python does the same thing, but it uses the words `True` and `False` (with a capital T and F!).

```python
is_coding_fun = True
is_ice_cream_hot = False

print(is_coding_fun)
```

## How to Ask Python Questions: Comparisons ⚖️

What makes Booleans really amazing is that Python can figure them out on its own! 
All we have to do is show Python two things and ask it to **compare** them (like weighing them on a scale).

Here is the secret comparison decoder ring:

- **Greater Than (`>`):** Is the first number bigger? `10 > 5` (True!)
- **Less Than (`<`):** Is the first number smaller? `2 < 100` (True!)
- **Equal To (`==`):** Are they exactly the same? `5 == 5` (True!) 

*(Wait! Why are there two equals signs `==`? Remember, in Python, a single equals sign `=` means "put this into a variable box". We had to invent a double equals sign `==` to mean "are these two things identical?"!)*

### Tiny Example 1: Math Questions
```python
print(100 > 1)   # Python will print True!
print(5 == 10)   # Python will print False!
```

### Tiny Example 2: Comparing Variables
```python
my_age = 10
big_brother_age = 14

print("Am I older than my brother?")
print(my_age > big_brother_age)   # Prints False!
```

---

## Comparing Words (Strings) 🔡

You don't just have to compare numbers. Python can also compare words! 

```python
print("Cat" == "Dog")   # False!
print("Pizza" == "Pizza") # True!
```

But be careful! Python cares about capital letters!
```python
print("apple" == "Apple") # False! (One has a capital A)
```

---

## Practice Time! 🏋️

**Exercise 5.1:** What will Python print for `print(10 < 20)`? (True or False?)

**Exercise 5.2:** Which symbol do we use to check if two things are exactly the same?
A) `>=`
B) `==`
C) `=`

**Exercise 5.3:** Will this code print True or False?
```python
player_score = 50
winning_score = 100
print(player_score == winning_score)
```

---

## Mini-Project: The Rollercoaster Height Checker! 🎢

Open up `chapter-05-true-false-comparing.py`. Let's build a program for a theme park!
To get onto the super-fast mega-coaster, you have to be taller than 48 inches. 

```python
print("🎢 Welcome to the MEGA-COASTER!")

# We ask the user for their height in inches
# We use int() and input() to grab a number!
user_height = int(input("How tall are you in inches? "))

required_height = 48

# Let's ask Python: Are they tall enough?
is_tall_enough = (user_height > required_height)

# Print out the truth!
print("Are you tall enough to ride?")
print(is_tall_enough)
```

---

## 🚀 Extra Challenge!
Change the mini-project so that the user has to be *exactly* 10 years old to enter a special secret club. 
*(Hint: You will need to ask for their age using `input()`, and then use the `==` comparison symbol!)*

---

## 🏁 Recap & Quick Quiz

**Recap:** A Boolean is a type of data that can only be `True` or `False`. We can make Python give us Booleans by asking it to compare two things using `<`, `>`, or `==`. 

**Quiz:**
1. What does a Boolean store?
2. What is the difference between `=` and `==`?
3. If I have `print(5 < 2)`, what word will show up on the screen?

Amazing! You now know how to get Python to calculate True and False. In Chapter 6, we will use this to make choices!

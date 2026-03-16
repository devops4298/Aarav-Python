# Chapter 11: Magic Recipe Blocks (Functions) (Cheatsheet) 🪄

### 🪄 What is a Function?
- A **Function** is a custom, reusable block of code (like a recipe) that you can name and use over and over again.

### 📝 Defining the Recipe: `def`
- Use the word `def` (lowercase) to build a function.
- Give it a name without spaces, followed by parentheses `()` and a colon `:`.
- The code inside the function must be **indented**!

**Example:**
```python
def say_hello():
    print("Hello there!")
    print("Welcome!")
```

### 🗣️ Calling the Function
- Writing the recipe (`def`) doesn't run it. To run it, you must **Call** it by typing its name with parentheses `()`.

**Example:**
```python
say_hello()
```

### 🍎 Ingredients (Parameters)
- You can pass information (ingredients) into your function so it can use them! These are called **Parameters**.

**Example:**
```python
def greet(name):
    print("Hello", name)

greet("Alex") # Prints: Hello Alex
```

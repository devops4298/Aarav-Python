# Chapter 8: Keep Going Until... (While Loops) (Cheatsheet) 🌀

### 🌀 What is a `while` Loop?
- A loop that repeats code over and over *as long as* a condition is `True`. 
- Used when we don't know exactly how many times something needs to run (unlike a `for` loop).

**Example:**
```python
sugar = 0
while sugar < 3:
    print("Eating sugar")
    sugar = sugar + 1
```

### 😱 The Infinite Loop Warning
- A `while` loop runs forever if the condition never becomes `False`.
- Make sure something inside the loop will eventually make the condition `False`!
- If your program gets stuck, press **CTRL+C** to stop it.

### ❌ Not Equal (`!=`)
- The opposite of `==`. Checks if two things are *different*.
- Useful in `while` loops (e.g., keep running *while* answer is *not equal* to the secret passode).

**Example:**
```python
while guess != secret:
    guess = input("Try again: ")
```

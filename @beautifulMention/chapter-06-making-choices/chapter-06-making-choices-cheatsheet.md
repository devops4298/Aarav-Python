# Chapter 6: Making Choices (If/Else) (Cheatsheet) 🔀

### 🚦 The Magic Word: `if`
- Checks a condition to see if it's `True`. If it is, Python runs the code block underneath.
- **Rules:**
  1. Use lowercase `if`.
  2. Put a condition next to it (e.g., `score == 100`).
  3. Must end the line with a colon `:`.
  4. The code underneath must be **indented** (pushed in).

**Example:**
```python
if score == 100:
    print("You win!")
```

### ⬅️ The Backup Plan: `else`
- Acts as a catch-all if the `if` condition was `False`.
- Has no condition next to it. Ends with a colon `:`.

**Example:**
```python
if score == 100:
    print("You win!")
else:
    print("Try again!")
```

### 🍕 Multiple Choices: `elif` (Else If)
- Provides middle options between `if` and `else`.
- Python checks conditions one by one from top to bottom.

**Example:**
```python
if color == "blue":
    print("Like the sky.")
elif color == "red":
    print("Like an apple.")
else:
    print("I don't know that color!")
```

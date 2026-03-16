# Chapter 7: The Looping Machine (For Loops) (Cheatsheet) 🔄

### 🔁 What is a Loop?
- A loop lets the computer repeat an action over and over without copying and pasting code.

### 🔄 Python's `for` Loop
- Used when we know *exactly* how many times we want to repeat something.
- **Syntax**: `for variable_name in range(number):`

### 🔢 The `range()` Function
Computers always start counting at 0!
- `range(5)`: Runs 5 times. (Counts: 0, 1, 2, 3, 4)
- `range(1, 6)`: Runs 5 times. Starts at 1 and stops *before* 6. (Counts: 1, 2, 3, 4, 5)
- `range(5, 0, -1)`: Counts backwards! Starts at 5, stops before 0, goes down by -1. (Counts: 5, 4, 3, 2, 1)

### 🚨 Golden Rules for Loops
1. **The Colon (`:`)**: Must put a colon at the end of the `for` line!
2. **Indentation**: Any code you want to repeat *must* be indented underneath.

### ⏳ The `time` module
- Use `import time` at the top of the file.
- Use `time.sleep(1)` inside a loop to wait 1 second before doing the next loop.

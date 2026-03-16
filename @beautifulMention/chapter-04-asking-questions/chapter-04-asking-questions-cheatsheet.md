# Chapter 4: The Talking Computer (Cheatsheet) 🗣️

### 🎤 Listening to YOU: `input()`
- Stops the computer and waits for you to type an answer and press **ENTER**.
- Acts like a microphone for Python!
- Whatever you type goes straight into the variable box.
  
**Example:**
```python
name = input("What is your name? ")
```
  
### ⚠️ The Math Trap
- `input()` **always** thinks you typed words (a String), even if you typed a number like `10`.
- If you try to do `10 + 10` using `input()`, Python glues the strings together to make `1010`!

### 🤖 The `int()` Transformer Robot
- Wrap the `input()` with `int()` to tell Python you actually typed a real number!
- "Hug" the input code with parentheses: `int(...)`.

**Example:**
```python
age = int(input("How old are you? "))
print(age + 5)
```

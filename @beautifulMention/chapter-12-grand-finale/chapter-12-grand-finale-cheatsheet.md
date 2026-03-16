# Chapter 12: The Grand Finale! (Cheatsheet) 🎉

### 🎓 You Are a Master Coder!
We can combine all the coding tools we've learned to build complete programs (like games, apps, and calculators).
Here is everything in your Python toolbox:

1. 🖨️ **`print()` and `input()`**: Making the computer talk and listen to humans.
2. 📦 **Variables and Math**: Saving numbers/text and doing math instantly.
3. ⚖️ **Comparisons & Conditionals**: Using `<`, `>`, `==` to ask true/false questions, and `if`, `elif`, `else` to make decisions based on the answers.
4. 🔄 **Loops**: Repeating code automatically using `for` (when you know exactly how many times) and `while` (keep going until a condition changes).
5. 🎒 **Lists & Dictionaries**: Organizing and storing large amounts of data in a single place.
6. 🪄 **Functions**: Creating reusable recipes (`def`) with custom ingredients (parameters) to keep code clean and save time.

### 💡 Example: A Mini Quiz Setup
```python
score = 0

def ask_question(question, correct_answer):
    guess = input(question)
    if guess == correct_answer:
        print("Correct!")
        return 1
    else:
        print("Wrong!")
        return 0

# Asking questions and tracking the score
score = score + ask_question("What is 2 + 2? ", "4")
print("Total score:", score)
```

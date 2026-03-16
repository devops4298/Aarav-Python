# Chapter 12: The Grand Finale! 🎉

**Time to complete:** 45 minutes
**Summary:** Put everything you've learned together into one final master project: The School Subject Quiz Game!
**Prerequisites:** Chapters 1-11

---

## You Are a Master Coder! 🎓

Let's look back at everything you've learned in the last 11 Chapters:
- 🖨️ **`print()` and `input()`**: Making the computer talk and listen to humans.
- 📦 **Variables and Math**: Saving numbers and doing math in the blink of an eye.
- ⚖️ **Comparisons & Conditionals**: Using `<`, `>`, `==`, `if`, `elif`, and `else` to make choices.
- 🔄 **Loops**: Making the computer repeat code using `for` and `while`.
- 🎒 **Lists & Dictionaries**: Storing huge amounts of data and translating it.
- 🪄 **Functions**: Writing your own reusable recipes to save time.

If you can use all these tools together, you can build almost *anything*. Video games, websites, calculators, apps that run on phones... it's all built from the exact same blocks you just learned!

### Warm-up Activity 🧠
For your final challenge, we are going to build a **Quiz Game!**
Take a piece of paper and write down the steps for how a Quiz Game should work.
*(For example: Step 1. Start game. Step 2. Set score to 0. Step 3. Ask question...)*

## Designing Our Quiz Game 📝

When building a big project, we should always break it down piece by piece. Here is our plan:
1. Make a **Variable** `score = 0` to hold their points.
2. Build a **Function** `def check_answer(guess, correct_answer):` that gives them a point if they are right.
3. Use a **Dictionary** or **List** to hold the questions.
4. Use a **For Loop** to ask all the questions!
5. Use **If/Else** statements to print their final grade!

---

## 🏆 Final Project: The School Quiz Game! 🎓

Open up `chapter-12-grand-finale.py`. You will see a fully working Python program!
Look closely at the comments inside the code. Can you recognize all the concepts we learned playing together?

```python
# Welcome to the Grand Finale!
print("🎓 Welcome to the Big School Quiz! 🎓")

# Our variable keeps track of the score!
score = 0

# A Magic Function to check answers!
def ask_question(question_text, correct_answer):
    print("\n" + question_text)
    # The magical input() tool
    player_guess = input("Your answer: ")
    
    # Let's comparison check it!
    if player_guess.lower() == correct_answer.lower():
        print("DING DING! Correct! 🌟")
        return 1  # This throws a point back out of the function
    else:
        print("BZZT! Incorrect! ❌ The answer was:", correct_answer)
        return 0  # No points!

# Let's ask our questions using the function and adding to the score variable!
score = score + ask_question("What is 5 x 5?", "25")
score = score + ask_question("What color is the sky?", "blue")
score = score + ask_question("How many legs does a spider have?", "8")

# Decisions! If/Else based on the final score.
print("\n--- FINAL SCORE ---")
print("You got", score, "points!")

if score == 3:
    print("Perfect score! You are a genius! 👑")
elif score == 2:
    print("Great job! Almost perfect! 👍")
else:
    print("Good try! Better luck next time! 📚")
```

---

## 🚀 The Ultimate Challenge!
Can you customize the quiz game?
- Add 5 more questions to the test!
- Add a math question that requires them to type a number.
- Change the `if/else` block at the bottom to give different messages for higher scores!

---

## What is next? 🐍

You did it! You completed the Python for Kids course. You are an official Python Programmer. 
You can now start learning how to draw shapes using the `turtle` module, or even start building simple games using a module called `Pygame`!

The magic of coding is that if you can imagine it, you can program it. Keep exploring, have fun, and happy coding! 🎉

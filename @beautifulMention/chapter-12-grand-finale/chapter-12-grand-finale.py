# Chapter 12: The Grand Finale! 🎉
# Final Master Project: The School Quiz Game!

# We are going to use EVERYTHING we learned:
# Variables, Inputs, Math, If/Else, Functions, and Strings!
# Look closely and see if you can recognize them all!

print("===========================================")
print("🎓 WELCOME TO THE ULTIMATE KNOWLEDGE QUIZ! 🎓")
print("===========================================")

# Step 1: Variable to track our score!
score = 0

# Step 2: Let's create a magic function that asks the question, 
# gets the input from the player, and returns 1 point if they are right!
# We use .lower() to make their answer totally lowercase, so "Blue" and "BLUE" 
# both count as correct if the answer is "blue"!

def ask_question(question_text, correct_answer):
    # Print the question
    print("\n" + question_text)
    
    # Get the player's guess using an input box
    player_guess = input("Your answer: ")
    
    # Comparison time! If/Else block!
    if player_guess.lower() == correct_answer.lower():
        print("✨ DING DING! Correct! ✨")
        
        # 'return' is a secret function word that passes a value back out
        # We are returning 1 to give them 1 point!
        return 1 
    else:
        print("❌ BZZZT! Incorrect! The right answer was:", correct_answer)
        # Returning 0 because they get 0 points!
        return 0

# Step 3: Let's start the game! 
# We update our score variable by calling our function and adding whatever
# point value it returns (1 or 0). 

print("Get ready...")

score = score + ask_question("What is the name of our solar system's star?", "sun")
score = score + ask_question("What is 10 x 5?", "50")
score = score + ask_question("What is the fastest land animal?", "cheetah")
score = score + ask_question("How many legs does an insect have?", "6")

# Step 4: The Final Grade!
# Another If/Else block using our math comparison operators ( >, == )

print("\n===========================================")
print("--- FINAL SCORE ---")
print("You earned", score, "out of 4 points!")

if score == 4:
    print("Perfect score! You are a genius! 👑")
elif score > 1:
    print("Great job! Almost perfect! 👍")
else:
    print("Good try! Better luck next time! 📚")

print("Thanks for playing the master game!")

# ---------------------------------------------------------
# 🚀 The Ultimate Challenge!
# Can you add 3 more questions of your own?
# Just add three more 'score = score + ask_question(...)' lines!
# Don't forget to update the Final Score printout to say "out of 7"!
# ---------------------------------------------------------

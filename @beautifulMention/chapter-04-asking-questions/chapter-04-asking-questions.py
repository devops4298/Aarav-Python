# Chapter 4: The Talking Computer 🗣️
# Mini-Project: Interactive Greeting Bot!

# We will use input() to talk to the user and ask them questions!
# Then we will save their answers in variables so the Bot can respond.

print("==================================")
print("🤖 BEEP BOOP! I am the Greeting Bot!")
print("==================================")

# Step 1: Ask for the user's name. 
# We don't need int() here because names are just words (Strings).
user_name = input("What is your name, human? ")

# Step 2: Greet the user by their name!
print("It is very nice to meet you,", user_name, "!")

# Step 3: Ask for their age.
# Since age is a NUMBER and we want to do math later, we MUST use int().
# Pay attention to the two closing parentheses '))' at the end!
user_age = int(input("How old are you in Earth years? "))

# Step 4: Let the bot do some math with the age!
future_age = user_age + 10

# Step 5: Tell the user their future!
print("Wow,", user_age, "is a great age to be!")
print("Did you know that in 10 years, you will be", future_age, "years old?")
print("BEEP BOOP! Goodbye, my friend!")

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Add a question asking the user what their favorite food is.
# Store it in a variable called 'food'.
# Then make the bot say: "Yum! I also love eating [food]!"
# ---------------------------------------------------------

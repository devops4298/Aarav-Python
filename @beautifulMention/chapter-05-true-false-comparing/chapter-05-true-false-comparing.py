# Chapter 5: True, False, and Comparing ⚖️
# Mini-Project: The Rollercoaster Height Checker!

# We will use comparisons (like > and <) to see if someone
# is tall enough to ride the super fast Mega-Coaster!

print("===========================================")
print("🎢 Welcome to the Python MEGA-COASTER! 🎢")
print("===========================================")

# Step 1: Let's create a variable for how tall you MUST be to ride.
# You have to be over 48 inches tall to ride this coaster safely.
required_height = 48

# Step 2: Use an 'input()' enclosed in an 'int()' so we get a real number
# representing the player's height. 
# Don't forget the double parenthesis '))'!
user_height = int(input("How tall are you in inches? "))

# Step 3: Now we compare! 
# We throw the user's height and the required height on a scale.
# We are asking: "Is user_height GREATER THAN (>) required_height?"
# This will answer with True or False! Let's store that answer in a box.
is_tall_enough = (user_height > required_height)

# Step 4: Print the answer! 
print("Hmm, let me check my coaster safety manual...")
print("Checking... checking...")

print("Are you tall enough to ride?")

# This will print True if they are over 48, or False if they are not!
print("The answer is:", is_tall_enough)

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Let's check if the player's favorite color is exactly "blue"!
# Ask the user: "What is your favorite color?" using a regular input().
# Check if it equals (==) the word "blue".
# Print the result (True or False)!
# ---------------------------------------------------------

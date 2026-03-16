# Chapter 9: Packing a Backpack (Lists) 🎒
# Mini-Project: Random Nickname Generator!

# Python lists are perfect for holding a bunch of choices.
# Let's import a secret Python tool called 'random'. 
# This lets us blindfold the computer and ask it to pick things at random!
import random

print("===========================================")
print("🤖 The Wacky Nickname Generator! 🤖")
print("===========================================")

# Step 1: Let's create our lists! 
# We use square brackets [ ] and separate items with commas ,
# Feel free to change these words or add your own using "quotes"!

first_names = ["Captain", "Doctor", "Professor", "Sir", "Madame", "Chef"]
silly_words = ["Wobble", "Giggle", "Snort", "Banana", "Pickle", "Jelly"]
animals = ["Panda", "Penguin", "Monkey", "Shark", "Dragon", "Kangaroo"]

# Step 2: Ask the user if they are ready!
input("Press ENTER to generate your legendary new nickname...")

# Step 3: Let the computer pick from the lists!
# random.choice() acts like reaching your hand into a bag and pulling one out blindfolded!
picked_title = random.choice(first_names)
picked_word = random.choice(silly_words)
picked_animal = random.choice(animals)

# Step 4: Print it out using commas to stitch them together!
print("\nDrumroll please...\n")
print("From now on, you shall be known as...")
print("✨", picked_title, picked_word, picked_animal, "✨")

# Try running this file a few times! Notice how you get a different name every time!

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Let's add an adjective list!
# Create a list called 'colors' = ["Blue", "Red", "Sparkly"]
# Pick a random color and add it right before the animal name!
# So your name becomes: Captain Banana Blue Panda!
# ---------------------------------------------------------

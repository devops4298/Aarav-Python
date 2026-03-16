# Chapter 6: Making Choices (If/Else) 🔀
# Mini-Project: Text Adventure Choose-Your-Path!

# We will use 'if', 'elif', and 'else' to build
# a game where the player's choices decide the ending!

print("===========================================")
print("🏰 Welcome to the Mysterious Castle Game! 🏰")
print("===========================================")

print("You are standing in front of a spooky castle.")
print("There is a large wooden door and an open window.")

# Step 1: Let the user type their choice using input()
# We are storing their sentence in the variable 'choice'
choice = input("Do you want to go through the 'door' or the 'window'? ")

# Step 2: Let's use if/elif/else to see what they typed!
# Notice how we use a double equals == to check if the string matches!
# Notice the colons : at the end of the lines!
# Notice the spaces (indentation) before the print() statements!

if choice == "door":
    print("CREAAAAK! You open the door slowly...")
    print("You step inside and find a giant feast waiting for you. 🍗🍰")
    print("You win! Huzzah!")

elif choice == "window":
    print("You carefully climb through the window...")
    print("Splash! You fell straight into the castle moat! 🌊")
    print("A friendly fish swims by. Game over!")

else:
    # If they did not type 'door' OR 'window', this is our backup plan!
    print("You decided to do something else entirely.")
    print("You get bored and walk back home. The end.")

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Nesting: Can you add a second choice?!
# Inside the 'door' choice, ask a new input() question:
# "Do you eat the 'cake' or the 'chicken'?"
# Then, use a new nested 'if', 'elif' right underneath that
# to see what happens based on their new choice!
# ---------------------------------------------------------

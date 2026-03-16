# Chapter 11: Magic Recipe Blocks (Functions) 🪄
# Mini-Project: The Holiday Card Printer!

# Functions let us write code ONE time, giving it a name, 
# and running it whenever we want without re-typing it!
# It's like building our own mini-program block.

print("===========================================")
print("💌 The Magic Holiday Card Generator! 💌")
print("===========================================")

# Step 1: Tell Python we are Defining (def) a new function.
# We will call it 'print_holiday_card'.
# It needs two "ingredients" (Parameters) to work: 
#   1. friend_name
#   2. holiday
# Notice the colon : and the indentation underneath!

def print_holiday_card(friend_name, holiday):
    
    # Everything indented here runs when we call the function!
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(" Dear", friend_name, ",")
    print("") # This just prints a blank line
    print(" I hope you have an absolutely")
    print(" amazing and wonderful", holiday, "!")
    print("")
    print(" Your best friend,")
    print(" The Python Coder!")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")

# Step 2: Call the function!
# If we don't call it, Python just ignores the recipe.
# We give it our two ingredients separated by commas inside the parentheses!

print_holiday_card("Sam", "Birthday")
print_holiday_card("Taylor", "Halloween")
print_holiday_card("Jordan", "New Year")
print_holiday_card("Grandma", "Weekend")

# Wow! Look how much text just printed from only 4 lines of code at the end!
# That is the power of functions!

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Create a brand new function!
# Name it: `def print_warning(danger_level):`
# Make it print a scary warning message using the danger_level inside!
# Then call it: `print_warning("SUPER HIGH")`
# ---------------------------------------------------------

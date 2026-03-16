# Chapter 7: The Looping Machine (For Loops) 🔄
# Mini-Project: Rocket Launch Countdown!

# We will use a 'for' loop to repeat code multiple times.
# We are building a rocket countdown timer!

# This is a secret Python tool. It gives us a new helper 
# called 'time.sleep()', which pauses the computer!
import time

print("===========================================")
print("🛰️ Mission Control to Rocket: Ready to Launch! 🛰️")
print("===========================================")

# Step 1: Create our loop using 'for', a variable 'count', and 'range()'
# range(5, 0, -1) means:
#   Start at 5
#   Stop right before 0
#   Step backwards by -1 every time
# (Don't forget the colon and the spaces for indentation!)

for count in range(5, 0, -1):
    # Everything indented right here is INSIDE the loop.
    # It will run exactly 5 times (for 5, 4, 3, 2, 1)

    print("T-Minus:", count, "...")
    
    # We use time.sleep(1) to make the computer pause and wait for 1 entire second!
    # Otherwise, computers are so fast it would count down instantly!
    time.sleep(1) 

# Step 2: Blast off! 
# We put this OUTSIDE the loop (no spaces before it) so it only runs ONCE
# at the very end when the loop is totally finished.
print("🔥🔥🚀 BLAST OFF into outer space!! 🚀🔥🔥")

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Let's count UP instead of DOWN!
# Create a new loop: `for stars in range(1, 6):`
# Print out the variable `stars` to count upward from 1 to 5
# after the rocket has launched.
# ---------------------------------------------------------

# Chapter 8: Keep Going Until... (While Loops) 🌀
# Mini-Project: Guess the Secret Number!

# We will use a 'while' loop to keep the game running
# UNTIL the player correctly guesses the secret number!

print("===========================================")
print("🔮 Welcome to the Number Guessing Game! 🔮")
print("===========================================")

# Step 1: Set the secret number! 
secret_number = 7

# Step 2: Create a variable to hold the player's guess.
# We set it to 0 right now just to start the game!
guess = 0

print("I am thinking of a secret number between 1 and 10.")
print("Can you guess what it is?")

# Step 3: Our 'while' loop!
# Wait, what does != mean? It means "Not Equal!"
# So this loop reads: "While the player's guess is NOT EQUAL to the secret number..."
while guess != secret_number:
    
    # Step 4: Ask the player for a guess inside the loop using input()
    # Don't forget int() because we want a number!
    guess = int(input("Enter your guess: "))
    
    # Step 5: Check if they got it wrong, so we can give a hint!
    # If they are wrong, the loop will circle back to the top automatically!
    if guess != secret_number:
        print("BZZZZT! Incorrect! Try again.")

# Step 6: The Winner's Circle!
# When do we reach this line of code?
# Only when 'guess == secret_number', because that's when the loop becomes False and breaks!
# That means they won!
print("✨ Ding Ding Ding! You guessed it! ✨")
print("The secret number was", secret_number, "!")
print("Thanks for playing!")

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Add hints! Inside the loop, change the "Incorrect" message.
# Add an `if guess > secret_number:` to print "Hint: Too high!"
# Add an `elif guess < secret_number:` to print "Hint: Too low!"
# ---------------------------------------------------------

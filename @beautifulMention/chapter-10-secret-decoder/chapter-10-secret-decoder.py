# Chapter 10: The Secret Decoder (Dictionaries) 🕵️
# Mini-Project: The Secret Decoder Ring!

# Dictionaries are perfect for translating things. 
# We map a Key (a normal word) to a Value (a secret code word).

print("===========================================")
print("🕵️  Welcome to the Super Secret Spy Agency! 🕵️")
print("===========================================")

# Step 1: Create our dictionary! 
# We use curly braces { } and colons : to map Keys to Values.
# Don't forget commas , between pairs!

spy_codes = {
    "hello": "alpha",
    "meet me": "bravo",
    "at the park": "charlie",
    "midnight": "delta"
}

# Step 2: Show the spy their translation options
print("\nWords you can translate: hello, meet me, at the park, midnight\n")

# Step 3: Use an input() to ask the spy what they want to translate!
# We set it to lowercase just in case they type "HELLO".
word = input("Enter a word to translate: ")

# Step 4: Search the dictionary and print the secret code.
# The 'in' keyword checks if the word exists as a Key in our dictionary!
# Because if we ask for a Key that isn't there, Python gets mad.

if word in spy_codes:
    print("TRANSLATING...")
    print("Your secret code is: ==[", spy_codes[word], "]==")
else:
    print("ERROR! Sorry Spy, that word is not in the secret manual!")

# ---------------------------------------------------------
# 🚀 Extra Challenge: 
# Let's turn this into an English to Spanish dictionary!
# Rename `spy_codes` to `spanish`
# Change the pairs to: "hello": "hola", "dog": "perro", "cat": "gato"
# Ask the user for an English word and print out the Spanish one!
# ---------------------------------------------------------

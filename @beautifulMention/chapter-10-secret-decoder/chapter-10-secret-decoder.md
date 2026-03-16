# Chapter 10: The Secret Decoder (Dictionaries) 🕵️

**Time to complete:** 30 minutes
**Summary:** Learn how to create a Dictionary in Python to connect words together like a secret spy decoder ring!
**Prerequisites:** Chapters 1-9

---

## What is a Dictionary? 📖

In the real world, if you don't know what a word means, you look it up in a dictionary. You search for the word, and next to it is the definition!

We can do exactly this in Python! But instead of words and definitions, we use **Keys** and **Values**. 
A Python Dictionary is like a giant contact list or a secret translation ring. 

### Warm-up Activity 🧠
Imagine you are making a list of your friends' favorite animals.
- Alex -> Dog
- Sam -> Cat
- Taylor -> Bird

Alex is the **Key** (the thing we look up).
Dog is the **Value** (the answer we get out!).

## Making a Dictionary in Python 🗂️

To make a dictionary, we use **curly braces**: `{ }`. (They look like little mustaches!)
We connect a Key and a Value using a colon `:`. 
And if we have more than one pair, we separate them with commas `,`.

```python
favorite_animals = {"Alex": "Dog", "Sam": "Cat", "Taylor": "Bird"}
```
*We just made a dictionary! Make sure the spelling is perfect.*

## Looking Things Up 🔍

If we want to know Sam's favorite animal, we don't have to search the whole list. We just ask the dictionary for the **Key** named "Sam"!

To look it up, we take our dictionary name and stick square brackets `[ ]` on the end with the Key inside.

```python
print( favorite_animals["Sam"] )
```
*Python looks at "Sam", and immediately prints out: Cat!*

---

## Adding and Updating Words ✏️

What if we made a new friend named Jamie, and her favorite animal is a "Horse"?
We just tell the dictionary to add a new Key!

```python
favorite_animals["Jamie"] = "Horse"
```
*Now Jamie is in the dictionary! It's that easy!*

What if Alex decides he likes "Frogs" instead of Dogs?
We just overwrite it using the same code!
```python
favorite_animals["Alex"] = "Frog"
```
*Python deletes "Dog" and replaces it with "Frog".*

---

## Practice Time! 🏋️

**Exercise 10.1:** What symbols do we use to make a dictionary?
A) Square brackets `[ ]`
B) Parentheses `( )`
C) Curly braces `{ }`

**Exercise 10.2:** Look at this code:
```python
ages = {"Mom": 35, "Dad": 40, "Me": 10}
print(ages["Dad"])
```
What number will print on the screen?

**Exercise 10.3:** If I want to add my little sister, "Lily", who is 5 years old, to my `ages` dictionary, what line of code do I type?

---

## Mini-Project: The Secret Decoder Ring! 🕵️

Open `chapter-10-secret-decoder.py`. We are going to build a spy translation program that can decode a secret message!

```python
print("🕵️ Welcome to the Super Secret Spy Agency! 🕵️")

# Our secret translation dictionary!
# It maps boring words into super secret code words.
spy_codes = {
    "hello": "alpha",
    "meet me": "bravo",
    "at the park": "charlie"
}

# The Spy types a normal message...
word = input("Enter a message to translate (hello, meet me, at the park): ")

# We translate it!
if word in spy_codes:
    print("Your secret code is:", spy_codes[word])
else:
    print("Wait! That word is top secret, I do not know it!")
```
*Notice we used `in` to ask Python if the word is inside our dictionary first!*

---

## 🚀 Extra Challenge!
Change the mini-project so you are translating English words into Spanish words!
Make a new dictionary called `spanish = {"hello": "hola", "cat": "gato", "dog": "perro"}`.
Ask the user to type an English word and print out the Spanish version!

---

## 🏁 Recap & Quick Quiz

**Recap:** A Dictionary uses curly braces `{ }` and maps a **Key** to a **Value** using a colon `:`. We look up values using square brackets `[ ]`. We can add or change items by assigning a new value to a key!

**Quiz:**
1. In `pizza = {"cheese": 1, "pepperoni": 2}`, what is "cheese"? A Key or a Value?
2. In the same dictionary, what is 2? A Key or a Value?
3. True or False: You can only store strings (words) inside dictionaries, not numbers.

You are officially a Python Spy now! In Chapter 11, we will learn how to build our own super tools using Functions!

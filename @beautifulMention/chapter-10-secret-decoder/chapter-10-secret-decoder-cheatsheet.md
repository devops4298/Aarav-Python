# Chapter 10: The Secret Decoder (Dictionaries) (Cheatsheet) 🕵️

### 📖 What is a Dictionary?
- A structure that connects a **Key** (the thing you look up) to a **Value** (the answer you get).
- Just like a real dictionary connecting a word to its definition, or a contact list connecting a name to a phone number.

### 🗂️ Making a Dictionary
- Use **curly braces** `{ }`.
- Use a **colon** `:` to connect a Key and a Value.
- Separate pairs with a **comma** `,`.

**Example:**
```python
favorite_animals = {"Alex": "Dog", "Sam": "Cat"}
```

### 🔍 Looking Things Up
- To find a Value, ask the dictionary for the Key using square brackets `[ ]`.

**Example:**
```python
print(favorite_animals["Sam"]) # Prints: Cat
```

### ✏️ Adding and Updating
- Add a new pair or change an existing one by assigning a new Value to a Key.

**Example:**
```python
# Adding a new person
favorite_animals["Jamie"] = "Horse"

# Changing an existing person
favorite_animals["Alex"] = "Frog"
```

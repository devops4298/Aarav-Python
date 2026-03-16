# Chapter 9: Packing a Backpack (Lists) (Cheatsheet) 🎒

### 🎒 The Magic Backpack: Lists
- A **List** is a single variable that can hold multiple items inside it.
- **Syntax**: Use square brackets `[ ]` and separate items with commas `,`.

**Example:**
```python
backpack = ["Tent", "Flashlight", "Snacks"]
```

### 🧲 Pulling Items Out (Index)
- Every item in a list has a numbered spot called an **Index**.
- **Rule**: We always start counting at `0`!
  - `0`: "Tent"
  - `1`: "Flashlight"
  - `2`: "Snacks"
- To grab an item, use the list name and square brackets: `backpack[1]` gives you `"Flashlight"`.

### ➕➖ Adding and Removing
- **Add to the end**: `.append()`
  - Example: `backpack.append("Water Bottle")`
- **Remove from the list**: `.remove()`
  - Example: `backpack.remove("Tent")`

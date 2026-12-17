"""
Lesson 08: Lists
Topics: creating lists, indexing, slicing, modifying lists, and common operations
Author: Tran Ngoc
"""

# --- 1. Creating Lists ---
# A list stores multiple values in a single variable.
languages = ["Python", "Java", "C++"]
scores = [8, 9, 7, 10]
mixed_values = ["Ngoc", 19, True]

print("Languages:", languages)
print("Scores:", scores)
print("Mixed values:", mixed_values)

# An empty list can be useful when data will be added later.
tasks = []
print("Tasks:", tasks)


# --- 2. Accessing List Items ---
# Indexing starts at 0, not 1.
print("First language:", languages[0])
print("Second language:", languages[1])
print("Last language:", languages[-1])

# Negative indexes count from the end of the list.
print("Second-to-last language:", languages[-2])

# The length tells us how many items are in the list.
print("Number of languages:", len(languages))


# --- 3. Slicing ---
# Syntax: list[start:stop]
# The start index is included; the stop index is excluded.
print("First two languages:", languages[0:2])
print("From the second item:", languages[1:])
print("First two scores:", scores[:2])
print("Copy of scores:", scores[:])

# A step can skip items.
numbers = [0, 1, 2, 3, 4, 5]
print("Every second number:", numbers[::2])
print("Reversed copy:", numbers[::-1])


# --- 4. Updating a List ---
# Lists are mutable: their items can be changed after creation.
languages[1] = "JavaScript"
print("After updating an item:", languages)

languages.append("C#")            # Add one item to the end.
languages.insert(1, "Java")       # Insert an item at a chosen index.
languages.extend(["Go", "Rust"])  # Add multiple items.
print("After adding items:", languages)


# --- 5. Removing Items ---
languages.remove("C#")  # Remove the first matching value.
last_language = languages.pop()  # Remove and return the last item.
second_language = languages.pop(1)  # Remove and return item at index 1.

print("Removed last item:", last_language)
print("Removed item at index 1:", second_language)
print("After removing items:", languages)

# clear() removes every item but keeps the list variable.
temporary_items = ["pen", "book"]
temporary_items.clear()
print("After clear():", temporary_items)


# --- 6. Checking and Counting Items ---
devices = ["laptop", "phone", "tablet", "phone"]

print("Is laptop in the list?", "laptop" in devices)
print("Is camera not in the list?", "camera" not in devices)
print("Number of phones:", devices.count("phone"))
print("Index of tablet:", devices.index("tablet"))


# --- 7. Sorting and Useful Built-in Functions ---
prices = [120, 45, 300, 80]

prices.sort()  # Sorts the original list in ascending order.
print("Ascending:", prices)

prices.sort(reverse=True)
print("Descending:", prices)

print("Minimum price:", min(prices))
print("Maximum price:", max(prices))
print("Total price:", sum(prices))

# reverse() changes the order of the original list.
prices.reverse()
print("After reverse():", prices)


# --- 8. A Small Practical Example ---
# Store weekly study hours and calculate a few basic statistics.
study_hours = [2, 3, 1, 4, 2, 3, 5]

total_hours = sum(study_hours)
number_of_days = len(study_hours)
average_hours = total_hours / number_of_days

print("Study hours:", study_hours)
print("Total hours:", total_hours)
print("Average hours per day:", round(average_hours, 2))

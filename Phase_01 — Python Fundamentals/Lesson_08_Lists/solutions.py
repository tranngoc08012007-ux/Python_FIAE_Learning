"""
Lesson 08: Lists - Solutions
Author: Tran Ngoc

Run this file to review the example solutions.
"""

# --- Exercise 1: Create and Access a List ---
favorite_foods = ["pho", "banh mi", "cao lau", "com tam"]

print("First food:", favorite_foods[0])
print("Third food:", favorite_foods[2])
print("Last food:", favorite_foods[-1])
print("Number of foods:", len(favorite_foods))


# --- Exercise 2: Slicing ---
numbers = [10, 20, 30, 40, 50, 60]

print("First three:", numbers[:3])
print("Last two:", numbers[-2:])
print("Without first and last:", numbers[1:-1])
print("Every second number:", numbers[::2])


# --- Exercise 3: Update and Add Items ---
programming_languages = ["Python", "Java", "C++"]

programming_languages[2] = "C#"
programming_languages.append("JavaScript")
programming_languages.insert(1, "Go")
programming_languages.extend(["Rust", "Kotlin"])

print("Programming languages:", programming_languages)


# --- Exercise 4: Remove Items ---
shopping_list = ["milk", "bread", "eggs", "coffee", "bread"]

shopping_list.remove("bread")
removed_item = shopping_list.pop()

print("Removed item:", removed_item)
print("Updated shopping list:", shopping_list)


# --- Exercise 5: Check and Count ---
attendees = ["Anna", "Minh", "David", "Anna", "Linh", "Anna"]

print("Minh is attending:", "Minh" in attendees)
print("Peter is not attending:", "Peter" not in attendees)
print("Number of Annas:", attendees.count("Anna"))
print("David's index:", attendees.index("David"))


# --- Exercise 6: Basic Statistics ---
monthly_expenses = [120, 95, 150, 80, 110]

print("Lowest expense:", min(monthly_expenses))
print("Highest expense:", max(monthly_expenses))
print("Total expenses:", sum(monthly_expenses))
print("Average expense:", sum(monthly_expenses) / len(monthly_expenses))


# --- Exercise 7: Sort a List ---
exam_scores = [78, 92, 65, 88, 92, 71]

exam_scores.sort()
print("Ascending order:", exam_scores)

exam_scores.sort(reverse=True)
print("Descending order:", exam_scores)


# --- Exercise 8: Simple Inventory Update ---
inventory = ["keyboard", "mouse", "monitor"]

inventory.append("webcam")
inventory.insert(1, "headset")
inventory.remove("mouse")

print("Monitor available:", "monitor" in inventory)
print("Final inventory:", inventory)
print("Number of items:", len(inventory))


# --- Exercise 9: Personal Study Tracker ---
study_hours = [2, 3, 1, 4, 2]

total_hours = sum(study_hours)
average_hours = total_hours / len(study_hours)
highest_hours = max(study_hours)

print("Study hours:", study_hours)
print("Total hours:", total_hours)
print("Average hours per day:", average_hours)
print("Highest hours in one day:", highest_hours)

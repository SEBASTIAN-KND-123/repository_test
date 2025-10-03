# --- Sorting Lists ---

# 1. Simple List (Numerical)
numbers = [40, 10, 50, 20, 30]

# Sorts the list IN PLACE (modifies the original list)
numbers.sort() 
print("1. Sorted List (In-place):", numbers)

# Creates a NEW sorted list, leaving the original unchanged
random_order = [9, 1, 8, 2, 7]
sorted_list = sorted(random_order)
print("2. New Sorted List:", sorted_list)
print("   Original List (Unchanged):", random_order)

# Reverse Sorting
numbers.sort(reverse=True)
print("3. Reverse Sorted List:", numbers)

# Sorting a List of Strings (Alphabetical)
names = ["Charlie", "Alice", "Bob", "Eve"]
names.sort()
print("4. Sorted List of Strings:", names)

# --- Sorting Dictionaries ---

# Note: Dictionaries in Python are inherently unordered collections of key-value pairs.
# When we "sort" a dictionary, we are usually sorting its items (keys or values)
# and storing the result as a list of tuples, since dictionaries are based on insertion order (Python 3.7+).

data = {
    "apple": 5,
    "banana": 2,
    "cherry": 8,
    "date": 1
}

# 5. Sort by Key (Alphabetically)
# The 'sorted()' function is applied to the dictionary's keys, and the result is a list of keys.
sorted_by_key = sorted(data.keys())
print("\n5. Sorted by Key (Alphabetical):", sorted_by_key)


# 6. Sort by Value (Numerical)
# We use the 'key' argument in the sorted() function with a lambda to specify the sort criterion.
# item[1] refers to the value (the second element in the (key, value) tuple).
sorted_by_value_items = sorted(data.items(), key=lambda item: item[1])
print("6. Sorted by Value (List of Tuples):", sorted_by_value_items)

# Example: Converting the sorted list of tuples back into a dict (Python 3.7+ preserves order)
sorted_dict_by_value = dict(sorted_by_value_items)
print("   Re-formed Dictionary (by value):", sorted_dict_by_value)

# --- Custom Sorting on a List of Dictionaries ---

# This is a very common scenario in web scraping/data processing.
students = [
    {"name": "Jack", "score": 85, "age": 22},
    {"name": "Anna", "score": 92, "age": 20},
    {"name": "Zoe", "score": 78, "age": 24}
]

# 7. Custom Sort: Sort by 'score'
# The lambda function tells 'sorted' to use the 'score' key from each dictionary for comparison.
sorted_by_score = sorted(students, key=lambda student: student["score"], reverse=True)
print("\n7. Custom Sort (by score, descending):")
for student in sorted_by_score:
    print(f"   Name: {student['name']}, Score: {student['score']}")
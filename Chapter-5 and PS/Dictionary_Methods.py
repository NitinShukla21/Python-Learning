marks = {
    "nitin": 100,
    "sachin": 90,
    "rahul": 80
}

# ===== DICTIONARY METHODS =====

# 1. items() - Returns view of (key, value) pairs
print("1. items():", marks.items())

# 2. keys() - Returns view of all keys
print("2. keys():", marks.keys())

# 3. values() - Returns view of all values
print("3. values():", marks.values())

# 4. get(key, default) - Returns value for key, or default if not found
print("4. get('nitin'):", marks.get('nitin'))
print("4. get('Shivam', 'Not found'):", marks.get('Shivam', 'Not found'))

# 5. update() - Updates dictionary with key-value pairs
marks.update({"sachin": 95})   
print("5. After update({'sachin': 95}):", marks)

# 6. pop(key, default) - Removes and returns value for key
popped = marks.pop("rahul", "Not found")
print("6. pop('rahul'):", popped, "| Remaining:", marks)

# 7. popitem() - Removes and returns last (key, value) pair
marks["shivam"] = 88
item = marks.popitem()
print("7. popitem():", item, "| Remaining:", marks)

# 8. clear() - Removes all items from dictionary
temp_dict = {"a": 1, "b": 2}
temp_dict.clear()
print("8. clear():", temp_dict)

# 9. copy() - Returns shallow copy of dictionary
marks_copy = marks.copy()
print("9. copy():", marks_copy)

# 10. setdefault(key, default) - Returns value, or sets and returns default
marks.setdefault("nitin", 100)
marks.setdefault("aman", 75)
print("10. setdefault():", marks)

# 11. fromkeys(keys, value) - Creates dictionary from keys with same value
new_dict = dict.fromkeys(["x", "y", "z"], 0)
print("11. fromkeys():", new_dict)

# 12. len() - Returns number of items
print("12. len():", len(marks))

# 13. in operator - Checks if key exists
print("13. 'nitin' in marks:", 'nitin' in marks)

# 14. del - Deletes key-value pair
del marks['nitin']
print("14. After del marks['nitin']:", marks)


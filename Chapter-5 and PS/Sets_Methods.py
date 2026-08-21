s = {1, 2, 3, 4, 5, "nitin"}
print(s, type(s))

# ===== SET METHODS =====

# 1. add() - Adds single element to set
s.add(6)
print("1. add(6):", s)

# 2. remove() - Removes element (raises error if not found)
s2 = {1, 2, 3, 4, 5}
s2.remove(3)
print("2. remove(3):", s2)

# 3. discard() - Removes element (no error if not found)
s2.discard(10)
print("3. discard(10):", s2)

# 4. pop() - Removes and returns arbitrary element
s3 = {7, 8, 9}
popped = s3.pop()
print("4. pop():", popped, "| Remaining:", s3)

# 5. clear() - Removes all elements
s4 = {1, 2, 3}
s4.clear()
print("5. clear():", s4)

# 6. copy() - Returns shallow copy of set
s5 = {10, 20, 30}
s5_copy = s5.copy()
print("6. copy():", s5_copy)

# 7. len() - Returns number of elements
s6 = {1, 2, 3, 4, 5}
print("7. len():", len(s6))

# 8. in operator - Checks if element exists
print("8. 3 in {1,2,3}:", 3 in {1, 2, 3})

# ===== SET OPERATIONS =====

# 9. union() or | - Combines all elements from sets
set_a = {1, 2, 3}
set_b = {3, 4, 5}
print("9. union(): {1,2,3} | {3,4,5} =", set_a.union(set_b))
print("   or set_a | set_b =", set_a | set_b)

# 10. intersection() or & - Common elements
print("10. intersection(): {1,2,3} & {3,4,5} =", set_a.intersection(set_b))
print("    or set_a & set_b =", set_a & set_b)

# 11. difference() or - - Elements in first set only
print("11. difference(): {1,2,3} - {3,4,5} =", set_a.difference(set_b))
print("    or set_a - set_b =", set_a - set_b)

# 12. symmetric_difference() or ^ - Elements not in both
print("12. symmetric_difference(): {1,2,3} ^ {3,4,5} =", set_a.symmetric_difference(set_b))
print("    or set_a ^ set_b =", set_a ^ set_b)

# 13. issubset() - Checks if all elements are in another set
print("13. issubset(): {1,2} <= {1,2,3} =", {1, 2}.issubset({1, 2, 3}))

# 14. issuperset() - Checks if contains all elements of another
print("14. issuperset(): {1,2,3} >= {1,2} =", {1, 2, 3}.issuperset({1, 2}))

# 15. isdisjoint() - Checks if no common elements
print("15. isdisjoint(): {1,2}.isdisjoint({3,4}) =", {1, 2}.isdisjoint({3, 4}))

# ===== MODIFYING SET OPERATIONS =====

# 16. update() or |= - Adds all elements from another set
s7 = {1, 2}
s7.update({3, 4})
print("16. update({3,4}):", s7)

# 17. intersection_update() or &= - Keeps only common elements
s8 = {1, 2, 3, 4}
s8.intersection_update({2, 3, 4, 5})
print("17. intersection_update({2,3,4,5}):", s8)

# 18. difference_update() or -= - Removes elements found in another set
s9 = {1, 2, 3, 4}
s9.difference_update({2, 4})
print("18. difference_update({2,4}):", s9)

# 19. symmetric_difference_update() or ^= - Keeps only unique elements
s10 = {1, 2, 3, 4}
s10.symmetric_difference_update({3, 4, 5, 6})
print("19. symmetric_difference_update({3,4,5,6}):", s10)


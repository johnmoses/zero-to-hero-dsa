# Python code demonstrating Hash Set usage

# 1. Create a new hash set
# Sets in Python are implemented using hash tables.
fruits = set()

# 2. Add elements to the set
# The add() operation has an average time complexity of O(1).
fruits.add("apple")
fruits.add("banana")
fruits.add("orange")

print(f"Set after adding initial fruits: {fruits}")

# 3. Adding a duplicate element
# The set will ignore the duplicate "apple" because sets only store unique elements.
fruits.add("apple")
print(f"Set after adding a duplicate 'apple': {fruits}")

# 4. Check if an element exists in the set
# The 'in' operator (contains) has an average time complexity of O(1).
if "banana" in fruits:
    print("\nYes, 'banana' is in the set.")
else:
    print("\nNo, 'banana' is not in the set.")

if "grape" in fruits:
    print("Yes, 'grape' is in the set.")
else:
    print("No, 'grape' is not in the set.")

# 5. Remove an element from the set
# The remove() operation has an average time complexity of O(1).
fruits.remove("orange")
print(f"\nSet after removing 'orange': {fruits}")

# Use discard() to remove an element without raising an error if it's not present
fruits.discard("grape") # 'grape' is not in the set, but no error is raised
print(f"Set after discarding 'grape': {fruits}")


# 6. Get the size of the set
# The len() function has a time complexity of O(1).
print(f"\nThe number of elements in the set is: {len(fruits)}")

# 7. Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Union: all unique elements from both sets
union_set = set_a.union(set_b)
print(f"\nUnion of {set_a} and {set_b}: {union_set}")

# Intersection: elements that are in both sets
intersection_set = set_a.intersection(set_b)
print(f"Intersection of {set_a} and {set_b}: {intersection_set}")

# Difference: elements in set_a but not in set_b
difference_set = set_a.difference(set_b)
print(f"Difference of {set_a} and {set_b}: {difference_set}")

# Custom Comparator - Python Example

# A list of dictionaries, where each dictionary represents a student.
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 85}
]

# The goal is to sort the students based on two criteria:
# 1. Primary sort key: 'grade' in descending order (highest grade first).
# 2. Secondary sort key: 'name' in ascending (alphabetical) order, used as a tie-breaker.

# We use Python's built-in `sorted()` function, which can take a `key` argument.
# The `key` argument is a function that returns a value to be used for comparison.
# Here, we use a lambda function to create a tuple `(-x["grade"], x["name"])` for each student.
#
# How the tuple works for sorting:
# - Python compares tuples element by element. It first compares the first elements of two tuples.
#   If they are different, that determines the order. If they are the same, it moves to the
#   second element, and so on.
#
# - The first element of our tuple is `-x["grade"]`. By negating the grade, we reverse the
#   natural numerical order, effectively sorting in descending order. For example, 92 becomes -92
#   and 85 becomes -85. Since -92 is less than -85, Bob (92) will come before Alice (85).
#
# - The second element is `x["name"]`. If two students have the same grade (e.g., Alice and Charlie),
#   their first tuple elements will be equal (-85 and -85). Python then compares the second elements,
#   which are the names ("Alice" and "Charlie"). Since strings are sorted alphabetically, "Alice"
#   comes before "Charlie".

sorted_students = sorted(students, key=lambda x: (-x["grade"], x["name"]))

# The final sorted list will be:
# 1. Bob (grade 92)
# 2. Alice (grade 85) - comes before Charlie because 'A' < 'C'
# 3. Charlie (grade 85)
print(sorted_students)


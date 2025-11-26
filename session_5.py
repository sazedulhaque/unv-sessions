fruits = ["apple", "banana", "cherry"]
print(fruits)
# Adding elements
fruits.append("date")  # Add to end: ['apple', 'banana', 'cherry', 'date']
print(fruits)
fruits.insert(1, "blueberry")  # Insert at index: ['apple', 'blueberry', 'banana', ...]

fruits.extend(["fig", "grape"])  # Add multiple items

# Removing elements
fruits.remove("banana")  # Remove first occurrence
popped = fruits.pop()  # Remove and return last item
popped = fruits.pop(0)  # Remove and return item at index 0
fruits.clear()  # Remove all items

# Other useful methods
numbers = [3, 1, 4, 1, 5, 9, 2]
numbers.sort()  # Sort in place: [1, 1, 2, 3, 4, 5, 9]
numbers.reverse()  # Reverse in place
count = numbers.count(1)  # Count occurrences: 2
index = numbers.index(4)  # Find first index of value: 2
copy = numbers.copy()  # Create a shallow copy


# --------Basic syntax: [expression for item in iterable]

# Traditional way
squares = []
for x in range(10):
    squares.append(x**2)

# List comprehension way
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]
# [0, 4, 16, 36, 64]

# More examples
words = ["hello", "world", "python"]
uppercase = [word.upper() for word in words]
# ['HELLO', 'WORLD', 'PYTHON']

lengths = [len(word) for word in words]
# [5, 5, 6]

# Nested comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]


# --------Creating tuples-------- #
empty_tuple = ()
single_item = (1,)  # Note the comma - required for single item
coordinates = (10, 20)
mixed_tuple = (1, "hello", 3.14, True)

# Tuple unpacking
x, y = coordinates
print(x, y)  # Output: 10 20

# # Tuples are immutable
my_tuple = (1, 2, 3)
my_tuple[0] = 10  # This will raise an error!

# But you can create a new tuple
my_tuple = (10, 2, 3)  # This is allowed

# --------Tuple Operations--------

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

# Concatenation
combined = tuple1 + tuple2  # (1, 2, 3, 4, 5, 6)

# Repetition
repeated = tuple1 * 3  # (1, 2, 3, 1, 2, 3, 1, 2, 3)

# Indexing and slicing (same as lists)
print(tuple1[0])  # 1
print(tuple1[-1])  # 3
print(tuple1[1:])  # (2, 3)

# Methods (limited compared to lists)
numbers = (1, 2, 2, 3, 2, 4)
count = numbers.count(2)  # 3
index = numbers.index(3)  # 3

# Checking membership
print(2 in numbers)  # True


# --------Practical Example-------- #

# Lists - for collections that change
shopping_list = ["milk", "bread", "eggs"]
shopping_list.append("butter")
shopping_list.remove("bread")

students_scores = [85, 92, 78, 90]
students_scores.sort()

# Tuples - for fixed data structures
coordinates = (40.7128, -74.0060)  # Latitude, Longitude of NYC
rgb_color = (255, 0, 0)  # Red color
date = (2025, 10, 13)  # Year, Month, Day


# Function returning multiple values (tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)


minimum, maximum = get_min_max([3, 1, 4, 1, 5])

# Dictionary with tuple keys (not possible with lists)
locations = {(40.7128, -74.0060): "New York", (51.5074, -0.1278): "London"}

if __name__ == "__main__":
    numbers = [3, 1, 4, 1, 5, 9, 2]
    print(get_min_max(numbers))

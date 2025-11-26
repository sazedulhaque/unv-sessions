import csv
import json
import os

# ----Creating dictionaries
student = {"name": "Alice", "age": 20, "major": "Computer Science"}
# Accessing values
print(student["name"])  # Alice
print(student.get("gpa", 0.0))  # Returns 0.0 if key doesn't exist

# ----Adding/updating items
student["email"] = "alice@email.com"
student["age"] = 21

# Checking if key exists
if "name" in student:
    print(f"Name: {student['name']}")

# Looping through dictionary
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


# # ----Complex nested structure
university = {
    "name": "Tech University",
    "departments": {
        "CS": {
            "head": "Dr. Smith",
            "students": [{"name": "Alice", "year": 2}, {"name": "Bob", "year": 3}],
            "courses": ["Python", "Data Structures", "Algorithms"],
        },
        "Math": {
            "head": "Dr. Johnson",
            "students": [{"name": "Charlie", "year": 1}],
            "courses": ["Calculus", "Linear Algebra"],
        },
    },
    "established": 1950,
}

# Accessing nested data
cs_head = university["departments"]["CS"]["head"]
first_student = university["departments"]["CS"]["students"][0]["name"]
print(cs_head)  # Dr. Johnson
print(first_student)  # Dr. Johnson
# Safe nested access
math_head = university.get("departments", {}).get("Math", {}).get("head")
print(math_head)  # Dr. Johnson


# ----Adding new data
university["departments"]["CS"]["students"].append({"name": "David", "year": 1})

# Updating nested values
university["departments"]["CS"]["head"] = "Dr. Williams"

# Iterating through nested structures
for dept_name, dept_info in university["departments"].items():
    print(f"\n{dept_name} Department:")
    print(f"  Head: {dept_info['head']}")
    print(f"  Number of students: {len(dept_info['students'])}")
    for student in dept_info["students"]:
        print(f"    - {student['name']} (Year {student['year']})")

# ----Creating sets
fruits = {"apple", "banana", "orange"}
numbers = set([1, 2, 3, 4, 5, 5])  # Duplicates automatically removed
empty_set = set()  # NOT {} which creates empty dict

# Adding and removing
fruits.add("grape")
fruits.remove("banana")  # Raises error if not found
fruits.discard("mango")  # No error if not found
fruits.pop()  # Removes arbitrary element

# ----Reading entire file
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# Reading line by line
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes newline characters

# Reading all lines into a list
with open("data.txt", "r") as file:
    lines = file.readlines()
    print(lines[1])
    # lines is a list: ["line 1\n", "line 2\n", ...]

# Writing to a file (overwrites existing content)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a new line.\n")

# Appending to a file
with open("output.txt", "a") as file:
    file.write("This line is appended.\n")

# Writing multiple lines
lines = ["First line\n", "Second line\n", "Third line\n"]
with open("output.txt", "w") as file:
    file.writelines(lines)


# ----Reading CSV
with open("data.csv", "r") as file:
    csv_reader = csv.reader(file)
    next(csv_reader)  # Skip header row
    for row in csv_reader:
        print(row)  # Each row is a list

# Reading CSV as dictionaries
with open("data.csv", "r") as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        print(row["name"], row["age"])  # Access by column name

# Writing CSV
data = [
    ["Name", "Age", "City"],
    ["Alice", "25", "New York"],
    ["Bob", "30", "Los Angeles"],
]

with open("output.csv", "w", newline="") as file:
    csv_writer = csv.writer(file)
    csv_writer.writerows(data)


# ----Python to JSON (serialization)
data = {
    "name": "Alice",
    "age": 25,
    "courses": ["Python", "JavaScript", "SQL"],
    "graduated": False,
    "gpa": 3.8,
}

# Convert to JSON string
json_string = json.dumps(data, indent=4)
print(json_string)

# Write JSON to file
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

# JSON to Python (deserialization)
json_text = '{"name": "Bob", "age": 30}'
person = json.loads(json_text)
print(person["name"])  # Bob

# Read JSON from file
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(loaded_data)

# ----Always handle potential errors
try:
    with open("data.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("Permission denied!")
except Exception as e:
    print(f"An error occurred: {e}")

# Checking if file exists

if os.path.exists("data.txt"):
    with open("data.txt", "r") as file:
        content = file.read()
else:
    print("File does not exist")

# ----Bad: Loads entire file into memory


# ---we can modify the function to meet our goals
def process_line(line):
    print(line)


# ---we can modify the function to meet our goals
def process_chunk(line):
    print(line)


with open("large_file.txt", "r") as file:
    content = file.read()
    # Process content...

# Good: Processes line by line
with open("large_file.txt", "r") as file:
    for line in file:
        # Process each line individually
        process_line(line)

# Reading in chunks
chunk_size = 1024  # 1KB chunks
with open("large_file.txt", "r") as file:
    while True:
        chunk = file.read(chunk_size)
        if not chunk:
            break
        process_chunk(chunk)

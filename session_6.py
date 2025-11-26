age = 18
if age >= 18:
    print("You are an adult")
# Output: You are an adult


temperature = 32
if temperature > 29:
    print("It's hot outside!")
else:
    print("It's cool outside!")
# Output: It's cool outside!

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")
# Output: Your grade is: B

age = 21
has_license = False

if age >= 18:
    if has_license:
        print("You can drive!")
    else:
        print("You need a license to drive")
else:
    print("You're too young to drive")
Output: You can drive!

age = 25
is_student = True
day = "Wednesday"

if age < 12:
    price = 5
elif age < 65:
    if is_student:
        if day == "Wednesday":
            price = 6  # Student discount + midweek special
        else:
            price = 8  # Regular student discount
    else:
        price = 12  # Regular adult price
else:
    price = 7  # Senior discount

print(f"Ticket price: ${price}")
# Output: Ticket price: $6

# Instead of nested conditions:
if age >= 18:
    if has_license:
        print("Can drive")

has_license = True
# Use logical AND:
if age >= 18 and has_license:
    print("Can drive")

user_input = input("Enter your age: ")

if user_input.isdigit():
    age = int(user_input)
    print(f"Your age is {age}")
else:
    print("Please enter a valid number")

age = int(input("Enter your age: "))

if 0 <= age <= 120:
    print("Valid age")
else:
    print("Age must be between 0 and 120")

username = input("Enter username: ")

if len(username) >= 3 and not username.isdigit():
    print("Username accepted")
else:
    print("Username must be at least 3 characters and alphanumeric")


print("Select an option:")
print("1. Start")
print("2. Settings")
print("3. Exit")

choice = input("Enter your choice: ")
valid_choices = ["1", "2", "3"]
valid_choices = [1, 2, 3]
if len(int(choice)) >= 1 and int(choice) in valid_choices:
    print(f"You selected option {choice}")
else:
    print("Invalid choice. Please select 1, 2, or 3")

try:
    # Code that might cause an error
    number = int(input("Enter a number: "))
    print(f"You entered: {number}")
except Exception as e:
    # Code that runs if an error occurs
    print(f"That's not a valid number! details:{e}")


try:
    age = int(input("Enter your age: "))
    result = 100 / age
    print(f"Result: {result}")
except ValueError:
    print("Please enter a valid number")
except ZeroDivisionError:
    print("Age cannot be zero")

try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input")
else:
    print(f"Success! You entered {num}")

try:
    file = open("data.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    print("Cleanup complete")
    # This always runs

while True:
    try:
        age = int(input("Enter your age: "))
        if age < 0 or age > 120:
            print("Age must be between 0 and 120")
            continue
        break  # Exit loop if input is valid
    except ValueError:
        print("Please enter a valid number")

print(f"Your age is {age}")

score = 59
if score >= 60:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    else:
        grade = "C"
else:
    grade = "F"

print(f"Your grade is: {grade}")


_list = [1, 2, 3, 7, 4]  # List
# _list = ["1", "2", "3", "7", "4"]  # List
# _tuple_list = (1, 2, 3, 7, 4) # Tuple

_list = sorted(_list, reverse=True)

for item in _list:
    print(item)
    # if int(item) > 3:
    #     break
print(f"lenght == {len(_list)} \n")

# for i in range(2, 10, 2):
for i in range(len(_list)):
    print(i)  # 2, 4, 6, 8

while True:
    age_input = input("Enter your age: ")

    # Check if input is numeric
    if age_input.isdigit():
        age = int(age_input)

        if age > 0 and age < 120:
            print(f"Valid age: {age}")
            break
        else:
            print("Age must be between 1 and 119")
    else:
        print("Please enter a valid number")

# O(1) - Constant Time
def get_first(lst):
    return lst[0]  # Always one operation


# O(n) - Linear Time
def find_max(lst):
    max_val = lst[0]
    for num in lst:  # Loops through all elements
        if num > max_val:
            max_val = num
    return max_val


# O(n²) - Quadratic Time
def bubble_sort(lst):
    for i in range(len(lst)):
        for j in range(len(lst) - 1):  # Nested loop
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
    return lst


if __name__ == "__main__":
    lst = [5, 2, 9, 1, 7]
    print(get_first(lst))
    print(bubble_sort(lst))
    last_item = lst.pop()

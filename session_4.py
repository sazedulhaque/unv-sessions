
def _upper_caps(*args):
    data = args[0]
    result = data.upper()
    return result


def calculate_area(length, width, name):
    area = length * width
    name = _upper_caps(name)
    # result = [area, name]
    # result = []
    result = [area]
    result.append(name)
    result.append({"temparature": 30.00})

    # return area, name
    return result


if __name__ == "__main__":
    # result = _upper_caps()
    # print(result)
    # print(calculate_area(5, 8))
    result = calculate_area(5, 8, "John")
    print(result[2])

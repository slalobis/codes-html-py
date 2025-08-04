def sum(*infiniteArgs0):
    total = 0 
    for item in infiniteArgs0:
        total += item
    return total
result = sum(1, 8)
print(result)

def multiply(*infiniteArgs1):
    total = 1
    for item in infiniteArgs1:
        total *= item
        return total
    result = multiply(7, 2)

def subtract(*infiniteArgs2):
    total = 0 
    for item in infiniteArgs2:
        total -= item
        return total
    result = subtract(1, 6)

    def divide(*infiniteArgs3):
        total = 0
        for item in infiniteArgs3:
            total /= item
            return total
        result = divide(8, 2)

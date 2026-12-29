import pdb

def add(a, b):
    pdb.set_trace()
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

if __name__ == "__main__":
    result = add(3, 5)
    print(f"The sum of 3 and 5 is: {result}")

    result = subtract(10, 4)
    print(f"The difference of 10 and 4 is: {result}")

    result = multiply(2, 6)
    print(f"The product of 2 and 6 is: {result}")

    result = divide(15, 3)
    print(f"The quotient of 15 and 3 is: {result}")
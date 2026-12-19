def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot take modulus by zero")
    return a % b

def get_number(num):
    while True:
        try:
            return float(input(num))
        except ValueError:
             print("Invalid input. Please enter a number.")

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**":power,
    "%":modulus,
}

def main():
    print("----Simple Calculator----")
    while True:
        a=get_number("Enter First Number:")
        b=get_number("Enter Second Number:")
        op=input("Choose Operation(+, -, *, /,** or %):").strip()

        if op not in operations:
            print("Invalid operation. Please use +, -, *, /,** or %.")
            continue

        try:
            result=operations[op](a,b)
        except (ValueError , ZeroDivisionError, OverflowError) as error:
            print("Error:",error)
        else:
            print(f"Result: {a} {op} {b} = {result}")

        again=input("Calculate again?(y/n):").strip().lower()
        if again != "y":                       
            print("Goodbye!")
            break


if __name__=="__main__":
    main()
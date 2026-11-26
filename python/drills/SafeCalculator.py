def safe_calculator(a, operator, b):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return round(a / b, 2)
    elif operator == "%":
        if b == 0:
            return "Cannot divide by zero"
        return a % b
    elif operator == "**":
        return a ** b
    else:
        return "Invalid operator"

print(safe_calculator(2, "/", 7))


def safe_calculator(a, operator, b):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "**":
        return a ** b
    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return round (a/b, 2)
    


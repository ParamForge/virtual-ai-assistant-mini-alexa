def calculate(num1, num2, operator):

    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error Detected: Cannot divide by zero!"
        result = num1 / num2 

    else:
        return "Error Detected: Invalid Operator!"

    return result

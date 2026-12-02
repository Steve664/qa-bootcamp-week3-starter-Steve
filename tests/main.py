
def getWeather(temperature):
    if temperature > 25:
        return "hot!"
    elif temperature < 5:
        return "cold!"
    else:
        return "moderate."

def add(num1, num2):
    return num1 + num2

def divide(num1, num2):
    if num2 == 0:
        raise ValueError("Cannot divide by zero.")
    return num1 / num2
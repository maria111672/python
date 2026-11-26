def solution(name):
    return f"Hello, {name}. Welcome to Talent Nation."



#####  Format Multi-line Output
def solution(name, cohort):
    return f"Name: {name} Cohort: {cohort} Status: Ready"


##### Arithmetic Report

def solution(name, num1, num2, num3):
    total = num1 + num2 + num3
    average = round(total / 3, 2)
    maximum = max(num1, num2, num3)

    return f"Student: {name}\nSum: {total}\nAverage: {average}\nMaximum: {maximum}"
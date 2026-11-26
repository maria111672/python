def solution(value):
    try:
        value = float(value)
        value = round(value * 2, 2)
        return value
    except ValueError:
        return "Invalid number"

print(solution(5))
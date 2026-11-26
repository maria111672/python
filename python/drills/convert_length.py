def solution(meters):
    meters = float(meters)
    centimeters = meters * 100
    millimeters = meters * 1000
    return f"Centimeters: {centimeters} Millimeters: {millimeters}"
print(solution(2))
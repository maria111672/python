def grade_label(score):
    # Bug to fix: branch order and boundary checks must be correct.
    if score < 0 or score > 100:
        return "Invalid score"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"
    
    
class Toaster:
    def warm_pastry(self):
        heat_level = 1
        timer_seconds = 60

        return heat_level, timer_seconds
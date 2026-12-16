grades = [90, 75, 60, 45, 85]

def get_grade(score):
    if score >= 85:
        return "Excellent"
    elif score >= 65:
        return "Good"
    elif score >= 50:
        return "Acceptable"
    else:
        return "Fail"

    for grade in grades:
        result = get_grade(grade)
        print(grade, result)
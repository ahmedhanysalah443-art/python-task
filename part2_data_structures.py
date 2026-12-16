students = {
    "Hana": 90,
    "Ahmed": 85,
    "Menna": "Absent",
    "Ali": 70
}

def calculate_average_score(students):
    total = 0
    count = 0

    for name, score in students.items():
        try:
            total += float(score)
            count += 1

        except (ValueError, TypeError):
            continue

    if count == 0:
        return 0

    average = total / count
    return average


result = calculate_average_score(students)

print("Average Score:", result)
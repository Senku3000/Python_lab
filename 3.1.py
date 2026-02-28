
def calculate_performance(marks_list):
    total = sum(marks_list)
    average = total / len(marks_list)
    if average >= 90:
        grade = 'S'
    elif average >= 80:
        grade = 'A'
    elif average >= 70:
        grade = 'B'
    elif average >= 60:
        grade = 'C'
    elif average >= 50:
        grade = 'D'
    else:
        grade = 'F'
    return average, grade
print(calculate_performance([90, 95, 85, 89, 92]))
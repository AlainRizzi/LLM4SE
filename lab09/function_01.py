def compute_average(grades: list[float]) -> float:
    if len(grades) != 6:
        return 0
    if any(grade < 18 or grade > 33 or grade == 32 or grade == 31 for grade in grades):
        return 0
    grades = sorted(grades)
    grades = grades[1:-1]  # Remove the lowest and highest grade
    total = sum(grades)
    return total / (len(grades) - 2)
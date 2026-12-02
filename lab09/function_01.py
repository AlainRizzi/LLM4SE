def compute_average(grades: list[float]) -> float:
    if not isinstance(grades, list) or len(grades) != 6:
        raise ValueError("Exactly six grades are required.")
    for grade in grades:
        if isinstance(grade, bool):
            raise ValueError("Booleans are not valid grades.")
        if not isinstance(grade, (int, float)):
            raise TypeError(f"Grades must be numbers, got {type(grade).__name__}.")
        if not (18 <= grade <= 30 or grade == 33):
            raise ValueError(f"Invalid grade: {grade}.")
    middle = sorted(grades)[1:-1]  # Remove the lowest and highest grade
    total = sum(middle)
    return total / (len(middle))
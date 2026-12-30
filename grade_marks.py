def grade(marks):
    if marks>=90:
        return "A"
    elif marks>=80 and marks<=89:
        return "B"
    elif marks>=70 and marks<=79:
        return "C"
    elif marks>=60 and marks<=69:
        return "D"
    else:
        return "Fail"
marks=89
print(grade(marks))
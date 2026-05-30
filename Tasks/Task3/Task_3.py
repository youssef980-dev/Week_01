grades = []

while True:
    value = input("Enter grade or type done to finish: ")

    if value == "done":
        break

    grade = float(value)
    grades.append(grade)

if len(grades) > 0:

    average = sum(grades) / len(grades) 
    biggest = max(grades)
    lowest = min(grades)

    print("Average =", average)
    print("Biggest Grade =", biggest)
    print("Lowest Grade =", lowest)

    print("****")

    for grade in grades:

        if grade >= 85:
            dgre = "A"

        elif grade >= 70:
            dgre = "B"

        elif grade >= 50:
            dgre = "C"

        else:
            dgre = "F"

        print("Grade:", grade, "=", dgre)

else:
    print("No grades entered")
def menu():
    print("1. Add Student")
    print("2. View Students")
    print("3. Class Average")
    print("4. Highest Grade")
    print("5. Exit")

menu()

#add new student to the system
students = {}
def addStudent():
    name = input("Student name: ").strip().capitalize()
    grade = float(input("Grade: "))

    if name in students:
        print("Student already exists. Try again.")
        return
    if grade < 0 or grade > 100:
        print("Grade must be 0-100. Try again.")
        return


    students[name] = grade
    print(f"Student added!")

#
def viewStudents():
    if len(students) == 0:
        print("No students available.")
        return
    for student in students:
        print(f"{student}: {students[student]:.2f}")

#
def classAverage():
    total = 0
    for student in students:
        total += students[student]
    if len(students) > 0: #empty dictionary means positive
        average = total / len(students)
        print(f"Class Average: {average:.2f}")
    else: #prevents division by 0 error
        print("No students available.")


#
def highestGrade():
    high = None
    bestStudent = None
    for student in students:
        if high is None or students[student] > high:
            high = students[student]
            bestStudent = student
        else:
            continue
    if high is not None:
        print(f"Highest Grade: {bestStudent} {high}")
    else:
        print(f"No students available.")


while True:
    menu()
    user = input("Choose option: ").strip()
    match user:
        case "1":
            addStudent()
        case "2":
            viewStudents()
        case "3":
            classAverage()
        case "4":
            highestGrade()
        case "5":
            print("Goodbye!")
            exit()
        case _:
            print("Invalid input. Choose from 1-5 only.")
            menu()



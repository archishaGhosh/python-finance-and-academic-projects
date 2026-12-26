def menu():
    print("1. Add Student")
    print("2. View Students")
    print("3. Class Average")
    print("4. Highest Grade")
    print("5. Update Grade")
    print("6. Exit.")


#add new student to the system
students = {}
def addStudent():
    try:
        name = input("Student name: ").strip().title()

        if name in students:
            print("Student already exists. Try again.")
            return
        try:
            grade = float(input("Grade: "))
            if grade < 0 or grade > 100:
                print("Grade must be 0-100. Try again.")
                return
        except ValueError:
            print("invalid grade. Must be a number.")
        else:
            students[name] = grade
            print("Student successfully added")
    except ValueError:
        print("Invalid name or grade. Try again")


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
        print(f"Highest Grade: {bestStudent} {high:.2f}")
    else:
        print(f"No students available.")


def updateGrade():
    name = input("Enter student name to update grade: ").strip().title()
    if name not in students:
        print("Student not found.")
        return
    
    try:
        newGrade = float(input("Enter new grade: "))
        if newGrade < 0 or newGrade > 100:
            raise ValueError("Grade must be 0-100.")
    except ValueError:
            print("Invalid grade. Must be a number")
    else:
        students[name] = newGrade
        print(f"Grade updated for {name}.")
   


while True:
    print()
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
            updateGrade()
        case "6":
            print("Goodbye!")
            exit()
        case _:
            print("Invalid input. Choose from 1-6 only.")
            menu()



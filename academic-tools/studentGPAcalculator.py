def calculate_gpa(g1, c1, g2, c2, g3, c3, g4, c4):
    return (g1*c1 + g2*c2 + g3*c3 + g4*c4) / (c1+c2+c3+c4)



grade1 = float(input("Course 1 grade points: "))
cred1 = int(input("Course 1 credits: "))
grade2 = float(input("Course 2 grade points: "))
cred2 = int(input("Course 2 credits: "))
grade3 = float(input("Course 3 grade points: "))
cred3 = int(input("Course 3 credits: "))
grade4 = float(input("Course 4 grade points: "))
cred4 = int(input("Course 4 credits: "))


gpa = calculate_gpa(grade1, cred1, grade2, cred2, grade3, cred3, grade4, cred4)
print(f"Semester GPA: {gpa:.2f}")

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter name: ")
    family = input("Enter family: ")

    total = 0
    units = 0

    count = int(input("Enter number of grades: "))

    for j in range(count):
        grade = float(input("Enter grade: "))
        unit = int(input("Enter unit: "))

        total += grade * unit
        units += unit

    average = total / units

    students.append([name, family, average])


while True:
    print("\n1. Show students")
    print("2. Sort by average")
    print("3. Highest average")
    print("4. Lowest average")
    print("5. Failed students")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":
        for s in students:
            print(s[0], s[1], s[2])

    elif choice == "2":
        result = sorted(students, key=lambda x: x[2])

        for s in result:
            print(s[1], s[2])

    elif choice == "3":
        best = max(students, key=lambda x: x[2])
        print(best)

    elif choice == "4":
        worst = min(students, key=lambda x: x[2])
        print(worst)

    elif choice == "5":
        for s in students:
            if s[2] < 12:
                print(s[0], s[1], s[2])

    elif choice == "6":
        break
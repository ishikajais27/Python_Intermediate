d = {}

def add_student():
    a = input("Enter Student ID: ")
    b = input("Enter Name: ")
    c = float(input("Enter Grade: "))

    d[a] = {"Name": b, "Grade": c}

    print("Student Added")


def update_grade():
    a = input("Enter Student ID: ")

    if a in d:
        b = float(input("Enter New Grade: "))
        d[a]["Grade"] = b
        print("Grade Updated")
    else:
        print("Student Not Found")


def display_all():
    if len(d) == 0:
        print("No Records")
    else:
        for k, v in d.items():
            print()
            print("ID =", k)
            print("Name =", v["Name"])
            print("Grade =", v["Grade"])


while True:
    print("\n1. Add Student")
    print("2. Update Grade")
    print("3. Display All")
    print("4. Exit")

    c = int(input("Enter Choice: "))

    if c == 1:
        add_student()
    elif c == 2:
        update_grade()
    elif c == 3:
        display_all()
    else:
        break
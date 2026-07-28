a = "tasks.txt"

while True:

    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Clear Tasks")
    print("4. Exit")

    c = int(input("Enter Choice: "))

    if c == 1:
        t = input("Enter Task: ")

        with open(a, "a") as f:
            f.write(t + "\n")

        print("Task Added Successfully")

    elif c == 2:
        try:
            with open(a, "r") as f:
                d = f.read()

            if d:
                print("\nTask List")
                print(d)
            else:
                print("No Tasks Found")

        except FileNotFoundError:
            print("No Tasks Found")

    elif c == 3:
        open(a, "w").close()
        print("All Tasks Cleared")

    else:
        break
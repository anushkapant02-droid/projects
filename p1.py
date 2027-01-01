while True:
    print("\n1.Add Student")
    print("2.View Students")
    print("3.Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Name: ")
        age = int(input("Age: "))
        course = input("Course: ")
        with open("data.txt", "a") as file:
            file.write(f"{name},{age},{course}\n")
        print("Student added")
    elif choice == 2:
        try:
            with open("data.txt", "r") as file:
                for line in file:
                    print(line.strip())
        except FileNotFoundError:
            print("No student records found")
    elif choice == 3:
        print("Program ended")
        break
    else:
        print("Invalid choice")
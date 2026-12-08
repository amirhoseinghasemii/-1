while True:
    print("\n1. Add Note")
    print("2. Show Notes")
    print("3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        note = input("Enter your note: ")
        file = open("notes.txt", "a")
        file.write(note + "\n")
        file.close()
        print("Note saved!")
    elif choice == "2":
        file = open("notes.txt", "r")
        print("\nYour Notes:")
        print(file.read())
        file.close()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
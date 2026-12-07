print("Program starting.")

lines = []

try:
    while True:
        print("\nOptions:")
        print("1 - Insert line")
        print("2 - Save lines")
        print("0 - Exit")

        choice = input("Your choice: ")

        if choice == "1":
            text = input("Insert text: ")
            lines.append(text)

        elif choice == "2":
            filename = input("Insert filename: ")

            with open(filename, "w") as file:
                for line in lines:
                    file.write(line + "\n")

            print("Lines saved.")

        elif choice == "0":
            break

        else:
            print("Invalid choice.")

except KeyboardInterrupt:
    print("\nKeyboard interrupt and unsaved progress!")

    if len(lines) > 0:
        answer = input("Save before quit(y/n)?: ")

        if answer.lower() == "y":
            filename = input("Insert filename: ")

            with open(filename, "w") as file:
                for line in lines:
                    file.write(line + "\n")
    else:
        print("Nothing to save.")

print("\nProgram ending.")
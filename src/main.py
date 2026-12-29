def menu():
    print("\n================================")
    print("         STUDY TRACKER         ")
    print("================================")
    print("1. Add study session")
    print("2. view study history")
    print("3. view statistics")
    print("4. Exit")

option = ""

while option != "4":
    if option == "1":
        print("\tstudy session added")
    elif option == "2":
        print("\tview study history")
    elif option == "3":
        print("\there statistics")

    menu()
    option = input("choose: ")
    
while True:
    name = input("Enter your name: ")

    if len(name) < 3:
        print("The name must be at least 3 characters long.")
    elif len(name) > 50:
        print("The name cannot be more than 50 characters long.")
    else:
        print("You have been successfully added to the list of people going to the conference.")
        break
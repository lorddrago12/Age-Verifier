while True:
    try:
        age = int(input("Enter your age: "))
        if age >= 18:
            print("You are elegible for voting.")
            break
        else:
            print("You are not elegible for voting")
            break
    except ValueError:
        print("Wrong Input, Try again!")
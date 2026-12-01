while True:
    age = int(input("Enter your age (Must be between 1 to 120): "))

    #Exit condition checked after the loop body executes at least once.
    if 1 <= age <= 120:

        print(f" valid age recorded: {age}")
        break
    else:
        print("Invalid age. Please try again.")
program_active = True

while program_active:
    print("Welcome to a number decider")
    
    # Get and check number
    try: 
        num1 = float(input("Enter a number: "))
        if num1 == 0:  
            print(f"Result: {num1} = Zero")
        elif num1 < 0: 
            print(f"Result: {num1} = Negative") 
        elif num1 > 0:
            print(f"Result: {num1} = Positive")
    except ValueError:
        print("Hey, that's not a number! Please try again.")
        continue
    
    # Ask to continue or exit
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            program_active = False
            break
        else:
            print("Invalid input")
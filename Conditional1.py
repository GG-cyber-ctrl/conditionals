while True:
    try:
        print("Enter two numbs")
        num1 = float(input("First num: "))
        num2 = float(input("Second num: "))
        total = num1 + num2
        if total > 0:
            print("The sum is pos.")
        elif total < 0:
            print("The sum is neg.")
        else:
            print("The sum is zero.")
    except ValueError:
        print("Error: not a number.")
    choice = input("Do you want to try again? (y/n): ")
    if choice.lower() == 'n':
        print("ciao!")
        break
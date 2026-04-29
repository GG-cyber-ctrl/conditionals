while True:
   try:
       age = int(input("Enter a person's age: "))
       if age < 0:
           print("Error: Age cannot be neg.")
       elif age <= 12:
           print("Category: Child")
       elif age <= 19:
           print("Category: Teen")
       elif age <= 64:
           print("Category: Adult")
       elif age <= 122:
           print("Category: Senior")
       else:
           print("not possible")


   except ValueError:
       print("Error: has to be a num.")
   choice = input("Check another age? (y/n): ")
   if choice.lower() == 'n':
       print("ciao!")
       break
       #conditionals are statements that trigger when certain conditions are met
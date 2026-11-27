try:
    text = input("Enter a number: ") 
    number = int(input("Enter a number: "))
except ValueError: 
    print("That is not a valid integer.")
else:
    print("Square:", number * number) 
finally:
    print("Program finished")  

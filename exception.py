#try:
#    number = int(input("Enter a number"))
#    print(number)
#except:
#    print("Pls enter a valid number")    

#try:
#    number = int(input("Enter a number: "))
#    print(number)
#except ValueError:
#    print("You must enter a number")        

HANDLING MULTIPLE EXCEPTIONS
try:      

#ELSE BLOCK    
#try:
#    number = int(input("Enter a number:"))    
#except ValueError:
#    print("Invalid number")
#else:
#    print("You entered", number)    

#FINALLY
#try:
#    number =int(input("Enter a number:"))    
#except ValueError:
#    print("Invalid input")
#finally:
#    print("Program finished")  

# Understanding VALUE ERROR
try:
    number = int("3")
    # number = int("John")
except ValueError:
    print("Invalid input")
else:
    print("Program was successful")
    
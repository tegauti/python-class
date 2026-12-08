#An actual number that is a string e.g 3, can have its data type changed from
#string back to integer
#But an actual string e.g John, cannot be turned into an integer - VALUE ERROR

num = int("3")
num2 = int("John")
print(type(num))



#The data type of 25 changes to a string
text = str(25)
print(type(text))
print(text)


#VALUE ERROR bcuz the data type, int is correct, but the value 34.6 is a float and
#can't be turned to int
number = int("34.6")
print(type(number))


#Lists allow heterogenous data types (int, float, string all at once).
#You cannot explicitly force a list to be an integer-only list usint int()
#Wrapping them in int() will cause type error, because the data type int() for a list is wrong
#myList = int([1, 2, 3])
print(myList)

# LOOPING THROUGH LIST AND PRINTING THE TYPES OF EVERY ITEM
fruits = ["Apple", 3, True, "Mango", "Orange"]
for item in fruits:
    print(f"Item: {Item} -> Type: {type(item)}")
print(fruits)    
#file = open("students.txt", "r")

#content = file.read()
#print(content)
#file.close()


#with open("students.txt", "r") as file:
#    content = file.read()
#    print(content)

#READ LINE BY LINE
#with open("students.txt", "r") as file:
#    for line in file:
#        print(line)
#        print(line.strip())

#READ ONE LINE
#with open("students.txt", "r") as file:
#    line = file.readline()        
#    print(line)


#WRITING INTO A FILE
#with open("students.txt", "w") as file:
#    file.write("Joshua\n")
#    file.write("Mary\n")
#    file.write("Johnson\n")

#APPEND TO A FILE
#with open("students.txt", "a") as file:
#    file.write("Mary\n")
#    print("Added to your file")

#GETTING USER INPUT AND SAVING IT
#name = input("Enter a name:")
#with open("students.txt", "a") as file:
#    file.write(name + "\n")
#    print("Student added successfully")

#DELETE BY LINE NUMBER
line_to_delete = 3
#read all lines from file
#with open("students.txt", "r") as file:
#    lines = file.readlines()
#write back all lines into file except line to delete    
#with open("students.txt", "w") as file:    
#    for index, line in enumerate(line, start=1):
#        if index != line_to_delete:
#            file.write(line)

#Student Record Program
#name = input("Enter your name")            
#age = input("Enter your age")
#course = input("Enter course")
#with open(student_record.txt, "a") as file:
#    file.write(f"{name}, {age}, {course} \n")
#    print("Student record saved successfully")


#Hospital Registration System
patient_name = input("Enter your name:")
age = int(input("Enter your age:"))
illness = input("Enter patient's illness:")

with open("patients.txt", "a") as file:
    file.write(f"{patient_name}, {age}, {illness} \n")
    print("Patient registered successfully!")
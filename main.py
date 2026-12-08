import grades

name = input("Enter your name:")
score1 = int(input("Enter first score:")).
score2 = int(input("Enter second score:"))
score3 = int(input("Enter third score:"))

if(
    score1 < 0 or score1 > 100
     or
    score2 < 0 or score2 > 100 
    or
    score3 < 0 or score3 > 100
):
    print("Invalid score! Scores must be between 0 and 100.")
else:
    average = grades.calculate_average(score1, score2, score3)
    grade = grades.determine_grade(average)
    result = grades.pass_or_fail(average)

print("\n====Student Grade Report====")
print(f"Name: {name}")
print(f"Average: {average}")
print(f"Grade: {grade}")
print(f"Result: {result}")
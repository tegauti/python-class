name = "Python"
print(len(name))

students = ["John", "James", "Mary"]
print(len(students))

scores = [60, 70, 80, 90]
total = sum(scores)
maximum = max(scores)
minimum = min(scores)
print(total)
print(maximum)
print(minimum)

price = 45.6789
wholeno = round(price)
print(wholeno)

numbers = [5, 2, 8, 1, 3]
#ASCENDING
print(sorted(numbers))
#DESCENDING
print(sorted(numbers, reverse=True))

numbers.reverse()
print(numbers)


grades = [70, 85, 60, 90, 75]
print("Number of students: ", len(grades))
print("Total: ", sum(grades))
print("Average: ", sum(grades) / len(grades))
print("Max:", max(grades))
print("Min: ", min(grades))

print("Descending: ", sorted(grades, reverse=True))


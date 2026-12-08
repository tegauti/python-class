class StudentResult:
    def __init__(self, name, score):
        self.name = name
        self.__score = score

#GETTER METHOD
    def get_score(self):
        return self.__score

#SETTER METHOD
     def set_score(self, score):
        if 0 <= score >= 100:
            self.score = score
            print('Score updated successfully')
        else:
            print("Invalid score. Enter a valua between 0 and 100")

    def calculate_grade(self):
        if self.__score >= 70:
            return "A"
        elif self.__score >= 50:
            return "B"
        elif self.__score >= 40:
            return "D"
        elif self.__score >= 30:
            return "E"
        else:
            return "F"                       

sr = StudentResult("Tega", 98)
student.display_result()
print("====================")
student.set_score(59)
student.display_result()

from abc import ABC, abstractmethod

class course(ABC):
    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    @abstractmethod
    def start_course(self):
        pass

    @abstractmethod
    def get_course_details(self):
        pass

class ProgramingCourse(Course):
    def __init__(self, name, duration, language):
        super().__init__(name, duration)
        self.language = language

    def start_course(self):
        print(f"Starting {self.name} programing course")

    def get_course_details(self):
        print(f"Course Name: {self.name}")
        print(f"Duration: {self.duration}")
        print(f"Programming Language: {self.language}")

class DesignCourse(Course):
    def __init__(self, name, duration, software):
        super().__init__(name, duration)
        self.software = software

    def start_course(self):
        print(f"Starting {self.name} design course")

    def get_course_details(self):
        print(f"Course Name: {self.name}")
        print(f"Duration: {self.duration}")
        print(f"Design Software: {self.software}")

class LanguageCourse(Course):
    def __init__(self, name, duration, level):
        super().__init__(name, duration)
        self.level = level

    def start_course_details(self):
        print(f"Course Name: {self.name}")
        print(f"Duration: {self.duration}")
        print(f"Language Level: {self.level}")

programing = ProgrammingCourse("Python Course", 12, "Python")
design = DesignCourse("UI/UX Design", 8, "Figma")
language = LanguageCourse("French", 10, "Intermediate")

courses = [programming, design, language]

for course in courses:
    course.start_course()
    course.get_course_details()
    print("=====================")

language.start_course()
language.get_course_details()    


class Student:
    def __init__(self, name):
        self.name = name
        self._grade = None
    @property
    def grade(self):
        return self._grade
    @grade.setter
    def grade(self, value):
        self._grade = value

student1 = Student('Senku')
student1.grade = 'S'
print(student1.grade)
class Student:
    def __init__(self, name, age, grade):
        self.name=name
        self.age=age
        self.grade=grade

    def display(self):
        print(f"Name: {self.name}\nAge: {self.age}\nGrade: {self.grade}")

object=Student("Penguin", 12, 'Grade 9')
object.display()
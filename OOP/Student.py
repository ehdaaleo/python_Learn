class Student:
    school_name = "ABC High School"

    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"

    def update_grade(self, new_grade):
        self.grade = new_grade

    @staticmethod
    def school_motto():
        return "Knowledge is Power"


student1 = Student("Ahmed", 16, "A")
student2 = Student("Sara", 15, "B")
student3 = Student("Omar", 17, "C")

print(student1.get_details())
print(student2.get_details())
print(student3.get_details())

student2.update_grade("A")
print(student2.get_details())

print(Student.school_name)
print(Student.school_motto())

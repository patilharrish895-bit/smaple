"""def myfunc(func):
    print("Hi")
    func()
    print("How are you")

@myfunc
def say():
    print("Hello")"""
#@Staticmethod
class Validator:
    @staticmethod
    def is_email(email):
        return "@" in email
c1=Validator()
print(Validator.is_email("Harish123"))

#@classmethod
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_string(cls, data):
        name, marks = data.split(",")
        return cls(name, int(marks))

s = Student.from_string("Harish,90")
print(s.name,s.marks)
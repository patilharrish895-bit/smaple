from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass
#v = Vehicle() #TypeError: Can't instantiate abstract class Vehicle without an implementation for abstract method 'start'
class Car(Vehicle):
    def start(self):
        print("Car starts with key")

c = Car()
c.start()#Car starts with key

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def area(self):
        return 4 * 4

from typing import override

class Circle(Shape):
    @override
    def area(self):
        return 50
c=Circle()
print(c.area())
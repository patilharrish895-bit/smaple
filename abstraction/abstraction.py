from abc import ABC, abstractmethod

class Car(ABC):
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    @abstractmethod
    def showdetails(self):
        pass

    def get_price(self):
        return self.__price
    
class Audi(Car):
    def showdetails(self):
        print(self.name, self.get_price())

a=Audi("abc",10)
a.showdetails()

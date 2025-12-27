class Emp:
    def __init__(self):
        self.__salary=0
        self.name=0
    def get_details(self):
        return self.__salary, self.name
    
    def set_details(self,name,salary):
        self.__salary=salary
        self.name=name
    
e=Emp()
e.set_details("harish","34000")
print(e.get_details())#('34000', 'harish')
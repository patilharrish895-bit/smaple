class car:
    def __init__(self,name, prize):
        self.name=name#public
        self.__prize=prize#private
    def showdetails(self):
        return self.name, self.__prize

c=car("audi",34)
print(c.showdetails())#('audi', 34)
print(c.name)#audi
#print(c.prize)#not directly accessiblebecoz is private

# abstractmethod
from  abc import ABC, abstractmethod      # first we can import  before can write cod 
class a():
    @abstractmethod      # we cannot create object for abstarctmethods and abstarct can create for starture  freatures
    def total(self):
        pass
class b(a):                                         # we can create object for child class 
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
        pass
    def details(self):
        print("Hello PYTHON OOPS")
        print(self.name)
        print(self.rollno)
        print(self.marks)
class c(a):
    def __init__(self):
        pass
    def total(self):
        print("I LOVE PYTHON")
obj1=a()
obj2=b("AVINASH",418,10)
obj3=c()
obj.details()
obj2.total()
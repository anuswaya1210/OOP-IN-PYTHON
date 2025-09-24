#OOP in Python
#To map with real world scenario,we started using objects in code.This is called Object Orianted Programming

#Class:
   #Class is blueprint for creating object.object
   # creating class
class Student:
    name = 'Ajit Kumar'
   #creating object(instance)
s1=Student()
print(s1.name)  

#__init__ Function
#Constructor : All classes have a function called __init__().Which is always executed whene the claas is being initiated
#creating class
class Student:
  def __init__(self,name):
    self.name=name
      

s1 = Student('Ajit')
print(s1.name)
#The self parameter is a reference to the current instance of the class and is used to access variables that belongs to the class.
#Methods : Methods are functions that belong to the objects

class Student:
  
  def __init__(self,name):
    self.name = name

  def hello(self):
    print("hello",self.name)

s1 = Student('Ajit')
s1.hello()   
#Static method : Methods that don'nt use the self parameter (work at class level)

class Student:
  @staticmethod
  def collage():
    print('Abc collage')

#Decorators allow us to wrap another function in order to extend the behaviour of the wrapped function,without peemanently modifying it.    

#MAIN CONCEPT IN OOPS
#-->Encapsultion
#-->Abstarction
#-->Inheritance
#-->Polymorphism
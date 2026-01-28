'''
    Imperative approach -> we have to write the same thing again and again there is no place for code reusablity
    a =10
    b=20
    print(a+b)

    functional Approach -> We create function and use them for different perameter
    def add(a, b):
        print(a+b)

    add(10, 20)
    add(30, 60)

     oops -> Object oriented programming approach
     We make class and object here

    class -> blueprint for object, & have attributes and methods
'''

# class Factory:
#     a = 12   #attribute
 
#     def hello(self):   #Method
#         print("Hello habibi how are you ?")

#     print("Hello baby how are you? Are you happy with me ?")   #this line is outside the mehtod so it will run only once when the program is executed

# #We can access these class attributes and the methods through the class
# # accessing a attribute  -> className().attributeName
# print(Factory().a)

# #accessing a method -> className().methodName()
# Factory().hello()


# #objects -> these are instances of the class and these have all the powers similar to class

# obj =  Factory()
# print("Accessing attribute through the object : ", obj.a)
# print("Accessing methods through the object : ")
# obj.hello()

# #we can make any number of objects for the class 

# obj2 = Factory()

# class student:
#     #the function starting with the __ (double underscore) is called dendraite function.
#     def __init__(self, name, course, age):     #its is a constructor
#         self.name = name 
#         self.course = course
#         self.age = age
    
#     def show(self):
#         print(f"Your object details are {self.name}, {self.course}, {self.age}")

# '''
# this self refer to the memory location of the object, and by this memory location we can refer the internal attributes, like we did above.
# '''

# objStudent = student("Bharat", "MCA", 23)
# objStudent.show()


# #-------------------->Types of attributes and methods<-----------------------------
# class Animal:
#     name = "lion"   #class attribute
#     #when we make a attribute using self then it is called instanse attribute

#     def __init__(self, age):
#         self.age = age #instance attribute

#     def show(self):    #instance method, because we make it using 'self'
#         print("how are you")
    
#     #class method -> works with the class
    
#     @classmethod                #it is a decorater
#     def hello(cls):                 #this cls will target the class location
#         print("How are you brother")    #we cant access the class attributes from here

#     #static method -> dont target class or object, its a simple method, require zero argument

#     @staticmethod     #decorater
#     def staticHuji():
#         print("This is a static method")
    

# #calling these functions 
# obj = Animal(25)
# obj.show()  #calling instance method
# obj.hello()  #callling class method
# obj.staticHuji() #calling static method

#Four pillars of OOPS
    #Encapsulation
    #Abstraction
    #Polymorphism
    #Inheritance

#----> Inheritance
# class FactoryMumbai:    #parentClass / SuperClass
#     a = "I am an attribute mentioned inside FactoryMumbai"
#     def hello(self):
#         print("Hello I am a method inside FactoryMumbai")


# # class className(ParentClassName):     #syntax of inheritance (single level)
# class FactoryPune(FactoryMumbai):   #child class / subclass
#     pass

# obj = FactoryMumbai()
# obj2 = FactoryPune()

# obj2.hello()
# print(obj2.a)

# ##constructor in inheritance:
# class Animal:
#     def __init__(self, name):
#         self.name = name
    
#     def show(self):
#         print(f"hello my name is {self.name}")

# class Human(Animal):
#     def __init__(self, name, age):
#         super().__init__(name)   #it will send these parameter to immediate parent class constructor
#         self.age = age

# animal1 = Animal("lion")
# person1 = Human("Hello", 23)

# person1.show()




# # <---------------- Multiple inheritance -------------------------->

# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def showAnimal(self):
#         print(f"Hello Animal {self.name}")

# class Human:
#     def __init__(self, name, age):
#        self.name = name
#        self.age = age

#     def showHuman(self):
#         print(f"name of this human is {self.name}, {self.age}")

# # class className(ParentClass1Name, ParentClass2Name):     #syntax of inheritance (multiple inheritance)
# class Robots(Human, Animal):
# #In multiple inheritance the constructor function of first inherited class will run first (thats why we put 'human' here first) #its called method resolution order
#     name3 = "charlie123"

# objRobo = Robots('bharat', 23)
# objRobo.showHuman()
# objRobo.showAnimal()
# print(objRobo.name3)


# # <------ Multilevel Inheritance --------->

# # factory -----> BhopalFactory ------> PuneFactory

# class Factory:
#     def __init__(self, material, zips):
#         self.material = material
#         self.zips = zips

# class BhopalFactory(Factory):
#     def __init__(self, material, zips, color):
#         super().__init__(material, zips)
#         self.color = color

# class PuneFactory(BhopalFactory):
#     def __init__(self, material, zips, color, pockets):
#         super().__init__(material, zips, color)
#         self.pockets = pockets

# obj = PuneFactory("zinc", "gold", "pink", "4")
# print(obj.color)
# print(obj.material)
# print(obj.pockets)
# print(obj.zips)

## <------ Hiearchical Inheritance --------->

#         ------> BhopalFactory 
#       /
# factory
#       \   
#         ------> PuneFactory

# class Factory:
#     def __init__(self, material, zips):
#         self.material = material
#         self.zips = zips

# class BhopalFactory(Factory):
#     def __init__(self, material, zips, color):
#         super().__init__(material, zips)
#         self.color = color

# class PuneFactory(Factory):
#     def __init__(self, material, zips, pockets):
#         super().__init__(material, zips)
#         self.pockets = pockets


# obj = PuneFactory("zinc", "gold", "4")
# print(obj.material)
# print(obj.pockets)
# print(obj.zips)

# obj2 = BhopalFactory("zinc", "gold", "PINK")
# print(obj2.color)
# print(obj2.material)
# print(obj2.zips)


# ----------------------> Polymorphism <-------------

''' From two ways we can achieve polymorphism 
1. Method Overriding
2. Duck Typing : If it walk like a duck, quack like a duck then it is a duck
'''

# # Method Overriding

# class Animal:
#     def show(self):
#         print("I am show of animal class")

# class Human(Animal):
#     def show(self):
#         print("I am show of human class")

# obj = Human()
# obj.show()   #it will run show of "Human" class because we overrided the method there


# #Duck Typing

# class Animal:
#     def show(self):
#         print("I am showing")

# class Human:
#     def show(self):
#         print("Mai nahi dikhaunga")

# obj = Animal()
# obj2 = Human()

# obj.show()          #it will call his own show method
# obj2.show()            #and it will also call his own show method

# # soo calling the own function by the object is called duck typing


# -------------->Encapsulation<-----------------------

"""
>Public attributes and methods  : Accessed by obj and inherited class(with help of super)
>Protected Attributes and methods : No perticuar work, it is just used to tell programmer that it supposed to be protected (use _ in front of the name)
>Private Attributes and Methods : can't used by obj and subclass(use __ (double underscore) in front of the name). We can access it inside the class(className.__privateAttributeOrMethod)

"""
# #public access --> All the programs above are in public access

# class Cars:
#     a = "toyota"
#     def show(self):
#         print(Cars.a)

# class Suv(Cars):
#     def showw(self):
#         print(Cars.a)

# obj = Suv()
# obj.showw()

# #protected Access --> similar to the public 

# class Cars:
#     _a = "toyota"
#     def show(self):
#         print(Cars._a)

# class Suv(Cars):
#     def showw(self):
#         print(Cars._a)

# obj = Suv()
# obj.showw()


# # Private access
# class Factory:
#     __a = "pune"     #private attribute

#     def __maiHuPrivate(self):
#         print("Mai private hun")
#     def show(self):
#         Factory.__maiHuPrivate(self)
#         print(Factory.__a)

# obj = Factory()
# obj.show()


# ##All in one

# class Demo:
#     def __init__(self):
#         self.name = "Public Member"
#         self._age = 21
#         self.__salary = 50000

#     def show(self): 
#         print("Inside the class : ")
#         print("Public : ", self.name)
#         print("Protected : ", self._age)
#         print("Private : ", self.__salary)

# obj = Demo()
# obj.show()

# #--------------------->Abstraction<-----------------

# from abc import ABC, abstractmethod    #must for abstraction

# class abstract(ABC):
#     @abstractmethod
#     def perimeter(self):
#         pass

#     @abstractmethod
#     def area(self):
#         pass

# class Square(abstract):
#     def __init__(self, side):
#         self.side = side
    
#     def perimeter(self):
#         print(self.side * 4)
    
#     def area(self):
#         print(self.side * self.side)


# class Circle(abstract):
#     def __init__(self, radius):
#         self.radius = radius
    
#     def perimeter(self):
#         print(self.radius * 2 * 3.14)
    
#     def area(self):
#         print(self.radius * self.radius* 3.14)

# obj = Circle(7)
# obj2 = Square(12)

# obj2.perimeter()
# obj2.area()

# obj.perimeter()
# obj.area()

## OOPs Completed 



###----------------------->Dunder Methods<----------------

"""
We start and end dender methods with __(double underscore)
--> They automatically get called when you perform certain actions on an object.

->They help in customizing behaviour of class
->Make your class objects behave like built-in data types like string list etc.


--> __init__(self, ....) is also a dender method(used to create constructor)

"""

class Animal:
    def __init__(self, name):
        self.name = name

    def __str__(self):                  #when we print the object it will give the return of this function
        return f"hello how are you and you name is {self.name}"

obj = Animal("lion")

print(obj)    #if you print a obj without __str__ dender method then it will return the location of this obj
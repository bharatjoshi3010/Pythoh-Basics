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

class Factory:
    a = 12   #attribute
 
    def hello(self):   #Method
        print("Hello habibi how are you ?")

    print("Hello baby how are you? Are you happy with me ?")   #this line is outside the mehtod so it will run only once when the program is executed

#We can access these class attributes and the methods through the class
# accessing a attribute  -> className().attributeName
print(Factory().a)

#accessing a method -> className().methodName()
Factory().hello()


#objects -> these are instances of the class and these have all the powers similar to class

obj =  Factory()
print("Accessing attribute through the object : ", obj.a)
print("Accessing methods through the object : ")
obj.hello()

#we can make any number of objects for the class 

obj2 = Factory()

class student:
    #the function starting with the __ (double underscore) is called dendraite function.
    def __init__(self, name, course, age):     #its is a constructor
        self.name = name 
        self.course = course
        self.age = age
    
    def show(self):
        print(f"Your object details are {self.name}, {self.course}, {self.age}")

'''
this self refer to the memory location of the object, and by this memory location we can refer the internal attributes, like we did above.
'''

objStudent = student("Bharat", "MCA", 23)
objStudent.show()


#-------------------->Types of attributes and methods<-----------------------------
class Animal:
    name = "lion"   #class attribute
    #when we make a attribute using self then it is called instanse attribute

    def __init__(self, age):
        self.age = age #instance attribute

    def show(self):    #instance method, because we make it using 'self'
        print("how are you")
    
    #class method -> works with the class
    
    @classmethod                #it is a decorater
    def hello(cls):                 #this cls will target the class location
        print("How are you brother")    #we cant access the class attributes from here

    #static method -> dont target class or object, its a simple method

    @staticmethod     #decorater
    def staticHuji():
        print("This is a static method")
    

#calling these functions 
obj = Animal(25)
obj.show()  #calling instance method
obj.hello()  #callling class method
obj.staticHuji() #calling static method

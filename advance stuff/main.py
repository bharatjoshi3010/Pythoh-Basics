# Decorator
"""
A decorator is just a function that modifies another function without changing its actual code.
"""

# creating a decorator

# def decorate(func):
#     def wrapper():
#         print("I will print myself before the function hello")
#         func()
#         print("I will print after the function hello")
#     return wrapper


# @decorate          #whenever we call a decorator the function below the decorater goes as an argument to the decorater
# def hello():
#     print("Hello I am Bharat")

# hello()

## another example -->
# def decorateAdd(func):
#     def coverMe(a, b):
#         print("The addition to your numbers are : ")
#         func(a,b)
#         print("Thank you for using")
#     return coverMe

# @decorateAdd
# def add(a, b):
#     print(a+b)

# add(10, 20)

## but what if we want to make it for adding multiple numbers then we use the concept of args and kargs

# ---------> Args and Kargs <-------------
# Used to accept flexible number of arguments in function
# WE USE * , ** for the args and kargs
# Args(*) : Arguments
# Kargs(**) : Keyword Arguments


# ## Example Args
# def addition(*hihi):    #the variable behind the * becomes the tuple (now it can take any number of arguments), this variable is called args
#     sum = 0
#     for i in hihi:
#         sum = sum + i
#     print(sum)

# addition(12, 34, 23, 45)

# #Example  : Kargs

# def information(**hihihi):       #it will make an dict of this variable(key value pair), and 
#     print("Your information is \n")
#     for i in hihihi:
#         print(f"{i} : {hihihi[i]} ")

# information(name = "Bharat Joshi", age = 23, designation = "AI/ML")

"""
-> The output of this code is like :

Your information is

name : Bharat Joshi
age : 23
designation : AI/ML
"""


# ## args and kargs with decorater 

# def dost(func):
#     def coverrrr(*hi):
#         print("The addition to your number are ")
#         func(*hi)
#         print("Thank You I hope you liked it")
#     return coverrrr

# @dost
# def addMultiple(*hi):
#     sum = 0
#     for i in hi:
#         sum = sum + i
#     print(sum)

# addMultiple(15,56,89,32,45,78)

#### List, Dictionary and set comphrehension :

# lables = ["Even" if x % 2 == 0 else "Odd" for x in range(5)]

# evens = {x: x*x for x in range(10) if x % 2 == 0}

# unique_even_squares = {x*x for x in range(10) if x % 2 == 0}

# print(lables)
# print(evens)
# print(unique_even_squares)


#### lambda function : 
'''
-> An anonymous , inline function defined using the lambda keyword 
-> used for short, simple functions that are used only once or temporatily
-> you can have multiple arguments but there will be only one expression

'''

# #Example :
# addition = lambda a,b : a+b

# print(addition(12,13))

# Square of a number 
# square = lambda x:x**2
# print(square(4))

# ###check even or odd -->
# check_even = lambda x:"Even" if x%2==0 else "Odd"
# print(check_even(7))


# map filter zip


# ## -------> Map <--------
"""
-> Map is used for applying a function to multiple items 
-> Takes a list (or any sequence)
-> applies the same function to every item in that list 
-> Gives you back a new list (in Python 3, it gives a map object which you can convert to a list)
"""

# numbers = [1, 2, 3, 4]
# # map(function, itterable)
# # function -> We can use a simple function as well as lambda function
# # itterable -> tuple, list, dict, 
# doubled = map(lambda x: x*2, numbers)
# #map return a object -> Then we convert it to list 
# print(list(doubled))
# #use map() when you want to transform every item in a list.

# ## -------> Filter <--------
"""
-> used to filter out the stuff
-> take a list (or other sequence)
-> check each item using a function (a test)
-> keeps only the item that pass the test (ie. return True)
"""

# numbers = [1, 2, 3, 4, 5]
# evens = filter(lambda x: x % 2 == 0, numbers)
# print(list(evens))

# # orrrr

# def even(x):
#     if x%2 == 0:
#         return True
#     else :
#         return False
    
# a = [1, 2,3, 4, 5, 6, 7 ,8 ,89 ,9, 65, 42, 50]

# result = filter(even, a)
# print(list(result))



####### Modules and packages

"""
Module : Module is just a single file containg code we can use this file code in other file.

contains functions, variables or classes


"""

import math 
print(math.sqrt(16))


'''
Package :
it a folder that contains modules

'''

#syntax ->  from modelss import hello, maths

# modelss is a folder inside that there are two models(files) hello, maths

# if you want to access a folder inside the package(folder) use 

# from modelss.model import hello, maths
#######modelss-> model
# its a single line comment
''' its a multi line comment, also used to store long pera graphs'''

"""its also a multi line commnet """

#variable
# name = "bharat"   
# age = 12
# print(name)

# Accessing the string....
# this_is_a_string = "i am a string i can access it anything here...."
# print(this_is_a_string[3])
# print(this_is_a_string[-1])    #it starts from the end

# String slicing
# a = "hello"
# # nameOfString(startingIndex:endingIndex:gap)
# print(a[1:4:1])
# print(a[1:5:2])

# # typecasting
# a = 12     #its a number
# print(type(a))
# print(type(str(a)))   #by doing this we converted 'a' number to a string

# #input output
# name = input("Enter your name : ")  #it takes all the input as string
# print(f"My name is {name}!")   #its called formated string.
# #type casting while taking input
# age = int (input("Enter your age : "))
# print(f"my age is {age}")

"""
operators 
1. Arithmatic opreator(+, -, *, /, //, %, **)
2. Assignment operator(=) -> compound assignment operator(+=)
3. Comparison operator (string are compared on the basis of asci value)
4. Logical operator (and, or, not)
"""

# Conditional Statement
"""
if
if-else
if-elif-else
"""

# gender = str(input("Enter your gender (m or f): "))
# if(gender == 'm'):
#     print("So you are a Male")
# elif(gender == 'f'):
#     print("So you are a female")
# else:
#     print("ok so u are not binary")

# loops:
'''
for : when you know the number of iterations
while : You dont not have any idea about the number of iteration


extra:
range function (range(fromWhere, tillWhere, steps)) - you have 3 points from where you want to start, till where you want to stop and how many steps you want 
default : range(tillWhere)    formwhere and steps are 1 at default
we can give negative step if we want to go from higher to a lower number like 'len of string' to '0'.


'''

#  finding the factor of a number
# n = int(input("Enter a number : "))
# for i in range(1, n+1, 1):
#     if(n%i == 0):
#         print(i)



#loops for string
'''
for itterating in the string
1. Using index values
2. Iterating directly over the string

'''

# # using index values 
# a = "hello my name is bharat"
# for i in range(0, len(a), 1):
#     print(a[i])

# #directly iterating
# hello = "i am also a string"

# for i in hello:
#     print(i)

"""
break and continue
break : break the loop(stops the loop)
continue : skips the itteration
"""

# #its a string find how much chr, symbol and digits in it
# str1 = "P@#yn26at^&i5ve" 
# chars, symbol, digits = 0, 0, 0
# for i in str1:
#     if(i.isalpha()):
#         chars += 1
#     elif(i.isnumeric()):
#         digits += 1
#     else:
#         symbol +=1
# print(f"there are {chars} charachters \n {digits} digits \n {symbol} symbols ")


# # While loop

# # Guess the random number :
# import random

# num = random.randint(1, 100)
# guess = int(input("guess the number"))
# count = 0

# while num != guess :
#     count += 1
#     if(guess > num):
#         print("No, The gussed number is larger then the actual one")
#     else:
#         print("No, The gussed number is smller then the actual number")
#     guess = int(input("guess the number"))

# print(f"You guessed it right, In {count} attempt.")
    

# #All these are primitive approach and now we move towards the functional approach

## normal function
# def hello():
#     print("i am bharat")

# hello()

## perametrized function
# def hello(name):     #name is a perameter and bharat is argumnet
#     print(f"hello {name}")

# hello("bharat")      #it takes one perameter and the value of the perameter is called argument...

'''
there are three types of argument 
1. positional argument
2. keyword argument
3. default argument
'''


# #positional argument
# def hello(name, age, city):
#     print(f"hello I am {name} of age {age}, from the city {city}")
# hello("bharat", 23, "almora")   #it takes the argument based on the position like first one is the first place second one is the second place

# #keyword argument
# hello(age=13, name="kartik", city="dundekh")   #it takes the argument values based on the keyword

# #default argument
# def hello(name = "Mr. India"):
#     print(f"Hello {name}")

# hello("bharat")     #it gives bharat
# hello()          #it gives the default argument 


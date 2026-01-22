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

'''
data structure :
    there are four types of inbulit data structure
        1. list 
        2. tuple
        3. set
        4. dictionry
    Custom data structure :
        stack 
        queue
        linked list 
        graph etc.
    
        
    List -> mutable, ordered(can be accssed by the index), hetrogenous, contains duplicate
    tuple -> Imutable, ordered(can be accssed by the index), hetrogenous, contains duplicate
    Set->   mutable, unordered(can not be accssed by the index), hetrogenous, not contains duplicate
    Dictionry ->   mutable, ordered(can be accssed by the index), hetrogenous, key must be unique

'''

# ##<----------------------- List ------------------------------->

# fruits = ["apple", "banana", "cherry", 30]     #defined using []

# # it treverse over the list and i stores the value of element for each iteration
# for i in fruits:
#     print(i)

# print(fruits[3])
# print(fruits[2])

# fruits[3] = "papaya"    #mutable
# print(fruits)    #prints the whole list

# fruits.append("grapes")   #add this element in the list
# print(fruits) 

# fruits.insert(2, "mango")  #add mango in the second index
# print(fruits) 

# fruits.extend(["peach", "lichi", "lemon"])  #add multiple elements at the end
# print(fruits)

# fruits.remove("papaya") #remove the first occurance of "papaya"
# print(fruits)

# popped_item = fruits.pop(2) #it returns the element from 2nd index of the list and remove it from the list
# print("we popped :---->",popped_item)
# print(fruits)

# index = fruits.index("lemon")  #returns the index number of "lemon"
# print(index)

# count = fruits.count("grapes") #counts the number of occurences of "grapes"
# print(count)


# fruits.sort()     #sort the list in assending order
# print(fruits)   

# fruits.reverse()  #reverse the list order
# print(fruits)

# new_fruits = fruits.copy()  #creates a copy of fruit
# print(new_fruits)

# new_fruits.clear() #remove all the elements from the list
# print(new_fruits)

# ##<----------------------- Tuples ------------------------------->

# t = ("hello", "hi", "kya haal", "bus sab badiya")

# # it treverse over the tuple and i stores the value of element for each iteration
# for i in t:
#     print(i)

# index = t.index("hi")  #tells the index of "hi"
# count = t.count("hello") #conut the occurences of "hello"

# print(index , count)
# # tuple have only these two methods

# ##<----------------------- Sets ------------------------------->

# s= {1, 2, 3, "bharat"}

# print(s)

# # it treverse over the tuple and i stores the value of element for each iteration
# for i in s:
#     print(i)

# s.add(5)  #adds 5 to the set
# print(s)

# s.remove(2) #remove 2 from the set, but if there is no 2 in the set then it will give an error
# print(s)

# s.discard(3) #if present then delete otherwise no problem
# print(s)

# popedElemnt = s.pop()   #return random element
# print(popedElemnt)

# s.clear #remove all elements from the set
# print(s)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 7, 9}

#union
# union_set = a.union(b)
# print(union_set)
# print(a | b)   #also do union

# #intersection
# intersection_set = a.intersection(b)
# print(intersection_set)
# print(a & b)   #also do intersection

# #difference
# difference_set = a.difference(b)
# print(difference_set)
# print(a - b)    #also do the difference

# #symmetric diffrence
# symmetric_diff = a.symmetric_difference(b)
# print(symmetric_diff)
# print(a ^ b)    #also do the symmetric diffrence

#dictionary
# (key : value pair)
# student = {"name" : "john", "age":20}
# print(student["name"])

# student["name"] = "bharat"   #updating the value
# student["address"] = "almora"  #creating new key and value
# print(student)
# del student["address"]     #deletes the student address key and value
# print(student)

# #default loop is set on keys but we can set it to values

# for i in student:
#     print(i)            #give keys only
 
# for i in student:
#     print(i, ":", student[i])       #give both key and value

# #dicName[key]  --> gives the value of this key


# # help(dict)  #you can check all reated functions


###### -->>>> deeply copy

##similarly the deep copy and shallow copy concept work in dictionry


# #merging two dictionry

# d1 = {10:100, 20:200, 40:300}
# d2 = {40:400, 50:500, 60:600}

# for i in d2:
#     d1[i] = d2[i]

# print(d1)

##sum all the values in the dictionry
# d1 = {10:100, 20:200, 40:300}

# sum =0
# for i in d1:
#     sum += d1[i]

# print(sum) 

##find occurance of each digit in a list 

# a =[1,1,1,1,1,2,3,3,2,2,3,3,34,4,5,6,66,6,8,6,6,6,6]

# d={}   #an empty dictionry
# for i in a:
#     if i in d.keys():           #tells if there is such key in 'd' which is similar to i
#         d[i] += 1
#     else:
#         d[i] = 1

# print(d)

# #merging two dictionry by adding values of common keys

# d1 = {10:100, 20:200, 40:300}
# d2 = {40:400, 50:500, 60:600}

# for i in d2:
#     if i in d1.keys():
#         d1[i] += d2[i]
#     else:
#         d1[i] = d2[i]
# print(d1)

'''
<-------------------------------------------Exception Handling--------------------------->
syntax error 
indentation error
tab and space error

these can't be handled 
what can be handled are called "Exception".

Exceptions:
    unexpected events or errors that occurs during the execution of program.
    {stops the program flow}

    exception handling keywords:
    try  -> Wrap the block of code that might cause an exception
    except -> Handle the exception if it occurs
    else -> Run code only if no exception occurs
    finally -> run code no matter what, whether there's an exception or not
    raise -> manually throw an exception

'''
# try:
#     a = int(input("Tell your number :- "))
#     print(10/a)

# except Exception as err:                      #or we can directly write the name of the exception here
#     print(f"Sorry there is an err called {err}")

# else:                                       #ru only if no exception occurs
#     print("Good there is no exception")

# finally:
#     print("no matter what mai to chalunga hi")

# print("Program completed")

##use of raise
# age = int(input("tell your age :- "))
# try: 
#     if age<10 or age>18:
#         raise ValueError("Your age must be between 10 or 18")      #so we raised this error by ourself
#     else:
#         print("Welcome to the club")
# except Exception as err:
#     print(f"an error occured {err}")

# print("The club will start soonnnn.....")

'''
<-------------------------------------------File Handling--------------------------->

we can perform CRUD operation in file..

but at first we open it, and define the operation
open('path of your file ', mode)   --> by using this function you can read the file anywhere 
1 -> the default mode is 'r' read mode..
2 -> 'w' wite mode
3 -> 'a' append mode
4 -> 'x' write mode (if file not exist then throws a error, not create a new file )


'''

# p = open('D:\Code\hello.txt')    #you can write the whole path here (and this will open in default read mode):
# print(p.read())    #now it will print the whole file "hello.txt"

# r =open("superman.txt", 'w')       #it will work for writing only, write if file exist and if not make a file with this name and then write on it.
# #it will remove all the old data of file 
# r.write(" Hello my name is gangadhar ")  
# r.close()

# # if you do not want to change old data, you just want to add some new lines then do append

# s= open("appendaWala.txt", 'a')    #if file not found, append will make a new one
# s.write(" mujhe baad mai append kiya")  
# s.close



# #default mode is read mode

""" now we are making a mini project on file handling"""


from pathlib import Path
# from -> Used to import specific things from a module.
# pathlib -> A standard Python module used to work with files and directories in an object-oriented way.
# path -> represent file and folder path

import os

def readfileandfolder():          #this will tell which file and folder exist in our current directory
    path = Path('')       #it shows the current working directory
    items = list(path.rglob('*'))
    '''
    rglob('*')

    r → recursive

    glob → pattern matching

    '*' → means everything (files + folders)

    👉 This finds all files and folders recursively.

    list() -> Converts results into a list so we can loop over it.
    '''
    for i, items in enumerate(items):
        # enumerate() -> Gives index + value together.
        print(f"{i+1} : {items} ")

def createfile():
    try:
        readfileandfolder()    #it will show existing files of this folder
        name = input("Please tell your file name :- ")
        p = Path(name)      #creates a path object for given file name
        if not p.exists():   #.exists check whether the file or folder exist or not
            with open(p, "w") as fs:
            #with -> context manager, automatically close the file after use
            # fs -> fileSystem object
                data = input("What you want to write in this file : ")
                fs.write(data)
#We can write it like this also but writing 'with' is more suitable
            # writeee = open(p, 'w')
            # data = input("What you want to write in this fileee : ")
            # writeee.write(data)
            
            print(f"File created successfully")
        else:
            print(f"File created successfully")
    except Exception as err:
        print(f"An error occured as {err}")

def readFile():
    try:
        readfileandfolder()
        name = input("which file you want to read ")
        p = Path(name)
        if p.exists() and p.is_file():    #is_file() ensures path is a file not a folder
            with open(p, 'r') as fs:
                data = fs.read()
                print(data)

            print("Readed succesfully")
        else:
            print("The file doesn't exist")
    except Exception as err:
        print(f"An error occured as {err}")

def updateFile():
    try:
        readfileandfolder()
        name = input("tell which file you want to update :- ")
        p= Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing the name of your file : ")
            print("Press 2 for overwriting the data of your file : ")
            print("Press 3 for appending some content in your file :")

            res = int(input("Tell your response : - "))

            if res == 1:
                name2 = input("Tell Your new file name : ")
                p2 = Path(name2)
                p.rename(p2)
            
            if res == 2:
                with open(p, 'w') as fs:
                    data = input("Tell what you want to write this is overwrite to the file : ")
                    fs.write(data)
            
            if res == 3:
                with open(p, 'a') as fs:
                    data = input("Tell what you want to append on this file : ")
                    fs.write(" "+data)
    except Exception as err :
        print(f"An error occured as {err}")        

def deleteFile():
    try:
        readfileandfolder()
        name = input("Which file you want to delete :")
        p = Path(name)

        if p.exists() and p.is_file():
            os.remove(p)
            print("File removes successful")

        else :
            print("No such file exist")
    except Exception as err:
        print(f"An error has occured as {err}")




print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deletion a file")

check = int(input("Please tell your response :- "))

if check == 1:
    createfile()

if check == 2:
    readFile()

if check == 3:
    updateFile()

if check == 4:
    deleteFile()


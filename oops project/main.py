# Bank Management Project
"""
Bank Account 
Deposit money 
Withdraw money 
Details 
Update details
Delete details


-> We store the data inside the JSON file
-> Working of this JSON 
json(not infile) -> DUMMY(infile) {update dummy } -> json(save updates of dummy inside the json)
"""

import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    #Loading the existing bank data when app runs for the first time
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exist")
    except Exception as err:
        print(f"An exception occured as {err}")

    #updating the dummy data detail in the main (data.json) file
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))
        # in this function we opened the database in write mode and then dumps the updated dummy data on the data.json file

    #Generating new unique account number
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        #it will choose 3 random letters
        num = random.choices(string.digits, k=3)
        #it will choose 3 random digits
        spchar = random.choices("!@#$%^&*", k=1)
        #it will choose 1 random letter
        id = alpha + num + spchar
        random.shuffle(id)   #after suffling we get a list and we convert list to string again by following
        return "".join(id)

    # Creating a New Account in the bank
    def createaccount(self):
        dataNew = {
            "name" : input("Tell your name :- "),
            "age" : int(input("Tell your age :- ")),
            "email" : input("Tell your email :- "),
            "pin" : int(input("Tell your 4 number pin :- ")),
            "accountNo." : Bank.__accountgenerate(),
            "balance" : 0
        }
        if dataNew['age'] < 18 or len(str(dataNew['pin'])) != 4:
            print("Sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in dataNew:
                print(f"{i} : {dataNew[i]}")
            print("Please note down your acccount number ")

            Bank.data.append(dataNew)   
            #appending the new users details in the dummy data

            Bank.__update()
            #it will update the actual database(data.json)

    def depositmoney(self):
        accnumber = input("Please tell your account number : ")
        pin = int(input("Please tell your pin as well :"))
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        #it is list comprehansion and it will extract that user which have same account number and pin 

        if userdata == False:
            print ("Sorry no data found")
        
        else:
            amount = int(input("How much you want to deposit : "))
            if amount > 10000 or amount < 0:
                print("Sorry the amount is too much you can deposit below 10000 and above 0")
            else:
                userdata[0]['balance'] += amount
                #the userdata is inside the list and it is the first element of the list so we accessed the first element of the list
                Bank.__update()
                print("Amount deposit successful")

    def withdrawMoney(self):
        accnumber = input("Please tell your account number :")
        pin = int(input("Please tell your pin as well :"))
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        #it is list comprehansion and it will extract that user which have same account number and pin 

        if userdata == False:
            print ("Sorry no data found")
        
        else:
            amount = int(input("How much you want to Withdraw : "))
            if amount > 10000 or amount < 0:
                print("Sorry the amount is too much you can withdraw below 10000 and above 0")
            elif amount > userdata[0]['balance']:
                print("Insufficient Balance")
            else:
                userdata[0]['balance'] -= amount
                #the userdata is inside the list and it is the first element of the list so we accessed the first element of the list
                Bank.__update()
                print("Amount Withdraw successful")

    def showDetails(self):
        accnumber = input("Please tell your account number : ")
        pin = int(input("Please tell your pin as well : "))
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print ("Sorry no data found")
        
        else:
            print("Your information are \n")
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")

    def updateDetails(self):
        accnumber = input("Please tell your account number : ")
        pin = int(input("Please tell your pin as well : "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print ("Sorry no data found")
        
        else:
            print("Details Found ! \n Tell what you want to update : ")
            print("Press 1 for NAME ")
            print("Press 2 for EMAIL ")
            print("Press 2 for PIN ")

            uCheck = int(input("Make a choice : "))
            if(uCheck == 1):
                userdata[0]["name"] = input("Enter the new name : ")
                Bank.__update()
                print("Name changed successfully.")
            elif(uCheck == 2):
                userdata[0]["email"] = input("Enter the new email : ")
                Bank.__update()
                print("Email changed successfully.")
            elif(uCheck == 3):
                userdata[0]["pin"] = int(input("Enter the new pin : "))
                Bank.__update()
                print("Pin changed successfully.")
            else:
                print("Plase make a valid choice")

    def Delete(self):
        accnumber = input("Please tell your account number : ")
        pin = int(input("Please tell your pin as well : "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print ("Sorry no data found")
        
        else:
            check = input("Press 'Y' if you actually want to delete the account : ")
            if check == 'Y' or check == 'y':
                index = Bank.data.index(userdata[0])
                #from here we get the index of the User we are going to delete
                Bank.data.pop(index)
                print("Account Deleted Successfully")
                Bank.__update()
            else :
                print("Deletion Canceled")


user = Bank()
print("Press 1 for creating an account ")
print("Press 2 for Depositing the money in the bank ")
print("Press 3 for withdrawing the money")
print("Press 4 for details")
print("Press 5 for updating the details")
print("Press 6 for deleting your account")

check = int(input("Tell your response : - "))

if check == 1:
    user.createaccount()

elif check == 2:
    user.depositmoney()

elif check == 3:
    user.withdrawMoney()

elif check == 4:
    user.showDetails()

elif check == 5:
    user.updateDetails()

elif check == 6:
    user.Delete()

else:
    print("Please make a valid choice")
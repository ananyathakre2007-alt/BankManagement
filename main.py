from pathlib import Path
import json
import random
import string
class Bank:
    database="database.json"#permanent
    data=[]#temperory

    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())#string to list... phle str read then convert to list

        else:
            print("sorry we are facing some issues")

    except Exception as err:
        print(f"An error occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,"w") as fs:
            fs.write(json.dumps(cls.data))#list to string(json format) ispe phle json .dump se str me convert then write
 
    @staticmethod
    def __accountno():
        alpha=random.choices(string.ascii_letters,k=5)
        digits=random.choices(string.digits,k=4)
        id=alpha+digits
        random.shuffle(id)
        return "".join(id)#used to convert a list to string .--.join()

    def createaccount(self):
        d={
            "Name":input("Please  Tell your name : "),
            "Email":input("please tell your mail : "),
            "phone no":int(input("tell your phone number")),
            "pin":int(input("Please tell your 4 digit pin")),
            "account no" : Bank.__accountno(),
            "balance":0
        }
        if len(str(d["pin"]))!=4:
            print("Please review your pin")

        elif len(str(d["phone no"]))!=10:
            print("Please review your phone number")

        else:
            Bank.data.append(d)
            Bank.__update()

    def deposit_money(self):
        acc_No=input("tell your account number : ")
        pin=int(input("Enter your pin : "))
        user_data=[i for i in Bank.data if i["account no"]==acc_No and i['pin']==pin]#first i mtlb jo append krna h ..if condition true hone pe
        print(user_data)
        if not user_data:
            print("user not found")
        else:
            amount=int(input("Enter amount to be deposited : "))
            if amount<=0:
                print("Invalid amount")
            elif amount > 10000:
                print("Greater than 10000")
            else:
                user_data[0]['balance']+=amount
                Bank.__update()
                print("Amount Credited")

#alternative for list comprehension

# user_data = None
# for i in Bank.data:
#     if i["Account No"] == acc_No and i["pin"] == pin:
#         user_data = i
            

    def withdraw_money(self):
        acc_No=input("tell your account number : ")
        pin=int(input("Enter your pin : "))
        user_data=[i for i in Bank.data if i["account no"]==acc_No and i['pin']==pin]
        if not user_data:
            print("user not found")
        else:
            amount=int(input("Enter amount to be deposited : "))
            if amount<=0:
                print("Invalid amount")
            elif amount > 10000:
                print("Greater than 10000")
            else:
               if  user_data[0]['balance']<amount:
                print("Insufficient balance")
               else:
                user_data[0]['balance']-=amount
                Bank.__update() 
                print("Amount Credited")
            
    def details(self):
        acc_No=input("tell your account number : ")
        pin=int(input("Enter your pin : "))
        user_data=[i for i in Bank.data if i["account no"]==acc_No and i['pin']==pin]
        if not user_data:
            print("user not found")
        else:
            for i in user_data[0]:#user_data will point to alist and user_data[0] will point to a dictionary.
                print(i,user_data[0][i]) 

    def update_details(self):
        acc_No=input("tell your account number : ")
        pin=int(input("Enter your pin : "))
        user_data=[i for i in Bank.data if i["account no"]==acc_No and i['pin']==pin]
        if not user_data:
            print("user not found")
        else:
            print("You can not change account number")
            print("Now update your details and skip if you dont want to update")
            
            new_data={ "Name":input("Enter your new name : "),
                      "Email":input("enter your new email: "),
                      "phone no":input("Enter new phone number : "),
                      "pin":input("Enter new pin: ")
                      } 
            new_data["account no"]=user_data[0]["account no"]
            new_data["balance"]=user_data[0]["balance"]
            
            for i in new_data:
                if new_data[i] =="":
                    new_data[i]=user_data[0][i]

            print(new_data)
    

            for i in user_data[0]:
                if user_data[0][i]==new_data[i]:
                    continue

                else:
                    if new_data[i].isnumeric():
                      user_data[0][i]=int(new_data[i])
                    else:
                        user_data[0][i]=new_data[i]
            
            
            print(user_data)
            Bank.__update()

    def delete_account(self):
        acc_no=input("Enter account no. to be deleted : ")
        pin=int(input("Enter pin : "))
        user_data=[i for i in Bank.data if i["account no"]==acc_no and i["pin"]==pin]
        if not user_data:
            print("Account Not found")
        else:           
            for i in Bank.data:
                if i["account no"]==acc_no and i["pin"]==pin:
                    Bank.data.remove(i)

        Bank.__update()
        print("Data deleted")


user=Bank()
print("press 1 for creating an account")
print("press 2 to deposit money ")
print("press 3 to withdraw money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting the account")

check=int(input("Tell your choice :-"))

if check == 1:
    user.createaccount()

if check == 2:
    user.deposit_money()

if check ==3:
    user.withdraw_money()

if check == 4:
    user.details()

if check==5:
    user.update_details()

if check==6:
    user.delete_account()



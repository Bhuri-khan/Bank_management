import json
import os
import datetime

path=r"C:\Users\AFREEN\Desktop\bank_managment\bank_managment\database\bank.json"
bank=os.path.join(path)
path1=r"C:\Users\AFREEN\Desktop\bank_managment\bank_managment\logs\error.log"
error=os.path.join(path1)
path2=r"C:\Users\AFREEN\Desktop\bank_managment\bank_managment\logs\history.json"
history=os.path.join(path2)

class Withdraw:
    def __init__(self):
        self.date=datetime.datetime.now()
    def withdraw(self):
        try:
            with open(bank,"r") as file:
                data=json.load(file)
            while True:
                numbers=input("enter account number : ")
                if numbers.isdigit():
                    number=int(numbers)
                    break
                else:
                    print("invalid account number")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {numbers}\n")
            while True:
                amounts=input("enter withdraw amount : ")
                if amounts.isdigit():
                    amount=float(amounts)
                    break
                else:
                    print("invalid amount")
                with open(error,"a") as file:
                    file.write(f"[str{self.date}] [error] {amounts}\n")
            for i in data:
                if i["account_number"]==number:
                    if i["balance"]>=amount:
                        i["balance"]=i["balance"]-amount
                        with open(bank,"w") as file:
                            json.dump(data,file,indent=4)
                        print(f"{i["balance"]} successfuly withdraw")
                        # with open(history,"a") as file:
                        #     file.write(f"{amount} "is withdraw from " {number}")
                        return True
            else:
                print("amount is not withdraw yet")
        except Exception as e:
            print("error",e)
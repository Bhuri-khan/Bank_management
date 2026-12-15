import json
import os
import datetime

path=r"C:\Users\AFREEN\Desktop\bank_managment\bank_managment\database\bank.json"
bank=os.path.join(path)
path1=r"C:\Users\AFREEN\Desktop\bank_managment\bank_managment\logs\error.log"
error=os.path.join(path1)
path2=r"C:\Users\AFREEN\Desktop\bank_managment\bank_managment\logs\history.json"
history=os.path.join(path2)


class Tranfer:
    def __init__(self):
        self.date=datetime.datetime.now()
    def transfer(self):
        try:
            with open(bank,"r") as file:
                data=json.load(file)
            while True:
                numbers=input("enter sender's account number : ")
                if numbers.isdigit():
                    number=int(numbers)
                    break
                else:
                    print("invalid sender's account number")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {numbers}\n")
            while True:
                numbers1=input("enter resever's account number : ")
                if numbers1.isdigit():
                    number1=int(numbers1)
                    break
                else:
                    print("invalid receiver's account number")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {numbers1}\n")
            while True:
                amounts=input("enter transfer amount : ")
                if amounts.isdigit():
                    amount=float(amounts)    
                    break
                else:
                    print("invalid amount")
                    with open(error,"a") as file:
                        file.write(f"[str{self.date}] [error] {amounts}\n")
            sender=None
            receiver=None
            for i in data:
                if i["account_number"]==number:
                    sender=i
                if i["account_number"]==number1:
                    receiver=i
                if sender and receiver:
                    if sender["balance"]>=amount:
                        sender["balance"]=sender["balance"]-amount
                        receiver["balance"]=receiver["balance"]+amount
                        with open(bank,"w") as file:
                            json.dump(data,file,indent=4)
                            print(f"{amount} successfully transfer")
                            # with open(history,"a") as file:
                            #     file.write(f"{amount} is transfer from {sender_number} to {receiver_number}\n")
                            return True
            else:
                print("amount is not transfered yet")
        except Exception as e:
            print("error",e)        
from .deposit.deposit import Deposit
from .withdraw.withdraw import Withdraw
from .transfer.transfer import Tranfer

def main():
    while True:
        print("=========================================")
        print("1 : deposit")
        print("2 : withdraw")
        print("3 : transfer")
        print("4 : exit")

        choice=input("enter choice : ")

        if choice=="1":
            obj=Deposit()
            obj.deposit()
        elif choice=="2":
            obj=Withdraw()
            obj.withdraw()
        elif choice=="3":
            obj=Tranfer()
            obj.transfer()
        elif choice=="4":
            print("thanks to visit")
            break
        else:
            print("invalid choice")

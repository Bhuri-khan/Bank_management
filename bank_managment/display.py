from .deposit.deposit import Deposit
from .withdraw.withdraw import Withdraw
from .transfer.transfer import Tranfer
from .accounts.new_account import Creat
from .accounts.new_account import Account_signin
from .accounts.new_account import Update_account
from .accounts.new_account import View
from .accounts.new_account import Delete
from .admin_system.login.login import Login
class Menu:
    def menu(self):
        while True:
            print("----------------------------------------------")
            print("***********WELCOME TO ACCOUNT CREATE**********")               
            print("----------------------------------------------")
            
            print("1. New Account Create ")
            print("2. Account Update ")
            print("3. Account view ")
            print("4. Account Delete")
            print("5. Back")
            
            choice= input("Enter the choice:  ")
            if choice=="1":
                obj=Creat()
                obj.new_account()
                obj=Account_signin()
                obj.signin()
                
            elif choice =="2":
                obj=Update_account() 
                obj.update()
            elif choice=="3":
                obj=View()
                obj.account_view()
            elif choice=="4":
                obj=Delete()
                obj.delete()
            elif choice=="5":
                break               
            
            else:
                print("invalid choice try again ")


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


def meen():
    print("============= admin login =============\n")
    obj=Login()
    obj.login()
    while True:
        print("===========================================")
        print("*             BANK MANAGEMENT             *")
        print("===========================================")
        print("1. Account management ")
        print("2. Transaction management")
        print("3. Back")
        choice=input("enter the choice: ")
        if choice=="1":
            obj=Menu()
            obj.menu()
        elif choice=="2":
            main()
        elif choice=="3":
            break
        else:
            print("invalid choice ")        
        
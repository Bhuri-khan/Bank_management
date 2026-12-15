import json
import datetime
import uuid
import stdiomask
path=r"C:\baank_management\database\account.json"

class Creat:
    def new_account(self):
    
        with open(path,"r") as file:
            data=json.load(file)
        
        uid=str(uuid.uuid4())[:8]
        acount_number=str(uuid.uuid4())[:10]
        while True: 
            name = input("enter the name:  ")
                
            if len(name)>2:
                if name.isalpha():
                    break
                else:
                    with open("loggs/error.log","a") as file:
                        file.write(f"[str{datetime.datetime.now()}] - [ERROR] - ONLY ALPHA VALUE\n")
                        print("only alpha value")
            else:
                with open("loggs/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now()}]-[ERROR] - invalid name \n")
                    print("invalid name ")
        
        while True:            
            mobile_number=input("enter the mobile number:  ")
            
            if len(mobile_number)==10:
                if mobile_number.isdigit():
                    break
                else:
                    with open("loggs/error.log","a") as file:
                        file.write(f"[str{datetime.datetime.now()}] - [ERROR] - ONLY NUMBER VALUE\n")
                        print("only number value")
            else:
                with open("loggs/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now()}]-[ERROR] - invalid number \n")
                    print("invalid number ")
                    
        # while True:
        #     account_number=input("enter the account number: ")
        #     if len(account_number)==12:
        #         if account_number.isdigit():
        #             break
        #         else:
        #             with open("loggs/error.log","a") as file:
        #                 file.write(f"[str{datetime.datetime.now()}] - [ERROR] - ONLY NUMBER VALUE\n ")
        #                 print("only number value")  
        #     else:
        #         with open("loggs/error.log","a") as file:
        #             file.write(f"[str{datetime.datetime.now()}] - [ERROR] - invalid account number\n")
        #             print("invalid account number")
        while True:
                email=input("Please Enter Email ID: ")
                if len(email)>6:
                    if "@" in email and ".com" in email:
                        break
                    else:
                        print("Invalid Your Email ID")
                else:
                    with open("loggs/error.log",'a') as file:
                        file.write(f"[{str(datetime.datetime.now())}] [ERROR] - email - Invalid Your    Email \n")
                    print("Invalid email")
         
        while True:
            password=stdiomask.getpass("Please Enter Password: ",mask="*")
            if len(password)>5:
                if password.isalnum():
                    break
                else:
                    print("Invalid Your Password")
            else:
                print("Please 6 character password try again")
                
                with open("loggs/error.log",'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - password - Invalid Your Password \n")
                print("Invalid password")
        while True:
            balances=input("enter account balance : ")
            if balances.isdigit() and balances>="2000":
                balance=float(balances)
                break
            else:
                print("invalid account balance")
       
        date_time=datetime.datetime.now()
        dictionary={
            "uid":uid,
            "name":name,
            "mobile_number":mobile_number,
            "account_number":  acount_number,
            "email":email,
            "balance":balance,
            "password":"*"*len(password),
            "date_time":str(date_time)
            
        }
        data.append(dictionary)
        with open(path,"w") as file:
            json.dump(data,file,indent=4)
        print("data save succesfully")
class Account_signin:            
    def signin(self):

        with open("Restaurant_system/database/staff.json", 'r') as file:
            data = json.load(file)
        while True:
            email = input("Please Enter Email ID: ")
            if len(email) > 6 and "@" in email and ".com" in email:
                email_exists = False

                for i in data:
                    if i["email"] == email:
                        email_exists = True
                        break
                if email_exists:
                    print("Email already registered. Please enter another email.")
                    continue
                else:
                    break
            else:
                print("Invalid Email ID")

                with open("loggs/error.log", 'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Email\n")
        while True:
            password = stdiomask.getpass("Please Enter Password: ", mask="*")
            if len(password) > 5 and password.isalnum():
                break
            else:
                print("Invalid Password. Please try again.")

                with open("loggs/error.log", 'a') as file:
                    file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Password\n")
        while True:
            for i in data:
                if i["email"] == email and i["password"] == password:
                    print("Staff Signin Successful")
                    return

            print("Invalid Email and Password. Please try again.")
            email = input("Please Enter Email ID: ")
            password = stdiomask.getpass( "Please Enter Password: ", mask="*")         
            
class Update_account:
    def update(self):

        try:
            with open(path,'r') as file:
                update_data=json.load(file)
            while True:
                email=input("Enter Email ID & ID : ")
                if email:
                    break
                else:
                    with open("loggs/error.log",'a') as invalid_email_error:
                        invalid_email_error.write(f"[{str(datetime.datetime.now())}] [ERROR]  - Email ID or ID - Invalid Email ID & ID\n")
                    print("Invalid Email ID & ID")
            found=0
            for update in update_data:
                if update["email"]==email or update["id"]==email:
                    found=1
                    while True:
                        print("================================")
                        print("--------- Update Menu ----------")
                        print("================================")
                        print("1. Name Update")
                        print("2. Email Update")
                        print("3. Phone Number Update")
                        print("4. password update")
                        print("5. Exit")
                        update_choice=input("Enter Update Choice: ")
                        if update_choice=="1":
                            while True:
                                new_name=input("Enter New Name: ").strip()
                                if len(new_name)>2:
                                    if new_name.replace(" ","").isalpha():
                                        break
                                    else:
                                        with open("loggs/error.log",'a') as update_name_error:
                                            update_name_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Name - Alpha Value Only\n")
                                        print("Alpha Value Only")
                                else:
                                    with open("loggs/error.log",'a') as new_name_allow:
                                        new_name_allow.write(f"[{str(datetime.datetime.now())}][ERROR] - Update  - New Name - Maximum 3 Character Allow\n")
                                    print("Maximum 3 Character Allow")
                            update["name"]=new_name
                            with open(path,'w') as name:
                                json.dump(update_data,name,indent=4)
                            with open("loggs/error.log",'a') as name_log:
                                name_log.write(f"[{str(datetime.datetime.now())}] [ERROR]- Name Update Successful {email}\n")
                            print("Name Update Successful")
                            
                        elif update_choice=="2":
                            while True:
                                try:
                                    new_email=input("Enter New Email: ")
                                    if len(new_email)>5:
                                        if new_email.isalnum():
                                            break
                                        else:
                                            with open("loggs/error.log",'a') as new_password_alpha:
                                                new_password_alpha.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Alpha Number Value Only\n")
                                            print("Alpha Number Value Only")
                                    else:
                                        with open("loggs/error.log",'a') as password_greater:
                                            password_greater.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Password must be at leasts 6 Digit\n")
                                        print("Password must be at leasts 6 Digits")
                                except ValueError:
                                    with open("loggs/error.log",'a') as new_password_error:
                                        new_password_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - New Password - Alpha Number Value Only\n")
                                    print("Alpha Number Value Only")
                            update["email"]=new_email
                            with open(path,'w') as password:
                                json.dump(update_data,password,indent=4)
                            with open("loggs/error.log",'a') as password_log:
                                password_log.write(f"[{str(datetime.datetime.now())}] [INFO]- Password Update Successful {email}\n")
                            print("Email Update Successful")
                        elif update_choice=="3":
                            
                            
                            while True:
                                try:
                                    new_phone_number=input("Enter New Phone Number: ")
                                    if len(new_phone_number)>9:
                                        if new_phone_number.isalnum():
                                            break
                                        else:
                                            with open("loggs/error.log",'a') as new_password_alpha:
                                                new_password_alpha.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Alpha Number Value Only\n")
                                            print("Alpha Number Value Only")
                                    else:
                                        with open("loggs/error.log",'a') as password_greater:
                                            password_greater.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Password must be at leasts 6 Digit\n")
                                        print("Password must be at leasts 6 Digits")
                                except ValueError:
                                    with open("loggs/error.log",'a') as new_password_error:
                                        new_password_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - New Password - Alpha Number Value Only\n")
                                    print("Alpha Number Value Only")
                            update["phone_number"]=new_phone_number
                            with open(path,'w') as phone:
                                json.dump(update_data,phone,indent=4)
                            with open("loggs/error.log",'a') as password_log:
                                password_log.write(f"[{str(datetime.datetime.now())}] [ERROR]- Password Update Successful {email}\n")
                            print("Phone Number Update Successful")
                            
                        elif update_choice=="4": 
                            
                            while True:
                                try:
                                    new_password=input("Enter New Password: ")
                                    if len(new_password)>6:
                                        if new_password.isdigit():
                                            break
                                        else:
                                            with open("loggs/error.log",'a') as file:
                                                file.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Alpha Number Value Only\n")
                                            print("Alpha Number Value Only")
                                    else:
                                        with open("loggs/error.log",'a') as password_greater:
                                            password_greater.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update  - New Password - Password must be at leasts 6 Digit\n")
                                        print("Password must be at leasts 6 Digits")
                                except ValueError:
                                    with open("loggs/error.log",'a') as new_password_error:
                                        new_password_error.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - New Password - Alpha Number Value Only\n")
                                    print("Alpha Number Value Only")
                            update["phone_number"]=new_phone_number
                            with open(path,'w') as phone:
                                json.dump(update_data,phone,indent=4)
                            with open("loggs/error.log",'a') as password_log:
                                password_log.write(f"[{str(datetime.datetime.now())}] [ERROR]- Password Update Successful {email}\n")
                            print("Phone Number Update Successful")
                            
                        
                        elif update_choice=="5":
                            
                            with open("loggs/error.log",'a') as exit:
                                exit.write(f"[{str(datetime.datetime.now())}] [ERROR]] - EXIT Program Close Successfully {email}\n")
                            print("Account Management System Close Successfully.")
                            break
                        else:
                            with open("loggs/error.log",'a') as update_staff_choice:
                                update_staff_choice.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update Staff - Update - Invalid Your Update Choice\n")
                            print("Invalid Your Update Choice")
                            
            if found==0:
                with open("loggs/error.log",'a') as invalid_email:
                    invalid_email.write(f"[{str(datetime.datetime.now())}] [ERROR] - Invalid Email ID {email}\n")
                print("Invalid Email ID")
                return
            else:
                with open("loggs/error.log",'a') as data_not_found:
                    data_not_found.write(f"[{str(datetime.datetime.now())}] [ERROR] - Update - Data is no found\n")
                print("Data is Not found")
                return
        except FileNotFoundError:
            with open("loggs/error.log",'a') as update_staff:
                update_staff.write(f"[{str(datetime.datetime.now())}] [ERROR] Update  - account.json: File  id not found\n")
            print("Data Not Found")
            return
        
                                                 
                        
                
class View:
    def account_view(self):
        with open(path, "r") as file:
            data = json.load(file)
        try:
            for i in data:
                print("\n----- Accounts Details -----")
                print("Uid:", i["uid"])
                print("Name:", i["name"])
                print("Email:", i["email"])
                print("Password:", i["password"])
        except:
            print("Data is not found. Please enter the accout creat first.")
                                    
                                    
class Delete:
    def delete(self):
    
    
        with open(path, "r") as file:
            data = json.load(file)

            name = input("Please enter the name to delete: ")

            for i in data:
                if i["name"].lower() == name.lower():
                    data.remove(i)
                else:
                    with open("loggs/error.log","a") as file:
                        file.write(f"[str{datetime.datetime.now()}] - [ERROR] - ONLY ALPHA VALUE\n")  
                        print("invalid name")  

                with open(path, "w") as file:
                
                    json.dump(data, file, indent=4)

                    print("Contact deleted successfully!")
                    return
            else:
                print("data is not found ")                                    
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
# obj=Menu()
# obj.menu()                



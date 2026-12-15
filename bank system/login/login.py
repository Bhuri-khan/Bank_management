import json
path=r"C:\Users\hp\Bank_management\bank system\database\admin.json"
class Login:
    def login(self):
        try:
            with open(path,"r") as file:
                data=json.load(file)
            while True:
                email=input("enter your email : ")
                for i in data:
                    if i["email"]==email:
                        break
                else:
                    print("incorrect email")
                    continue
                break
            while True:
                password=input("enter your passowrd : ")
                for i in data:
                    if i["password"]==password:
                        break
                else:
                    print("invalid password")
                    continue
                print("login successfully")
                break
            
        except Exception as e:
            print("error : ",e)
ob=Login()
ob.login()
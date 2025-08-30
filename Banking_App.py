#To - Do List 
#   Class - Banking_Class 
#   Object 
#   Create Account - Saving , Current , Salary 
#   Cash Deposit   - 
#   Cash Withdrawl - 
#   Loan : Calc SI , Calc EMI ,  
#   FD   : Calc SI , Calc Projected Amt 
#   Display Information 
#   Close A/c 
    
    # {
    #   Acc_No : {
    #         Accound_Holder_Name : Val,
    #         Branch_Name : Val ,
    #         IFSC_Code : Val , 
    #         Account_Type : Val (Saving / Current ),
    #         Account_Balance : Val        
    #         }
            
    # }
    
import random

class Bank:
    Bank_Name = "MJ Co Op. Bank Ltd"
    ROI = 9
    Bank_Capital = 10000000
    
    global Acc_No_set
    Acc_No_set = set()
    
    global Cust_Data
    Cust_Data = dict()
    
    global branch_dict
    
    branch_dict = {
        1012001 : "Katraj",
        2021001 : "Dhayari",
        3038008 : "Karve Nagar",
        4045005 : "Chandani Chowk",
        5057007 : "Koregaon Park"
    }
    
    def __init__(self):
        print("----------- WELCOME -----------")
        print(f"------ {self.Bank_Name} ------")
        
        
    
    def Generate_Account_Number(self):
        return random.randint(1000000,9999999)
        
    def Create_Account(self):
        print("---------- ACCOUNT CREATION PORTAL ----------")
        print()
        Account_No = self.Generate_Account_Number()  
        if Account_No in Acc_No_set:
            Account_No = self.Generate_Account_Number()
        else:
            print("Your Generated Account No is :",Account_No)
            Acc_No_set.add(Account_No)
            
        individual_Cust_Dict = dict()
        print()  
        Cust_Name = input("Enter Customer Name :")
        print() 
        Cust_Acc_Choice = int(input("""Choose Account Type :   
        Enter 1 - Savings Account 
        Enter 2 - Current Account 
        Enter Your Preferred Account Type : """))
        print() 
        if Cust_Acc_Choice == 1 :
            Cust_Acc_Type = "Savings"
        elif Cust_Acc_Choice == 2 :
            Cust_Acc_Type = "Current"
        else:
            print("You have Entered Wrong Input Hence By Default Saving Account Type is Selected")
            Cust_Acc_Type = "Savings"
        
        branch_input = int(input(""" Choose Your Nearest Branch :
        Enter 1 - Katraj
        Enter 2 - Dhayari
        Enter 3 - Karve Nagar
        Enter 4 - Chandani Chowk
        Enter 5 - Koregaon Park
        Enter Your Preferred Branch : """))
        print() 
        if branch_input == 1 :
            IFSC_code = 1012001
            branch = "Katraj"
        elif branch_input == 2 :
            IFSC_code = 2021001
            branch = "Dhayari"
        elif branch_input == 3 :
            IFSC_code = 3038008
            branch = "Karve Nagar"
        elif branch_input == 4 :
            IFSC_code = 4045005
            branch = "Chandani Chowk"
        elif branch_input == 5 :
            IFSC_code = 5057007
            branch = "Koregaon Park"
        else:
            print("Unfortunately ! , You have Selected Wrong Input Hence Head Branch Koregaon Park is selected")
            IFSC_code = 5057007
            branch = "Koregaon Park"
            
        Account_Balance = 0
        
        individual_Cust_Dict["Account_Holder_Name"] = Cust_Name
        individual_Cust_Dict["Account_Type"] = Cust_Acc_Type
        individual_Cust_Dict["Branch"] = branch
        individual_Cust_Dict["IFSC_CODE"] = IFSC_code
        individual_Cust_Dict["Account_Balance"] = Account_Balance
        
        Cust_Data[Account_No] = individual_Cust_Dict
        print() 
        
        
    
    def Deposit_Amount(self):
        print("---------- ACCOUNT AMOUNT WITHDRAWL PORTAL ----------")
        print()
        Account_No =  int(input("Enter Your Account No : "))
        
        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!") 
            
        else:
            Current_Cust_data = Cust_Data.get(Account_No)
            Depo_amt = int(input("Enter The Amount You wish to Deposit : "))
            
            Current_Cust_data.update({"Account_Balance":Depo_amt})
            print(f"Amount {Depo_amt} is Successfully Deposited into Account {Account_No} !!!")
            
    
    def Withdraw_Amount(self):
        print("---------- ACCOUNT AMOUNT WITHDRAWL PORTAL ----------")
        print()
        
        Account_No =  int(input("Enter Your Account No : "))
        
        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!") 

        else:
            Current_Cust_data = Cust_Data.get(Account_No) 
            print()
            print("Your Current Account Balace is : ",Current_Cust_data["Account_Balance"])
            print()
            Withdraw_amt = int(input("Enter The Amount You wish to Withdraw : "))
            if Withdraw_amt > Current_Cust_data["Account_Balance"]:
                print("    INSUFFICIENT BALANCE !!!")
                print("    PLEASE TRY AGAIN !!!")
            else:
                Current_Cust_data.update({"Account_Balance":Current_Cust_data["Account_Balance"] - Withdraw_amt})
                print(f"Amount {Withdraw_amt} is Successfully Withdrawn from Account {Account_No} !!!")
                print()
                print("Your Current Account Balace is : ",Current_Cust_data["Account_Balance"])
                
            
            
    
    def Calculate_SI(self,principle , Tenure):
        SI = 0 
        # SI = (principle * Self.Roi * Time in years ) / 100
        SI = int(principle * self.ROI * Tenure) / 100 
        
        return SI
    
    def Calculate_EMI(self):
        print("---------- LOAN DEPARTMENT ----------")
        print()
        principle = int(input("Enter the Loan Amount : "))
        if principle > self.Bank_Capital :
            print("Requested Amount Exceeds Bank Funds !!!")
        else:    
            Tenure = int(input("Enter Tenure of the Loan in Years : "))
            
            Simple_Intrest = self.Calculate_SI(principle , Tenure)
            
            TotalAmt = principle + Simple_Intrest
            
            Emi = round(TotalAmt/(12*Tenure) , 2)
            
            print("EMI for Loan Amount will be : ", Emi)
        
    def Display_All_Account_Info(self):
        print("---------- ALL ACCOUNT DATABASE ----------")
        print()
        print("------------------------------")
        print()
        for Account_No in Cust_Data:
            Customer_Info = Cust_Data.get(Account_No)
                
            print(f"The Account No : ",Account_No)
            for key in Customer_Info:
                print(f"The {key} : {Customer_Info[key]}")
            print()
            print("------------------------------")
            print()
    
    def Display_Account_Info(self):
        print("---------- SEARCH ACCOUNT SECTION ----------")
        print()
        Account_No =  int(input("Enter Your Account No : "))
        
        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!") 
        else:
            Customer_Info = Cust_Data.get(Account_No)
            
            print(f"The Account No : ",Account_No)
            for i in Customer_Info:
                print(f"The {i} : {Customer_Info[i]}")
           
    
    def Calculate_Projected_FD_Amount(self):
        print("---------- FIXED DEPOSIT DEPARTMENT ----------")
        print()
        principle = int(input("Enter the Fixed Deposit Amount : "))
        
        Tenure = int(input("Enter Tenure of the Loan in Years : "))
            
        Simple_Intrest = self.Calculate_SI(principle , Tenure)
            
        TotalAmt = principle + Simple_Intrest
        
        print(f"The Amount You will receive after {Tenure} is {TotalAmt}")

    def Delete_Account(self):
        print("---------- ACCOUNT DELETION DEPARTMENT ----------")
        Account_No =  int(input("Enter Your Account No : "))
        
        if Account_No not in Acc_No_set:
            print("Entered The Wrong Account Number , Please Try Again !!!") 
        else:
            delete_choice = input("Do you really Wish to Delete Account (Y/N) : ")
            if delete_choice == "Y" or delete_choice == "y":
                
                del Cust_Data[Account_No]
                print(f"Account {Account_No} Process Completed Successfully !!!")
                print(f"Account {Account_No} is Deleted Successfully !!!")
            else:
                print("Account Deletion Process Aborted !!!")
            


def main():
    obj = Bank()
    
    print("Please Choose One of the Following Options : ")
    print("     1. Add A Account.")
    print("     2. Deposit Amount into Account.")
    print("     3. Withdraw Amount from Account.")
    print("     4. Calculate Loan EMI.   ")
    print("     5. Calculate Fixed Deposit Amount. ")
    print("     6. Display All Account.  ")
    print("     7. Display Particular Account.  ")
    print("     8. Delete Account.  ")
    print("     9. Exit ")
        
    while True:
        print()
        option=int(input("Enter your choice : "))
        
        if option == 1 :
            print()
            obj.Create_Account()
            
        elif option == 2 :
            print()
            obj.Deposit_Amount()
            
        elif option == 3 :
            print()
            obj.Withdraw_Amount()
                
        elif option == 4 :
            print()
            obj.Calculate_EMI()
            
        elif option == 5 :
            print()
            obj.Calculate_Projected_FD_Amount()
            
        elif option == 6 :
            print()
            obj.Display_All_Account_Info()
            
        elif option == 7 :
            print()
            obj.Display_Account_Info()
            
        elif option == 8 :
            print()
            obj.Delete_Account()
            
        elif option == 9 :
            del obj
            print()
            print(f"Thank you ! for Using MJ Co Op. Bank Ltd Applicaton , GoodBye 🙌 ")
            break
        
        else:             
            print("---------- Invalid Input ----------")
            print("Please Choose One of the Following Options : ")
            print("     1. Add A Account.")
            print("     2. Deposit Amount into Account.")
            print("     3. Withdraw Amount from Account.")
            print("     4. Calculate Loan EMI.   ")
            print("     5. Calculate Fixed Deposit Amount. ")
            print("     6. Display All Account.  ")
            print("     7. Display Particular Account.  ")
            print("     8. Delete Account.  ")
            print("     9. Exit ")
   
if __name__ == "__main__":
    main()
def main():
    try :
        No1 =  int(input("Enter a Number : "))
        No2 =  int(input("Enter a Number : "))
        
        Ans = No1 / No2 
        
        print(Ans)
    except ZeroDivisionError as e :
        print("Inside Division By Zero Error")
        print(e)
    except ValueError as e:
        print("Inside Value Error")
        print(e)
    except Exception as e :
        print("Inside as Exception : " )
        print(e)
    finally :
        print("Inside Finally Block")
            
if __name__ == "__main__":
    main()
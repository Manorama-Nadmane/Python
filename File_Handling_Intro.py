#File Handling

#File Handling refers to a process of operations performed on file
# such as Creating , Opening , Reading Writing and closing using
# Programming Interface 

# Permission Required for files
# Read 
# Write
# Execute

# open function 

# Modes : read  - "r"
#       : read binary  - "rb"
#       : read write - "r+" 
#       : read binary write - "rb+"
#       : write - "w"
#       : write binary - "wb"
#       : write read mode - "w+"
#       : append - "a"

# close function

def main():

    file = open("abc.txt","r")
    content = file.read()
    print(content)
    print("-----------------------")
    
    with open("abc.txt","r") as f :
        print(f.readlines())
        
    
    f.close()
    file.close()
    
    


if __name__ == "__main__":
    main()
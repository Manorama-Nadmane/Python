### Logical Operators ###
#"and" - Both or All conditions are True then it returns True
#"or" - one of the  condition is True then it returns True
#"and" - True returns False and False returns True

### GRADES ###
#A Grade - 80 to 100
#B Grade - 60 to 80
#C Grade - 40 to 60
#D Grade - 35 to 40
#F Grade - below 35
#Invalid Marks - Above 100 and Below 0

Marks =36

if Marks < 0 or Marks > 100 :
    print(" Invalid Marks")
elif Marks < 100 and Marks >= 80 :   
    print("A Grade") 
elif Marks < 80 and Marks >= 60 :   
    print("B Grade") 
elif Marks < 60 and Marks >= 40 :   
    print("C Grade") 
elif Marks > 35 and Marks <= 40 :   
    print("D Grade")   
else :   
    print("F Grade")               

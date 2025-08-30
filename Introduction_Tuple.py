# | Data Structure | SEQUENTIAL | INDEXED | MUTABLE | DUPLICATES ALLOWED | HETEROGENOUS |
# | -------------- | ---------- | ------- | ------- | ------------------ | ------------ |
# | LIST       	   | YES        | YES     | YES     | YES                | YES          |
# | SET        	   | NO         | NO      | YES     | NO                 | YES          |
# | TUPLE      	   | YES        | YES     | NO      | YES                | YES          |
# | DICTIONARY     | NO         | YES     | YES     |  NO (keys)         | YES (values) |
# |                |            |         |         |   YES (Values)     | NO (keys)    |



tup =  (1,2,3,4,5) 

print("IS DATA TUPLE SEQUENCIAL ", tup)
print("----------------")
print("ITERATING TUPLE USING FOR : ")
print("----------------")
for i in tup :
    print(i,end="             | ")
    print()
    print("----------------")
    
print("IS DATA SET INDEXED ", tup[2])
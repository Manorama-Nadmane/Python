# | Data Structure | SEQUENTIAL | INDEXED | MUTABLE | DUPLICATES ALLOWED | HETEROGENOUS |
# | -------------- | ---------- | ------- | ------- | ------------------ | ------------ |
# | LIST       	   | YES        | YES     | YES     | YES                | YES          |
# | SET        	   | NO         | NO      | YES     | NO                 | YES          |
# | TUPLE      	   | YES        | YES     | NO      | YES                | YES          |
# | DICTIONARY     | NO         | YES     | YES     |  NO (keys)         | YES (values) |
# |                |            |         |         |   YES (Values)     | NO (keys)    |



sit = {123,34,56,7,8,8}

print("IS DATA SET SEQUENCIAL ", sit)
print("----------------")
print("ITERATING SET USING FOR : ")
print("----------------")
for i in sit :
    print(i,end="             | ")
    print()
    print("----------------")


    
# print("IS DATA SET INDEXED ", sit[2])

sit.add(100)
print("IS DATA SET SEQUENCIAL ", sit)
sit.pop()
print("IS DATA SET SEQUENCIAL ", sit)
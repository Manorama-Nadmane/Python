# NormalList :  [1 to 100]

NormalList = []
for i in range(1,101):
    NormalList.append(i)
    
print(NormalList)
    
List_Comp =  [ i for i in range(1,101) ]

print("List Comprehension :: ",List_Comp)

NormalList = []
for i in range(1,101):
    if i % 2 == 0:
        NormalList.append(i)
    
print(NormalList)

List_Comp =  [ i for i in range(1,101) if i % 2 == 0 ]

print("List Comprehension :: ",List_Comp)
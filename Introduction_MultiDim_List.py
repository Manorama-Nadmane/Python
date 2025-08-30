MainLis = []       
InnerList1 = [] 
InnerList2 = [] 
InnerList3 = [] 

for i in range(0,9):
    if i < 3 :
        x =  int(input("Enter a number to append in a list : "))
        InnerList1.append(x)
    if i >= 3 and i < 6:
        x =  int(input("Enter a number to append in a list : "))
        InnerList2.append(x)
    if i >= 6 :
        x =  int(input("Enter a number to append in a list : "))
        InnerList3.append(x)
        
MainLis.append(InnerList1)
MainLis.append(InnerList2)
MainLis.append(InnerList3)
        
print("Original List",MainLis)
for i in MainLis:
    for j in range(0,len(i)):
        print("Current Value : ",i[j])
        print("Updated Value : ",i[j]*2)
        print("----------------------")
        print()
        i[j] = i[j]*2

print("Updated List",MainLis)
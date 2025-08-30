yadi = [1,"A",3.14 , True ]

print(yadi)

for i in yadi :
    print(i)
    print(type(i))


alis = []

print("Alis : ",alis)

#Add element in a list :
# append

alis.append("A")
alis.append("B")
alis.append("C")
alis.append("D")
alis.append("E")
alis.append("D")

print("Alis : ",alis)

#Delete element from list 
#Remove - delete first element found

alis.remove("D")

print("Alis : ",alis)

#Pop - deletes element from given index

alis.pop(3)

print("Alis : ",alis)

#Update Element 

alis[3] = "d"

print("Alis : ",alis)
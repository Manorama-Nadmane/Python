programming =  {"C": "Dennis Ritchie",
                "Java":"James Gosling" ,
                "Python":"Guido Van Rossum",
                "C++": "Benjamin Stroupstrup",
                "C":"Kenth Thompson"
                }

print("PROGRAMMING DICTIONARY : ",programming)

cricket = {
    "RCB" : "Virat Kohli", 
    "MI" : "Rohit Sharma", 
    "CSK" : "M S DHONI", 
    "RR" : "Sanju Samson", 
    "PBKS" : "Shreyas Iyyer", 
    "KKR" : "Ajinkya Rahane",
    "LSG" : "Rishab Pant", 
    "RPS" : "Steve Smith"
}

# print("CRICKET DICTIONARY : ",cricket)

print("CRICKET TEAM PLAYER",cricket["RCB"])

print("SORTED DICTIONARY ", sorted(cricket))

for i in cricket.keys():
    print("KEY ", i ,"VALUE", cricket[i])
    
for i in cricket.values():
    print("KEY ", i )#,"VALUE", cricket[i])

#Add into Dict :
cricket["ABC"] = "DEF"
print("CRICKET TEAM PLAYER",cricket["ABC"])
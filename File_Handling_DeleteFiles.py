import os 

os.remove("demofile.txt")

if os.path.exists("abc.txt"):
    os.remove("abc.txt")
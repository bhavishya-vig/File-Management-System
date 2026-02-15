
from pathlib import Path       # importing Path library
import os                      # importing os

def readfileandfolder():
    path = Path(".")                 # empty string means in current directory
    items = list(path.rglob("*"))   # recursive globe -> in current directory show all the file and folder
    for i , items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:

        readfileandfolder()
        name = input("enter your file name :")
        p = Path(name)

        if not p.exists():

            with open(p , "w") as fs:
                data = input("what you want to write in this file ?")
                fs.write(data)
            print("file created !")

        else:
            print("file already exist !")
    except Exception as err:
        print(f"error occured as {err}")

def readfile():
    try:

        readfileandfolder()
        name = input("which file you want to read?")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p , "r") as fs:
                data = fs.read()
                print(data)
            print("file readed successfully !")
        else:
            print("file does not exist !")
    except Exception as err:
        print(f" an error occured called{err}")

def updatefile():
    try:

        readfileandfolder()
        name = input("which file you want to update ?")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing name of file")
            print("press 2 for overwriting data of file")
            print("press 3 for appending content of file")

        res = int(input("tell your response - 1 ,2 or 3 ?"))
        if res ==1:
            name2 = input("tell your new file name :")
            p2 = Path(name2)
            p.rename(p2)
        
        if res ==2:
            with open(p , "w") as fs:
                data = input("tell what you want to overwrite :")
                fs.write(data)
        
        if res ==3:
            with open(p , "a") as fs:
                data = input("tell what you want to append :")
                fs.write(" "+ data)
    except Exception as err:
        print(f"error occured as {err}")
    
def deletefile():
    readfileandfolder()
    name = input("which file you want to delete ?")
    p = Path(name)
    if p.exists() and p.is_file():
        os.remove(p)
        print("file removed !")
    else:
        print("no such file exist !")

   
print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

check = int(input("enter your number :"))

if check == 1:
    createfile()
if check == 2:
    readfile()
if check ==3:
    updatefile()
if check ==4:
    deletefile()
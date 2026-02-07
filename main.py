from pathlib import Path
import os

def readFileandFolder():
    path =Path('')

    items=list(path.rglob('*'))

    for i,  item in  enumerate(items):
        print(f"{i+1},{items}")
        


    

def createfile():
    try:
        readFileandFolder()
        name = input("enter your file name :")
        p =Path(name)
        if not p.exists():
            with open(p,"w")as fs:
                data = input("what you want to do ")
                fs.write(data)
            print("file created successfully")

        else:
            print("this file is already exist ")    

    except  Exception as err:
        print(f"error  as {err}")

def readfile():
    try:
        name =input("which file you want to read ")
        p=Path(name)
        if p.exists() and p.is_file():
            with open(p,"r")as fs:
                data=fs.read()
                print(data )
            print("file readed successfully ")
        else:
            print("file not exist ")
    except Exception as err:
        print(f"an error occured as {err }")  


def updatefile():
    try:    

        name=  input("tell me what you want to update ")
        p = Path(name)
        if p.exists()and p.is_file():
            print("press 1 for change name  ")
            print("press 2 for overriding ")
            print("press 3 for append")

        res= input("enter your response ")  
        if res ==1:
            name2=input("tell me new name ")
            p2 = Path(name2)
            p.rename(p2)
        if res ==2 :
            with open(p,'w')as fs:
                data = input("what you want to override ")
                fs.write(data ) 
        if res ==2 :
            with open(p,'w')as fs:
                data = input("what you want to override ")
                fs.write(data )    
        if res ==2 :
            with open(p,'a')as fs:
                data = input("what you want to append ")
                fs.write("",data )

    except Exception as err:
        print(f"an error occures as {err}") 

def deletefile():
    try:

        name=input("tell me whuch file you want to delete")
        p=Path(name)
        if p.exists()and p.is_file():
            os.remove(p)
            print("file removed successfully")
        else:
            print("no such file exist") 

    except Exception as err:
        print(f"an error occured as {err}")            

           





print("1 . is to create a file")
print("2 . is to read a file")
print("3 . is to update a file")
print("4 . is to delete  a file")

check = int(input("please tell your response "))

if check ==1:
    createfile()
if check ==2:
    readfile()    
if check ==3:
    updatefile()    
if check ==4:
    deletefile()    
#NameError: 
a=12
b=23

try:
    print(a)
    print(b)
    print(c)
except:
    print("Variable does not exist")

#Bad Geometry: width or height not given
from tkinter import *
root = Tk()
root.title("Bad Geometry")


try:
    root.geometry("200")
except:
    print("Bad geometry")
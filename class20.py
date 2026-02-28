#data type error
from tkinter import *
from tkinter import messagebox as tkmb
root=Tk()
root.title("Addition")
root.geometry("600x400")

input_box=Entry(root)
input_box.pack()

def addition():
    number=5
    get_input=input_box.get()
    try:
        print(number+get_input)
    except(TypeError):
        tkmb.showinfo("Error", "Cannot add two different date types: integer and string")

button=Button(root, text="Addition", command=addition)
button.pack()

root.mainloop()

#index error
mylist = [10,11,12,13]

print(mylist[2])

try:
    print(mylist[7])
except IndexError:
    print("Index is out of range")

ansh = {'name': 'Ansh', 'age': 13, 'job': 'school'}
print(ansh['age'])

#both errors
root=Tk()
root.title("Both Errors")
root.geometry("600x400")
try:
    print(ansh['sport'])

except KeyError:
    print("Key error, key does not exist")

list = [1,2,3,4,5,6,7,8,9,0]
dict = {'sport': 'tennis', 'subject': 'coding'}

try:
    print(list[16])
    print(dict["name"])
except IndexError:
    print("Index does not exist in list")
except KeyError:
    print("Key does not exist in dictionary")
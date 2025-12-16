 #importing nessary libraries
from tkinter import *
from datetime import date

#creating window
root = Tk()
root.geometry("400x400")
root.title("Age Calculator App")

#create a frame to organize elements better
frame = Frame(root, bg="lightblue", width=400, height=250)
frame.pack()
#widget and labels
lbl1= Label(frame, text="Enter your birth year : 👉🏻", bg="lightblue", fg="black", width=20) 
lbl2= Label(frame, text="Enter your birth month 👉🏻: ",bg="lightblue", fg="black", width=20)
lbl3= Label(frame, text="Enter your birth day : 👉🏻",bg="lightblue", fg="black", width=20)

#using entry widgets to take input from user 
year_entry = Entry(frame)
month_entry = Entry(frame)
day_entry = Entry(frame)

#functin to calculate age
def calculate_age():
    birth_year = int(year_entry.get())
    present_year = date.today().year
    age = present_year - birth_year
    textbox.delete(1.0, END)
    textbox.insert(END, "Your age is : "+ str(age)+"years....📌")

#textbox to display age
textbox = Text(bg="#f0f0f0", fg="black", height=3, width=25)

#add button when pressed will calculate age
btn = Button(frame,text="Calculate Age 💎", command=calculate_age, bg="red")

#arrange all widgets
frame.place(x=0, y=0)
lbl1.place(x=20, y=20)
year_entry.place(x=200, y=20)
lbl2.place(x=20, y=80)
month_entry.place(x=200, y=80)
lbl3.place(x=20, y=140)
day_entry.place(x=200, y=140)
btn.place(x=140, y=200)
textbox.place(x=80, y=280)

root.mainloop()

#Hi! mam that's my project on age calculator app using tkinter in python. Please ckeck it and let me know if any changes are required, and sorry for late submission actually that was alittle bit coplex took me 1 hour to make it,and to be honest on the (1.0, END)part i took help of gemini but this part only🫣.Thanks for your time.😇
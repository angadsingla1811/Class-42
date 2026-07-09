#Denomination Caluculator app
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

#Setting up Main Window
window = Tk()
window.title("Denomination Calculator App")
window.configure(bg='yellow')
window.geometry("650x400")

#Uploading Image
upload = Image.open("images.jpg")
upload = upload.resize((300,300))
img = ImageTk.PhotoImage(upload)
lbl = Label(window,image=img,bg='yellow')
lbl.place(x=180, y=20)

lbl1 = Label(window, text="Welcome to the best Denomination Calculator App in the world!!!", bg= 'yellow')
lbl1.place(relx=0.5, y= 340, anchor=CENTER)

#Function to display message box
def msg():
    msgbox = messagebox.showinfo("Alert", "Are you sure you want to proceed with the Denomination Calculator App!")
    if msgbox == "ok":
        topwin()

button = Button(window, text="Let's Get Started!", command = msg, bg='light green')
button.place(x = 260, y = 360)

#Function for opening a new window
def topwin():
    toplvl = Toplevel()
    toplvl.title("Denomination Calculator App")
    toplvl.configure(bg='orange')
    toplvl.geometry("600x350+50+50")
    label = Label(toplvl, text="Enter Total Amount:", bg = 'orange')
    txtbox1 = Entry(toplvl)
    label2 = Label(toplvl, text="Below are the notes for each denomination.", bg = 'orange')
    l1 = Label(toplvl, text="100", bg = 'orange')
    l2 = Label(toplvl, text="10", bg = 'orange')
    l3 = Label(toplvl, text="5", bg = 'orange')
    txtbox2 = Entry(toplvl)
    txtbox3 = Entry(toplvl)
    txtbox4 = Entry(toplvl)
    def calculator():
        try:
            global amount
            amount = int(txtbox1.get())
            Note100 = amount // 100
            amount %= 100
            Note10 = amount // 10
            amount %= 10
            Note5 = amount // 5
            txtbox2.delete(0, END)
            txtbox3.delete(0, END)
            txtbox4.delete(0, END)
            txtbox2.insert(END, str(Note100))
            txtbox3.insert(END, str(Note10))
            txtbox4.insert(END, str(Note5))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
        
    button2 = Button(toplvl, text="Calculate", command=calculator, bg = 'light green')
    label.place(x = 230, y = 50)
    txtbox1.place(x=200, y=80)
    button2.place(x=240,y=120)
    label2.place(x=140, y= 170)
    l1.place(x=180, y=200)
    l2.place(x=180, y=230 )
    l3.place(x=180, y=260 )
    txtbox2.place(x=270, y=200 )
    txtbox3.place(x=270, y=230 )
    txtbox4.place(x=270, y=260)
    toplvl.mainloop()

window.mainloop()
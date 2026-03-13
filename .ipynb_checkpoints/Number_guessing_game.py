from tkinter import *
def disp():
    entr =entry0.get()
    label.text = entr


window = Tk()
label = Label(window, text="Hello World")
entry0 = Entry(window)
button1 = Button(window, text="Click me")
window.geometry("500x500")
window.title("Hello New App")
window.mainloop()
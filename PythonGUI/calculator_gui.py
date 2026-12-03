from tkinter import *

# Event handlers
def add ():
    lbl_get_result.config(text = str(int(enty_num1.get()) + int(enty_num2.get())))
def sub():
    lbl_get_result.config(text = str(int(enty_num1.get()) - int(enty_num2.get())))
def multiply():
    lbl_get_result.config(text = str(int(enty_num1.get()) * int(enty_num2.get())))
def divide():
    if int(enty_num2.get()) == 0:
        lbl_get_result.config(text = 'Division by zero')
    else: 
        lbl_get_result.config(text = str(int(enty_num1.get()) / int(enty_num2.get())))
def form_close():
    exit()

# Create the window
win = Tk() 
#win.geometry(400, 400) # set the windwo size
win.title('Calculator')
###-----------------------------------------------------------
# Data entry frame
frme_data_entry = Frame(win, highlightbackground='red', highlightthickness=2)
# Create two labels and associate them to the frame frme_info
lbl_num1 = Label(frme_data_entry, text = 'Number 1:') 
lbl_num2 = Label(frme_data_entry, text = 'Number 2:') 
# Create two entries and associate them to the frame, frme_info
enty_num1 = Entry(frme_data_entry)
enty_num2 = Entry(frme_data_entry)
# Layout the widgets in the frame
lbl_num1.grid(row=0, column=0)
lbl_num2.grid(row=1, column=0)
enty_num1.grid(row=0, column=1)
enty_num2.grid(row=1, column=1)
### ----------------------------------------------------------

# Button frame
frme_buttons = Frame(win, highlightbackground="blue", highlightthickness=2)
#Create buttons
btn_add = Button(frme_buttons, text = 'Add', command=add)
btn_sub = Button(frme_buttons, text = 'Sub', command=sub)
btn_multiply = Button(frme_buttons, text = 'Multiply', command=multiply)
btn_divide = Button(frme_buttons, text = 'Divide', command=divide)
# Layout the buttons in the frame
btn_add.grid(row=0, column=0)
btn_sub.grid(row=1, column=0)
btn_multiply.grid(row=2, column=0)
btn_divide.grid(row=3, column=0)
###---------------------------------------------------------------------
# Radiobutton frame
frme_rbuttons = Frame(win, highlightbackground="yellow", highlightthickness=2)
selection = IntVar()
rbtn_add = Radiobutton(frme_rbuttons, text = 'Add', variable=selection, value = 1, command=add)
rbtn_sub = Radiobutton(frme_rbuttons, text = 'Sub', variable=selection, value = 2, command=sub)
rbtn_multiply = Radiobutton(frme_rbuttons, text = 'Multiply', variable=selection, value = 3, command=multiply)
rbtn_divide = Radiobutton(frme_rbuttons, text = 'Divide', variable=selection, value = 4, command=divide)
# Pack the radio buttons and align them towards west (anchor=W)
rbtn_add.pack(anchor=W)
rbtn_sub.pack(anchor=W)
rbtn_multiply.pack(anchor=W)
rbtn_divide.pack(anchor=W)

# rbtn_add.grid(row=0, column=0)
# rbtn_sub.grid(row=1, column=0)
# rbtn_multiply.grid(row=2, column=0)
# rbtn_divide.grid(row=3, column=0)

###---------------------------------------------------------------------
# Result frame
frme_result = Frame(win, highlightbackground="blue", highlightthickness=2)
lbl_result = Label(frme_result, text = 'Result')
lbl_get_result = Label(frme_result, text = '')
# Layout the widgets in the frame
lbl_result.grid(row=0, columnspan=2)
lbl_get_result.grid(row=1, columnspan=2)
### -------------------------------------------------------------------

# Exit frame
frme_exit = Frame(win)
btn_exit = Button(frme_exit, text='Exit', command=form_close)
btn_exit.grid(row=0, column=0)

# Layout all frames in the window
frme_data_entry.grid(row=0, column=0)
frme_result.grid(row=1, column=0)
frme_buttons.grid(row=0, column=1)
frme_rbuttons.grid(row=0, column=2)
frme_exit.grid(row=1, column=1)

win.mainloop() # will load the window


# Tk geometry manager handles the position and placement of widgets
# Geometrty managers:
# pack: Define the edge of parent to pack widget master
# grid: Devides the master area into 2-d table (row - column)
# place: Define relative or absolute x/y coordinate in master for an widget

from tkinter import *

def evnt_close():
    exit()

def show_data():
    info = enty_name.get() + ', ' + enty_id.get()
    lbl_display_info.config(text=info)


win = Tk() 
#win.geometry(400, 400) # set the windwo size
win.title('Frame Demo')

#### The first frame
# create a frame, frme_info
#frme_info = Frame(win, width = 100, height = 200, border = 1)
frme_info = Frame(win, highlightbackground="blue", highlightthickness=2)
# Create two labels and associate them to the frame frme_info
lbl_name = Label(frme_info, text = 'Name:') 
lbl_id = Label(frme_info, text = 'Id:') 
# Create two entries and associate them to the frame, frme_info
enty_name = Entry(frme_info)
enty_id = Entry(frme_info)
# Create a button and associate it to the frame, frme_info
btn_submit = Button(frme_info, text = 'Submit', command=show_data)

# place the widgets in frme_info
lbl_name.grid(row=0, column=0)
lbl_id.grid(row=1, column=0)
enty_name.grid(row=0, column=1)
enty_id.grid(row=1, column=1)
btn_submit.grid(row=2, columnspan=2)

### The second frame
frme_display = Frame(win, highlightbackground="yellow", highlightthickness=2)
lbl_display_info = Label(frme_display, text = 'Hello') 
lbl_blank = Label(frme_display, text = '') 
# Create a button and associate it to the frame, frme_info
btn_close = Button(frme_display, text = 'Close', command=evnt_close)
# place the widgets in frme_display
lbl_display_info.grid(row=0, column=0)
lbl_blank.grid(row=1, column=0)
btn_close.grid(row=2, column=0)

# Place both frames in the window
frme_info.grid(row=0, column =0)
frme_display.grid(row=0, column=1)

win.mainloop() # will load the window

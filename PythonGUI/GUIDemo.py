import tkinter as tk

class MyGUI:
    def __init__(self) -> None:
        #create the main window widget
        self.main_window = tk.Tk()
        # add a label
        self.lbl_greeting = tk.Label(text="Hello from\n Python", foreground='white', background='black', width=10, height=2)
        #self.lbl_greeting = tk.Label(text="Hello from\n Python")
        # add another label
        self.lbl_sheridan = tk.Label(text="Sheridan", borderwidth=4, relief='solid')
        #self.lbl_sheridan = tk.Label(text="Sheridan")
        # align lbl_greeting to left
        self.lbl_greeting.pack(side='left', padx= 10, pady = 10)
        # aling lbl_sheridan to left (after the previus label)
        #self.lbl_sheridan.pack(side='left', ipady = 10)
        self.lbl_sheridan.pack(padx= 10, pady = 10)

        #display a title to the window
        self.main_window.title('My Window')

        # Enter the tkinker main loop.
        self.main_window.mainloop()


# Create an instance of MyGUI
if __name__ == '__main__':
    my_gui = MyGUI()

    #window = tk.Tk() # will create an empty window
    #window.mainloop() # will load the window

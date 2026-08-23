# Craete a text editor 
# Import tkinter for the creating GUI applications
import tkinter as tk

# Import submodule filedialog for open/save dialogs and submodule messagebox for popups
from tkinter import filedialog ,messagebox

#=============== MAIN WINDOW ====================
 
# Create main application window
root = tk.Tk()

# Set window title
root.title("Sakshi Text editor")

# Set window size
root.geometry("300x300")

#================ TEXT EDITOR AREA =================

# Create text editor area
text = tk.Text( 
    root,           # Parent window 
    wrap = tk.WORD, # Wrap text by words(not characters)
    font=("Helvetica",12)  # Font style and size 
)


# Make a text area fill the entire window
text.pack(expand = True,fill=tk.BOTH)

#==================== FILE FUNCTION ======================

# FUNCTION 1. To create a new file (clear all text)
def new_file():
    # DELETE all text from the text box (from start to end)
    text.delete(1.0,tk.END)

#FUNCTION 2.for open a new file
def open_file():
    #open a file dialogue box

    file_path = filedialog.askopenfilename(
        #only open .txt file no other extation allow
      defaultextension =".txt", 
      filetypes=[("Text Files","*.txt")]
    )

    if file_path:
        # open selected file
        with open(file_path,"r") as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END,file.read())

# function 3.SAVE the file
def save_file():
    #save file dialog box open
    file_path=filedialog.asksaveasfilename(
        defaultextension = ".txt",
        filetypes=[("Text Files","*.txt")]
    )

    if file_path:
        with open(file_path,"w")as file:
            file.write(text.get(1.0,tk.END))



    messagebox.showinfo("Info","File saved successfully")

# function 4.CUT
def cut():
    text.event_generate("<<Cut>>")

#function 5.copy
def copy():
    text.event_generate("<<Copy>>")

#function 6.pest
def paste():
    text.event_generate("<<Paste>>")

# ============= MENU BAR ============

# Create menu bar
menu = tk.Menu(root)

# Attach menu bar to the window
root.config(menu=menu)

# Create File menu  DROPDOWN under FILE which has options like New,Open,Save,EXIT 
file_menu = tk.Menu(menu)

# Create Edit menu DROPDOWN under EDIT which has options like cut,copy,pest
edit_menu = tk.Menu(menu,tearoff=0)

# Add File menu to the menu bar
menu.add_cascade(label="File",menu = file_menu)

# Add New option to File menu
file_menu.add_command(label= "New",command = new_file)

# Add Open option to File menu
file_menu.add_command(label = "Open",command = open_file)

# Add Save option to File menu
file_menu.add_command(label = "Save",command=save_file)

# Add a separator line in menu
file_menu.add_separator()

# Add Exit option to close the application
file_menu.add_command(label = "Exit",command=root.quit)

# Add Edit menu to the menu bar
menu.add_cascade(label="Edit",menu=edit_menu)

# Add cut option to Edit menu
edit_menu.add_command(label="Cut",command=cut)

# Add copy option to Edit menu
edit_menu.add_command(label="Copy",command=copy)

# Add paste option to Edit menu
edit_menu.add_command(label="Paste",command=paste)

#=================== RUN APPLICATION =======================
# Run the application continuously
# Starts and keeps the window open
root.mainloop()








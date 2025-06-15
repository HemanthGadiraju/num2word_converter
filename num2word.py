
# Import the num2words library for converting numbers to words
import num2words as n2w

# Import everything from the tkinter module (used to build GUI)
from tkinter import *

# Function that will be called when the "calculate" button is clicked
def num_to_words():
    # Get the number entered by the user, convert it to float
    given_num = float(num.get())
    
    # Convert the number into words using num2words
    num_in_word = n2w.num2words(given_num)
    
    # Show the result in the display label (with the first letter capitalized)
    display.config(text=str(num_in_word).capitalize())

# Create the main window
root = Tk()
root.title("Numbers to Words")       # Set the window title
root.geometry("650x400")             # Set the window size

# StringVar to store the user input from Entry widget
num = StringVar()

# ---------------------- UI ELEMENTS ------------------------

# Title label
Label(root, text="Number to Words converter",
      fg="Blue", font=("Arial", 20, 'bold')).place(x=220, y=10)

# Formats supported (labels to explain what inputs are valid)
Label(root, text="Formats supported :",
      fg="green", font=("Arial", 10, 'bold')).place(x=100, y=70)

Label(root, text="1. Positives",
      fg="green", font=("Arial", 10, 'bold')).place(x=200, y=90)

Label(root, text="2. Negatives",
      fg="green", font=("Arial", 10, 'bold')).place(x=200, y=110)

Label(root, text="3. Zeros",
      fg="green", font=("Arial", 10, 'bold')).place(x=200, y=130)

Label(root, text="4. Floating points/decimals/fractions",
      fg="green", font=("Arial", 10, 'bold')).place(x=200, y=150)

# Label for input box
Label(root, text="Enter a number :",
      fg="Blue", font=("Arial", 15, 'bold')).place(x=50, y=200)

# Entry box for the user to type the number
Entry(root, textvariable=num, width=30).place(x=220, y=200)

# Button to convert number to words
Button(master=root, text="Calculate", fg="green",
       font=("Arial", 10, 'bold'), command=num_to_words).place(x=280, y=230)

# Label to display the output (initially empty)
display = Label(root, text="", fg="black", font=("Arial", 10, 'bold'))
display.place(x=10, y=300)

# Add an icon to the app window (optional, make sure the file path is correct)
photo = PhotoImage(file="Num2Words/number.png")
root.iconphoto(False, photo)

# Start the GUI event loop
root.mainloop()


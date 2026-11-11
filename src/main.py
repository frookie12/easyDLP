import tkinter as tk # one of the most popular GUI libraries in Python

# Create the main window
window = tk.Tk()
window.title("My First GUI")
window.geometry("600x400")

# Add a label
label = tk.Label(window, text="Hello, World!")
label.pack(pady=20)     # .pack() to add the widget to the window, talk about pady later

# Add a button
def on_click():
    label.config(text="Button clicked!")
    print(f"Button clicked!")

button = tk.Button(window, text="Click Me", command=on_click)
button.pack()

def on_entry():# get the user input from the entry widget
    label.config(text=f"You entered: {entry.get()}")
    print(f"You entered: {entry.get()}")

# entry: for user input
entry = tk.Entry(window, fg="white", bg="black", width=50)
#userInput = entry.get() # get the user input from the entry widget
entry.pack()


# Run the app
window.mainloop()



"""
if __name__ == '__main__':
    print("Hello, World!")
"""


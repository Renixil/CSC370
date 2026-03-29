# Import necessary libraries
# The tkinter library lets us make a GUI
import tkinter as tk
# The scrolledtext library lets us make a scrollable text area
from tkinter import scrolledtext
# This lets us talk to the model
from llama_cpp import Llama

# Initialize the model which is our LLM local File
llm = Llama(
    model_path="Dolphin3.0-Llama3.1-8B_Q5_K_M_T.gguf",
    n_ctx=2048,
    n_threads=8,
    verbose=True
)


# Create the main window
root = tk.Tk()
root.title("My Local LLM Assistant")
#Size of the Window
root.geometry("600x450")

#Create a function to handle sending messages to the LLM from the user
def send_message():
    # Get the message from the userr
    user_input = entry.get()
    # Prevent sending empty messages
    if not user_input.strip():
        return
    
    # Clear the input field
    entry.delete(0, tk.END)

    # Add the user's message to the chat display so we can see a history of the conversation
    chat_display.insert(tk.END, f"User: {user_input}\n")

    #Generate a response from the LLM
    response = llm(
        f"User: {user_input}\nAssistant: ",
        max_tokens=1024,
        stop=["User:"],
        echo=False
    )

    #Add the LLM's Response to the chat display
    chat_display.insert(tk.END, f"Assitant: {response['choices'][0]['text']}\n\n")

    #update the scroll position to the bottom of the chat display
    chat_display.see (tk.END)

# Create a function too handle clearing up resources when the app is closed
def on_closing():
    root.destroy()

#Create the grid layout
root.grid_columnconfigure(0, weight=1) # Input field
root.grid_columnconfigure(1, weight=0) # Send button
root.grid_columnconfigure(2, weight=0) # Exit button
root.grid_rowconfigure(0, weight=0) # Chat Displayt Row
root.grid_rowconfigure(1, weight=0) # Input and buttons row 

# Create scrolled text widget to display the conversation
chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=20)
# Plce the chat display in the grid
chat_display.grid(row=0,column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

#create an entry field to get user input
entry = tk.Entry(root)
# Place the entry field in the grid
entry.grid(row=1, column=0, padx=(10, 5), pady=10, sticky="ew")

# Create a send button
send_button = tk.Button(root, text="Send", command=send_message)
# Place the send button in the grid
send_button.grid(row=1, column=1, padx=5, pady=10, sticky="ew")

# Create an exit button
exit_button = tk.Button(root, text="Exit", command=on_closing)
# Place the exit button in the grid
exit_button.grid(row=1, column=2, padx=(5, 10), pady=10, sticky="ew")

# Bind the Enter key to the send_message function
root.bind('<Return>', lambda e: send_message())

# Registar the closing event
root.protocol("WM_DELETE_WINDOW", on_closing)

# Start the main event loop
# If you forget this, the window will not appear
root.mainloop()

# More clean up of resources
print("Cleaning up resources...")
# Delete the model from memory, not the on disk
del llm
print("Resources cleaned up")
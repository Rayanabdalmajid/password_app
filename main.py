from tkinter import *
from tkinter import messagebox
from random import randint, choice, shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generator():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_list = [choice(letters)for char in range(randint(8, 10))]
    password_list += [choice(symbols)for item in range(randint(2, 4))]
    password_list += [choice(numbers) for _ in range(randint(2, 4))]

    shuffle(password_list)

    # to join all the elements in the list with no spaces
    password = "".join(password_list)
    password_entry.insert(0, password)
    # save the generated pass to be pasted where we need it
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    # pop up window for confirmation
    if len(website) == 0 or len(password) == 0:
        messagebox.showwarning(title="Oops", message="Please don't leave any field empty!")
    else:
        is_ok = messagebox.askokcancel(title= website, message= f"These are the details entered:"
                                                    f"\nEmail: {email}\nPassword: {password}\nIs it ok to save? ")


        if is_ok:
            with open("data.txt","a") as file:
                file.write(f"{website} | {email} | {password}\n")
            website_entry.delete(0, END)
            password_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)
# | {email_entry} | {password_entry}
canvas = Canvas(width=200, height=200)
logo = PhotoImage(file= "logo.png")
canvas.create_image(100, 100, image=logo)
canvas.grid(column=1, row=0)

# labels
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
email_label = Label(text="Email/Username:")
email_label.grid(column=0, row=2)
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

# Entries
website_entry = Entry(width=35)
website_entry.grid(row=1, column=1,columnspan=2, sticky="ew")
website_entry.focus()
# this focus will focus the curser on this particular entry
email_entry = Entry(width=35)
email_entry.grid(row=2, column=1,columnspan=2, sticky="ew")
email_entry.insert(0, "rayan@email.com")
# regarding the index, if I want my text at the beginning, use 0, and END for if I've text and I want it after it
password_entry = Entry(width=21)
password_entry.grid(row=3, column=1, sticky="ew")

#Buttons
generate_button = Button(text="Generate Password", command=password_generator)
generate_button.grid(column=2, row=3, sticky="ew")
add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=2, sticky="ew")

window.mainloop()
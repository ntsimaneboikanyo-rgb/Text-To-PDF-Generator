# libraries to import

# from App.pdf_generator import textToPDF
# import tkinter
# from tkinter import *
# import customtkinter


# def setup_app():

#     # Create the first window where the user inputs the text
#     customtkinter.set_appearance_mode("dark")
#     customtkinter.set_default_color_theme("green")

#     app = customtkinter.CTk()

#     app.title("Basic Text PDF Generator")
#     app.geometry("500x550")

#     textbox = customtkinter.CTkTextbox(app, width=250, height=300)
#     textbox.grid(row=0, column=0, padx=120, pady=100, sticky="nsew")

#     done_button = customtkinter.CTkButton(
#         master=app, text="Done", command=done_function)

#     done_button.place(relx=0.5, rely=0.9, anchor=tkinter.CENTER)

#     enter_text_label = Label(app, text="Enter your text here:",
#                              font=(
#                                  'Verdana', 11, 'normal'),
#                              background="#242424",
#                              foreground='white',

#                              )

#     enter_text_label.grid(row=0, column=0)
#     enter_text_label.place(relx=0.11, rely=0.2, anchor=tkinter.CENTER)

#     # next thing to figure out - is there a css style thing where you can set up functions for different objects to have the same appearance?

#     title_label = Label(app, text="Text to PDF", font=(
#         'Verdana', 40, "bold"), background='#242424', foreground='white')

#     title_label.grid(row=0, column=0)
#     title_label.place(relx=0.5, rely=0.1, anchor=tkinter.CENTER)

#     app.mainloop()


# def done_function():

#     pdf_content = textbox.get("0.0", "end")
#     print(pdf_content)
#     textToPDF(pdf_content, "GUITestReport.pdf")
#     textbox.delete(1.0, "end")
#     app.destroy()

# ---------------------------------------------------
from App.pdf_generator import textToPDF
import tkinter
from tkinter import *
import customtkinter


def setup_app():

    customtkinter.set_appearance_mode("dark")
    customtkinter.set_default_color_theme("green")

    app = customtkinter.CTk()
    app.title("Basic Text PDF Generator")
    app.geometry("500x550")

    textbox = customtkinter.CTkTextbox(app, width=250, height=300)
    textbox.grid(row=0, column=0, padx=120, pady=100, sticky="nsew")

    done_button = customtkinter.CTkButton(
        master=app,
        text="Done",
        command=lambda: done_function(app, textbox)
    )
    done_button.place(relx=0.5, rely=0.9, anchor=tkinter.CENTER)

    enter_text_label = Label(
        app,
        text="Enter your text here:",
        font=('Verdana', 11),
        background="#242424",
        foreground='white'
    )
    enter_text_label.place(relx=0.11, rely=0.2, anchor=tkinter.CENTER)

    title_label = Label(
        app,
        text="Text to PDF",
        font=('Verdana', 40, "bold"),
        background='#242424',
        foreground='white'
    )
    title_label.place(relx=0.5, rely=0.1, anchor=tkinter.CENTER)

    app.mainloop()


def done_function(app, textbox):
    pdf_content = textbox.get("0.0", "end")
    print(pdf_content)
    textToPDF(pdf_content, "GUITestReport.pdf")
    textbox.delete("0.0", "end")
    app.destroy()

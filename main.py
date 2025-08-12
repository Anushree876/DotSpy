import pandas as pd
from tkinter import *
from tkinter import messagebox

background="#EEEFE0"

font=("Georgia",12,"normal")

data=pd.read_csv('Text_to_Morse.csv')
dataframe=pd.DataFrame(data)
code_dict={row.Letter:row.Morse.strip() for (index,row) in dataframe.iterrows()}
reverse_code_dict={row.Morse.strip():row.Letter for (index,row) in dataframe.iterrows()}

def generate_morse():

    text=text_entry.get('1.0',END).upper().strip()

    output=''
    if len(text)==0:
        messagebox.showerror("Missing Input","Please enter some text to convert to Morse code.")
    else:
        try:
            for letter in text:

                    if letter==" ":
                        output +='/ '
                    elif letter in code_dict:
                        output += code_dict[letter]+' '
                    else:
                        raise KeyError

        except KeyError:
            messagebox.showerror("Invalid Input","The letters should be alphabets")
        else:
            morse_entry.delete('1.0',END)
            morse_entry.insert('1.0' ,output.strip())



def generate_text():

    morse=morse_entry.get("1.0",END).strip()
    text_output=''
    morse_list=morse.split(' ')

    if len(morse)==0:
        messagebox.showerror("Missing Input", "Please enter some Morse code to convert to text.")

    else:
        try:
            for morse_letter in morse_list:
                if morse_letter == "/":
                    text_output += " "
                elif morse_letter in reverse_code_dict:
                    text_output += reverse_code_dict[morse_letter]
                else:
                    raise KeyError

        except KeyError:
            messagebox.showerror("Invalid Input","Not a valid morse code")

        else:
            text_entry.delete('1.0',END)
            text_entry.insert('1.0',text_output)


def clear_all():
    text_entry.delete('1.0',END)
    morse_entry.delete('1.0', END)

def copy_to_clipboard():
    text=text_entry.get('1.0',END).strip()
    morse=morse_entry.get('1.0', END).strip()
    result=f"Text >  {text} \nMorse Code >  {morse}"
    window.clipboard_clear()
    window.clipboard_append(result)
    window.update()

    messagebox.showinfo("Successfully Copied","Copied the details.")



window=Tk()
window.title('DOTSPY')
window.config(padx=50,pady=10,bg=background)

title_label=Label(window,text="DOT...PY",bg=background,font=("Georgia Bold",25,"normal"))
title_label.grid(column=0,row=0,columnspan=3)

canvas=Canvas(width=200,height=200,bg=background)
logo=PhotoImage(file="hac_logo.png")
canvas.create_image(100,100,image=logo)


canvas.grid(column=0,row=1,columnspan=3,pady=0)


text=Label(text="Text:",bg=background,font=("Georgia",15,"normal"))
text.grid(column=0,row=2)

morse=Label(text='Morse Code :',bg=background,font=("Georgia",15,"normal"))
morse.grid(column=0,row=3)

text_entry=Text(height=2,width=35,font=font)
text_entry.grid(column=1,row=2,columnspan=2,pady=5)
morse_entry=Text(height=2,width=35,font=font)
morse_entry.grid(column=1,row=3,columnspan=2,pady=5)

generate_code_button=Button(text="Text to Morse",width=15,height=1,command=generate_morse ,font=font)
generate_code_button.grid(column=1,row=4,pady=5)

generate_text_button=Button(text="Morse to Text",width=15,height=1,command=generate_text,font=font)
generate_text_button.grid(column=2,row=4,pady=5)

clear_button=Button(text="Clear All",width=15,height=1,command=clear_all,font=font)
clear_button.grid(column=1,row=5,pady=5)
copy_button=Button(text="Copy All",width=15,height=1,command=copy_to_clipboard,font=font)
copy_button.grid(column=2,row=5,pady=5)


window.mainloop()

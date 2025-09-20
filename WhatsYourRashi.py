from tkinter import *
from datetime import datetime

root = Tk()
root.title("What's your Rashi ? ")
root.geometry("1000x500+300+30")

f = ("Arial", 25, "bold")

def find():
    try:
        date_str = ent_date.get()
        date_obj = datetime.strptime(date_str, "%d/%m/%Y") 

        day = date_obj.day
        month = date_obj.month

        if (month == 3 and day >= 21) or (month == 4 and day <= 19):
            rashi = "Aries (Mesha)"
        elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
            rashi = "Taurus (Vrishabha)"
        elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
            rashi = "Gemini (Mithuna)"
        elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
            rashi = "Cancer (Karka)"
        elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
            rashi = "Leo (Simha)"
        elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
            rashi = "Virgo (Kanya)"
        elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
            rashi = "Libra (Tula)"
        elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
            rashi = "Scorpio (Vrischika)"
        elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
            rashi = "Sagittarius (Dhanu)"
        elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
            rashi = "Capricorn (Makar)"
        elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
            rashi = "Aquarius (Kumbha)"
        elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
            rashi = "Pisces (Meena)"
        else:
            rashi = "Invalid Date!"

        msg = "Your rashi: " + str(rashi)
        lab_msg.config(text=msg)

    except Exception as e:
        msg = "Enter date in proper format i.e.(dd/mm/yyyy)"
        lab_msg.config(text=msg)

def clear():
    ent_date.delete(0, "end")
    lab_msg.config(text="")

lab_header = Label(root, text="What's your Rashi", font=f)
lab_date = Label(root, text="Enter date in format (dd/mm/yyyy)", font=f)
ent_date = Entry(root, font=f)
btn_find = Button(root, text="Find Rashi", font=f, command=find)
btn_clear = Button(root, text="Clear", font=f, command=clear)
lab_msg = Label(root, font=f)

lab_header.pack(pady=5)
lab_date.pack(pady=5)
ent_date.pack(pady=5)
btn_find.pack(pady=5)
btn_clear.pack(pady=5)
lab_msg.pack(pady=5)
root.config(bg="lightblue")

root.mainloop()

from customtkinter import *
from PIL import Image
from tkinter import messagebox

win = CTk()
win.geometry('411x500')
win.title('test')


chex_var1=StringVar(value=0)
chexbox1=CTkCheckBox(win,text="может ли вода испарятца?",variable=chex_var1)
chexbox1.grid(row=0, column=0,pady=10)

chex_var2=StringVar(value=0)
chexbox2=CTkCheckBox(win,text="может ли вода гореть?",variable=chex_var2)
chexbox2.grid(row=1, column=0,pady=10)

chex_var3=StringVar(value=0)
chexbox3=CTkCheckBox(win,text="может ли вода дышать?",variable=chex_var3)
chexbox3.grid(row=2, column=0,pady=10)

chex_var4=StringVar(value=0)
chexbox4=CTkCheckBox(win,text="может ли вода заморажеватса?",variable=chex_var4)
chexbox4.grid(row=3, column=0,pady=10)

chex_var5=StringVar(value=0)
chexbox5=CTkCheckBox(win,text="может ли вода строить цивилизацыю?",variable=chex_var5)
chexbox5.grid(row=4, column=0,pady=10)

def button_event():
    global chex_var1,chex_var2,chex_var3,chex_var4,chex_var5
    n=0
    if chex_var1.get()=="1":
        n=n+1
    if chex_var2.get()=="0":
        n=n+1
    if chex_var3.get()=="0":
        n=n+1
    if chex_var4.get()=="1":
        n=n+1
    if chex_var5.get()=="0":
        n=n+1  
    
    print(chex_var1.get(),chex_var2.get(),chex_var3.get(),chex_var4.get(),chex_var5.get(),n)
    messagebox.showinfo("Інформація", "Ваша оцинка   "+str(n))




button =CTkButton(win, text="CTkButton", command=button_event)
button.grid(row=5,column=0)

win.mainloop()
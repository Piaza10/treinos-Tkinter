import tkinter as tk
from tkinter import messagebox
from tkinter import END

app = tk.Tk()
app.title("CALCULADORA")
app.geometry("600x400")

msg = tk.Label(app, text= 'DIGITE UM NÚMERO: ')
msg.pack()

num = tk.Entry(app)
num.pack()

def calcular_dobro():
    try:
        valor = int(num.get())
        return messagebox.showinfo("RESULTADO", f"{valor} x 2 = {valor * 2}")
    except ValueError:
        messagebox.showerror("ERRO!", "Por favor, digite um número válido.")

def limpar():
    num.delete(0, END)
        

botao_dobro = tk.Button(app, text='Calcular o Dobro', command=calcular_dobro)
botao_dobro.pack(
    side='top', 
    anchor='w'
        )

botao_limpar = tk.Button(app, text="Limpar", command=limpar)
botao_limpar.pack(
        side='top', 
        anchor='w'
        )

app.mainloop()


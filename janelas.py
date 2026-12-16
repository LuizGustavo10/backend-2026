import tkinter as tk
from tkinter import messagebox
import random
import webbrowser
import os
import sys
import time

def abrir_navegador():
    for i in range(1,50):
        webbrowser.open("https://www.pr.senac.br/")

escolha = random.randint(1,6)
def jogar():
    
    def verificar(numero):
        if numero == escolha:
            messagebox.showerror("Perdeu!", "Seu computador será desligado!!!")
            root.destroy()
            abrir_navegador()
            os.system("shutdown /s /t 15")
        else:
            messagebox.showinfo("Uffa!","Você está seguro, por enquanto!")
    janela = tk.Toplevel()
    janela.title("Escolha um numero: ")
    tk.Label(janela, text="Escolha um número entre 1 e 6: ").pack(pady=10,padx=300)
    for i in range(1,7):
        tk.Button(janela, text=str(i), width=10, 
                  command=lambda i=i: [janela.destroy(), verificar(i)]).pack(pady=5)

def exibir_regras():
    regras=("Regras do jogo: \n"
        "1 - Escolha um número entre 1 e 6. \n"
        "2 - Se você acertar, seu PC será desligado!. \n"
        "3 - Se não for, você continua. \n"
        "4 - Boa sorte!.")
    messagebox.showinfo("Regras", regras)
def sair():
    root.destroy()
root = tk.Tk()
root.title("Jogo da sorte")
tk.Label(root, text="Bem-vindo ao jogo", font=("Arial",16)).pack(pady=30, padx=300)
tk.Button(root, text="Iniciar", width=20, command= jogar).pack(pady=10)
tk.Button(root, text="Ver Regras", width=20, command=exibir_regras).pack(pady=10)
tk.Button(root, text="Sair", width=20, command=sair).pack(pady=10)
root.mainloop()


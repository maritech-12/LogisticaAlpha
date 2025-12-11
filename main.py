import tkinter as tk
# tk inter é uma biblioteca de interface gráfica para python
from tkinter import ttk
# o ttk é os widgets do python (coisas que posso interagir)
from funcoes import *
 
# vamos criar a nossa tela
root = tk.Tk()
# crai a tela principal do sistema
root.title("Projeto scrum - logistica")
#criar o tamnaho da tela ("largura x altura")
root.geometry("400x300")
 
# --- CABECALHO ---
cabecalho = ttk.Label(
    # qual tela ele vai
    root,
    # Qual a informação
    text = "Logistica Alpha",
    # qual a font
    font=("Arial", 20, "bold")
)
#atribuir na tela
cabecalho.pack(pady=20)
 
# --- FIM CABECALHO
 
# --- informação
informacao = ttk.Label(
    # qual tela ele vai
    root,
    # Qual a informação
    text = "Frete mais rápido é aqui!",
    # qual a font
    font=("Arial", 10, "italic")
)
#atribuir na tela
informacao.pack(pady=5)
 
# --- fim info
 
# --- crair a área dos botões (é tipo uma div do html)
tela_btn = ttk.Frame(root)
# criei um espaço para os botões e coloquei na tela principal (root)
tela_btn.pack(pady=20)
 
# -- criar os botões
btn_ver_frete = ttk.Button(tela_btn, text="Ver Fretes")
# ttk.Button (ONDE, TEXTO)
btn_add_frete = ttk.Button(tela_btn, text="ADD Fretes", command=abrir_formulario_frete)
btn_ver_cliente = ttk.Button(tela_btn, text="Ver Clientes")
btn_add_cliente = ttk.Button(tela_btn, text="ADD Clientes")
 
# -- exibir os btns
# para ver os btn eu crio uma tabela e falo qual linha e qual coluna vai exibir
btn_ver_frete.grid(row= 0, column=0, pady=10, padx=10)
btn_add_frete.grid(row= 1, column=0, pady=10, padx=10)
btn_ver_cliente.grid(row= 0, column=1, pady=10, padx=10)
btn_add_cliente.grid(row= 1, column=1, pady=10, padx=10)
 
#para ver a tela
root.mainloop()
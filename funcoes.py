import csv
import os
# os é as funções do sistema operacional (operational sistem)
 
dados_fretes = "dados_fretes.csv"
# dizendo o nome do arquivo
 
campo_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
# informar todos os campos do frete
 
# funções
 
# adicionar_registro_frete - segurança pro sistema
# abrir_o_fomulario_do_frete - criar um tela para add as infos
# salvar_o_frete - atualizar o csv
import tkinter as tk
 
def abrir_formulario_frete():
    popup_frete = tk.Toplevel()
    popup_frete.title("Adicionar Fretes")
    popup_frete.geometry("350x350")
 
    labels_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
    fretes = {}
 
    # vou sequenciar campo com dados
    for campo_dados in labels_fretes:
        # para cada campo que o usuario digita
        tk.Label(popup_frete, text=campo_dados).pack(pady=5)
        # esse linha cria todos os textos para o usuario
        entrada_fretes = tk.Entry(popup_frete)
        #entry é o input (CAIXA DE TEXTO)
        entrada_fretes.pack()
        fretes[campo_dados] = entrada_fretes
 
    def salvar():
        dados = {campo_dados:fretes[campo_dados].get() for campo_dados in fretes}
        add_fretes(dados)
        # fechar automatico um janela
        popup_frete.destroy()
    tk.Button(popup_frete, text="SALVAR", pady=20,command=salvar).pack(pady=20)
    tk.Button(popup_frete, text="LIMPAR", pady=20).pack()
 
def add_fretes(registro):
    # para manipular o arquivo
    arquivo = os.path.isfile(dados_fretes)
    # add valores
    #sempre que usamos o with open informamos
    #1 - arquivo, 2 - modo, 3 - novas linhas, 4 - utf-8
    with open(dados_fretes, "a", newline="", encoding="utf-8") as arquivo_fretes:
        escrever = csv.DictWriter(arquivo_fretes, fieldnames=campo_fretes)
       
        #para adicionar os dados no CSV
        escrever.writerow(registro)
import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import os


def gerar_dados_e_exibir():
    # O programa gera dados aleatorios com numpy e criar um DataFrame no pandas exibir
    try:
        num_linhas = int(entry_linhas.get())
        if num_linhas <= 0:
            raise ValueError("O numero de linhas deve ser positivo.")
        
        #Uso do numpy para gerar dados aleatorios
        #Gerando 3 colunas de dados aleatorios

        idades = np.random.randint(20,60, size=num_linhas) #idades entre 20 e 59
        salarios = np.round(np.random.uniform(2000,10000, size=num_linhas), 2) #salarios
        satisfacao = np.random.normal(loc=5, scale=1.5, size=num_linhas) #satisfação

        #Aqui usamos o pandas para criar e manipular DataFrame

        dados = {
            'ID' : np.arange(1,num_linhas + 1),
            'Idade': idades,
            'Salario (R$)': salarios,
            'Satisfacao (1-10)': np.clip(np.round(satisfacao,1), 1, 10) #limita a entrada
        }

        df = np.DataFrame(dados)

        #Armazena o DataFrame da variavel global para uso posterior
        global df_atual
        df_atual = df

        # Exibe dados no treeview
        #limpa o treeview
        for item in tree.get_children():
            tree.delete(item)
        
        #Define colunas no treeview com base no DataFrame
        tree["column"] = list(df.columns)
        tree["show"] = "headings"

        # Configura os cabeçalhos
        for col in df.columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center")
            
        # Insere as linhas
        for index, row in df.iterrows():
            tree.insert("", "end", values=list(row))
            
    except ValueError as e:
        messagebox.showerror("Erro de Entrada", str(e))
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")

def exportar_dados():
    """
    Exporta o DataFrame atual para um arquivo CSV usando Pandas.
    """
    global df_atual
    if 'df_atual' not in globals() or df_atual.empty:
        messagebox.showwarning("Aviso", "Nenhum dado gerado para exportar.")
        return

    nome_arquivo = "dados_gerados.csv"
    try:
        # Uso do Pandas para exportar para CSV
        df_atual.to_csv(nome_arquivo, index=False, decimal=',', sep=';')
        
        caminho_completo = os.path.abspath(nome_arquivo)
        messagebox.showinfo("Sucesso", f"Dados exportados com sucesso para:\n{caminho_completo}")
        
    except Exception as e:
        messagebox.showerror("Erro de Exportação", f"Falha ao exportar: {e}")


# --- Configuração da Interface Tkinter ---

df_atual = pd.DataFrame() # DataFrame inicial vazio

# Cria a janela principal
root = tk.Tk()
root.title("Gerador e Exportador de Dados (Tkinter/NumPy/Pandas)")
root.geometry("650x450")

# Frame de Entrada
frame_entrada = ttk.Frame(root, padding="10")
frame_entrada.pack(pady=10, fill='x')

ttk.Label(frame_entrada, text="Número de Linhas:").pack(side=tk.LEFT, padx=5)
entry_linhas = ttk.Entry(frame_entrada, width=10)
entry_linhas.insert(0, "10")
entry_linhas.pack(side=tk.LEFT, padx=5)

# Botões de Ação
btn_gerar = ttk.Button(frame_entrada, text="Gerar e Exibir Dados", command=gerar_dados_e_exibir)
btn_gerar.pack(side=tk.LEFT, padx=10)

btn_exportar = ttk.Button(frame_entrada, text="Exportar para CSV", command=exportar_dados)
btn_exportar.pack(side=tk.LEFT, padx=5)

# Treeview para exibir os dados (área de exibição)
frame_tabela = ttk.Frame(root, padding="10")
frame_tabela.pack(fill='both', expand=True)

# Adiciona Scrollbar
scrollbar = ttk.Scrollbar(frame_tabela)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

tree = ttk.Treeview(frame_tabela, yscrollcommand=scrollbar.set, height=15)
tree.pack(fill='both', expand=True)
scrollbar.config(command=tree.yview)

# Inicia o loop principal do Tkinter
root.mainloop()
import os
import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext

# --- FUNÇÕES LÓGICAS ---
# Esta função contém a lógica principal do seu script original
def realizar_comparacao(caminho_pasta, caminho_lista):
    """
    Recebe os caminhos e retorna uma string formatada com os resultados.
    """
    try:
        with open(caminho_lista, 'r', encoding='utf-8') as f:
            lista_pdf = []
            for linha in f:
                nome = linha.strip()
                if nome:
                    if not nome.lower().endswith('.pdf'):
                        nome += '.pdf'
                    lista_pdf.append(nome)
    except FileNotFoundError:
        return f"❌ Erro: O arquivo de lista '{caminho_lista}' não foi encontrado."

    try:
        arquivos_na_pasta_lista = [f for f in os.listdir(caminho_pasta) if f.lower().endswith('.pdf') and os.path.isfile(os.path.join(caminho_pasta, f))]
        arquivos_na_pasta = {f.lower(): f for f in arquivos_na_pasta_lista}
    except FileNotFoundError:
        return f"❌ Erro: A pasta '{caminho_pasta}' não foi encontrada."

    set_arquivos_na_lista = {nome.lower() for nome in lista_pdf}
    set_arquivos_na_pasta = set(arquivos_na_pasta.keys())

    # Comparações usando sets
    encontrados_lower = set_arquivos_na_lista.intersection(set_arquivos_na_pasta)
    encontrados = sorted([arquivos_na_pasta[nome] for nome in encontrados_lower])

    nao_encontrados_lower = set_arquivos_na_lista - set_arquivos_na_pasta
    nao_encontrados = sorted([nome for nome in lista_pdf if nome.lower() in nao_encontrados_lower])

    sobrando_na_pasta_lower = set_arquivos_na_pasta - set_arquivos_na_lista
    sobrando_na_pasta = sorted([arquivos_na_pasta[nome] for nome in sobrando_na_pasta_lower])

    # Monta a string de resultado
    resultado = "--- RESULTADO DA ANÁLISE ---\n\n"
    
    resultado += "✅ Arquivos da lista ENCONTRADOS na pasta:\n"
    resultado += "\n".join(f" - {f}" for f in encontrados) if encontrados else " - Nenhum.\n"
    
    resultado += "\n\n❌ Arquivos da lista NÃO encontrados na pasta:\n"
    resultado += "\n".join(f" - {f}" for f in nao_encontrados) if nao_encontrados else " - Nenhum.\n"

    resultado += "\n\n⚠️ Arquivos na pasta que NÃO estão na lista:\n"
    resultado += "\n".join(f" - {f}" for f in sobrando_na_pasta) if sobrando_na_pasta else " - Nenhum.\n"
    
    return resultado

# --- FUNÇÕES DA INTERFACE ---
def selecionar_pasta():
    """Abre um diálogo para selecionar uma pasta e a insere no campo de texto."""
    caminho = filedialog.askdirectory(title="Selecione a pasta com os PDFs")
    if caminho:
        entrada_pasta.delete(0, tk.END)
        entrada_pasta.insert(0, caminho)

def selecionar_lista():
    """Abre um diálogo para selecionar um arquivo e o insere no campo de texto."""
    caminho = filedialog.askopenfilename(
        title="Selecione o arquivo .txt com a lista",
        filetypes=(("Arquivos de Texto", "*.txt"), ("Todos os arquivos", "*.*"))
    )
    if caminho:
        entrada_lista.delete(0, tk.END)
        entrada_lista.insert(0, caminho)

def iniciar_analise():
    """Pega os caminhos dos campos, executa a lógica e exibe o resultado."""
    caminho_pasta = entrada_pasta.get()
    caminho_lista = entrada_lista.get()
    
    if not caminho_pasta or not caminho_lista:
        resultado_texto.delete('1.0', tk.END)
        resultado_texto.insert('1.0', "Erro: Por favor, selecione a pasta e o arquivo de lista.")
        return
        
    resultado_final = realizar_comparacao(caminho_pasta, caminho_lista)
    
    resultado_texto.delete('1.0', tk.END)
    resultado_texto.insert('1.0', resultado_final)

# --- CONFIGURAÇÃO DA JANELA PRINCIPAL ---
root = tk.Tk()
root.title("Comparador de Arquivos")
root.geometry("700x550") # Largura x Altura
root.minsize(600, 450)

# Frame principal para organizar os widgets
frame = ttk.Frame(root, padding="10")
frame.pack(fill=tk.BOTH, expand=True)

# --- WIDGETS DA INTERFACE ---

# 1. Seleção de Pasta
label_pasta = ttk.Label(frame, text="Pasta dos PDFs:")
label_pasta.pack(fill=tk.X)

# Frame para o campo de texto e o botão ficarem na mesma linha
frame_pasta = ttk.Frame(frame)
frame_pasta.pack(fill=tk.X, pady=(0, 10))
entrada_pasta = ttk.Entry(frame_pasta)
entrada_pasta.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
botao_pasta = ttk.Button(frame_pasta, text="Selecionar...", command=selecionar_pasta)
botao_pasta.pack(side=tk.LEFT)

# 2. Seleção de Lista
label_lista = ttk.Label(frame, text="Arquivo .txt da Lista:")
label_lista.pack(fill=tk.X)

# Frame para o campo de texto e o botão ficarem na mesma linha
frame_lista = ttk.Frame(frame)
frame_lista.pack(fill=tk.X, pady=(0, 10))
entrada_lista = ttk.Entry(frame_lista)
entrada_lista.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
botao_lista = ttk.Button(frame_lista, text="Selecionar...", command=selecionar_lista)
botao_lista.pack(side=tk.LEFT)

# 3. Botão de Análise
botao_analisar = ttk.Button(frame, text="Analisar Arquivos", command=iniciar_analise)
botao_analisar.pack(fill=tk.X, pady=10)

# 4. Área de Resultado
label_resultado = ttk.Label(frame, text="Resultado:")
label_resultado.pack(fill=tk.X)
resultado_texto = scrolledtext.ScrolledText(frame, wrap=tk.WORD, height=15)
resultado_texto.pack(fill=tk.BOTH, expand=True)

# --- INICIAR A APLICAÇÃO ---
root.mainloop()
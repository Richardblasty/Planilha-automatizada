import customtkinter as ctk

# O tema e a cor dos botões 
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Criando a janela 
janela = ctk.CTk()
janela.title("Projeto do Lucas")
janela.geometry("700x500")

# Design para organizar os botões e símbolos
frame_principal = ctk.CTkFrame(janela)
frame_principal.pack(expand=True)

# Design para os botões e símbolos
frame_botoes = ctk.CTkFrame(frame_principal, fg_color="transparent")
frame_botoes.pack(pady=50)

# O que vai acontecer por enquanto... funções dos botões
def botao1_click():
    print("Botão 1 pressionado")

def botao2_click():
    print("Botão 2 pressionado")

def botao3_click():
    print("Botão 3 pressionado")

def botao4_click():
    print("Botão 4 pressionado")

botao1 = ctk.CTkButton(
    frame_botoes, 
    text="Entradas",
    width=100,
    height=40,
    command=botao1_click
)
botao1.grid(row=0, column=0, padx=10, pady=20)

# Símbolo de adição 
label_mais1 = ctk.CTkLabel(
    frame_botoes,
    text="+",
    font=("Arial", 24, "bold"),
    width=30
)
label_mais1.grid(row=0, column=1, padx=10)

# Botão 2
botao2 = ctk.CTkButton(
    frame_botoes, 
    text="Pedidos",
    width=100,
    height=40,
    command=botao2_click
)
botao2.grid(row=0, column=2, padx=10, pady=20)

# Símbolo de adição (+)
label_mais2 = ctk.CTkLabel(
    frame_botoes,
    text="+",
    font=("Arial", 24, "bold"),
    width=30
)
label_mais2.grid(row=0, column=3, padx=10)

# Botão 3
botao3 = ctk.CTkButton(
    frame_botoes, 
    text="Planilha atual",
    width=100,
    height=40,
    command=botao3_click
)
botao3.grid(row=0, column=4, padx=10, pady=20)

# Símbolo de igualdade (=)
label_igual = ctk.CTkLabel(
    frame_botoes,
    text="=",
    font=("Arial", 24, "bold"),
    width=30
)
label_igual.grid(row=0, column=5, padx=10)

# Botão 4
botao4 = ctk.CTkButton(
    frame_botoes, 
    text="Planilha nova",
    width=100,
    height=40,
    command=botao4_click
)
botao4.grid(row=0, column=6, padx=10, pady=20)
# Rodar a aplicação
janela.mainloop()
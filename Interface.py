import customtkinter as ctk
from validacao import validacao_cep
from consulta import consulta_cep

TEMA = {
    "amarelo": "#FFCC00",
    "amarelo_hover": "#E6B800",
    "azul": "#00416B",
    "azul_claro": "#0071AD",
    "fundo": "#121619",
    "card": "#1C2228",
    "erro": "#FF5555",
    "sucesso": "#4ADE80",
    "texto_secundario": "#A1A1AA"
}


def buscar_cep(event=None):
    cep = campo_cep.get().strip()

    if not cep:
        feedback.configure(text="Por favor, digite um CEP.", text_color=TEMA["erro"])
        return

    if not validacao_cep(cep):
        feedback.configure(text="Digite um CEP válido (apenas 8 números).", text_color=TEMA["erro"])
        return

    dados = consulta_cep(cep)

    if dados:
        resultado = (
            f"Logradouro: {dados.get('logradouro', 'Não informado')}\n"
            f"Bairro: {dados.get('bairro', 'Não informado')}\n"
            f"Cidade/UF: {dados.get('localidade', 'Não informado')} - {dados.get('uf', '')}\n"
            f"CEP: {dados.get('cep', cep)}"
        )
        feedback.configure(text=resultado, text_color=TEMA["sucesso"])
    else:
        feedback.configure(text="CEP não encontrado na base de dados.", text_color=TEMA["amarelo"])


ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Busca CEP")
app.geometry("800x520")
app.configure(fg_color=TEMA["fundo"])

header = ctk.CTkFrame(app, fg_color=TEMA["amarelo"], corner_radius=0, height=70)
header.pack(fill="x")

ctk.CTkLabel(
    header,
    text="BUSCA CEP",
    font=("Segoe UI", 24, "bold"),
    text_color=TEMA["azul"]
).pack(pady=18)

card_busca = ctk.CTkFrame(
    app,
    fg_color=TEMA["card"],
    corner_radius=12,
    border_width=2,
    border_color=TEMA["amarelo"]
)
card_busca.pack(pady=(25, 15), padx=40, fill="x")

ctk.CTkLabel(
    card_busca,
    text="Informe o CEP para consultar o endereço:",
    font=("Segoe UI", 14, "bold"),
    text_color="#FFFFFF"
).pack(pady=(15, 10))

linha_input = ctk.CTkFrame(card_busca, fg_color="transparent")
linha_input.pack(pady=(0, 20))

campo_cep = ctk.CTkEntry(
    linha_input,
    placeholder_text="Ex: 92010-000",
    width=220,
    height=40,
    corner_radius=8,
    border_color=TEMA["azul_claro"],
    font=("Segoe UI", 15)
)
campo_cep.pack(side="left", padx=(0, 10))
campo_cep.bind("<Return>", buscar_cep)

botao_buscar = ctk.CTkButton(
    linha_input,
    text="Consultar",
    command=buscar_cep,
    width=140,
    height=40,
    corner_radius=8,
    font=("Segoe UI", 15, "bold"),
    fg_color=TEMA["amarelo"],
    hover_color=TEMA["amarelo_hover"],
    text_color=TEMA["azul"]
)
botao_buscar.pack(side="left")

card_resultado = ctk.CTkFrame(
    app,
    fg_color=TEMA["card"],
    corner_radius=12,
    border_width=1,
    border_color=TEMA["azul_claro"]
)
card_resultado.pack(pady=(5, 30), padx=40, fill="both", expand=True)

ctk.CTkLabel(
    card_resultado,
    text="DADOS DO ENDEREÇO",
    font=("Segoe UI", 12, "bold"),
    text_color=TEMA["amarelo"]
).pack(pady=(15, 5), padx=25, anchor="nw")

feedback = ctk.CTkLabel(
    card_resultado,
    text="Aguardando consulta...",
    font=("Segoe UI", 16),
    text_color=TEMA["texto_secundario"],
    wraplength=670,
    justify="left"
)
feedback.pack(pady=(5, 20), padx=25, anchor="nw")

app.mainloop()


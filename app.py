import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ---------------------------
# CONFIGURAÇÃO DO APP
# ---------------------------
st.set_page_config(page_title="Saúde Emocional", page_icon="💙")

st.title("𓆩♡𓆪 Sistema de Saúde Emocional")
st.write("Use o menu lateral para navegar pelo sistema.")

# Banco de dados simples (salvo na sessão)
if "registros" not in st.session_state:
    st.session_state.registros = []

# ---------------------------
# MENU LATERAL
# ---------------------------
pagina = st.sidebar.selectbox(
    "Navegar",
    ["Cadastro", "Listagem", "Cálculos", "Gráfico", "Sobre"],
    key="menu_principal"
)

# ---------------------------
# FUNÇÃO PARA REGISTRAR
# ---------------------------
def cadastrar_registro():
    st.subheader("Cadastrar humor do dia")

    data = st.date_input("Data do registro", datetime.today())
    humor = st.selectbox("Humor do dia", ["Feliz", "Neutro", "Triste"])
    nota = st.text_area("Observações (opcional)")

    if st.button("Salvar registro"):
        novo = {
            "data": data.strftime("%Y-%m-%d"),
            "humor": humor,
            "nota": nota
        }

        st.session_state.registros.append(novo)
        st.success("Registro salvo com sucesso!")

# ---------------------------
# LISTAGEM
# ---------------------------
def listar_registros():
    st.subheader("Lista de registros")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro encontrado.")
        return

    df = pd.DataFrame(st.session_state.registros)
    st.dataframe(df)

# ---------------------------
# CÁLCULOS
# ---------------------------
def calcular():
    st.subheader("Cálculos de humor")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro disponível.")
        return

    df = pd.DataFrame(st.session_state.registros)

    contagem = df["humor"].value_counts()

    st.write("### Contagem de dias por humor:")
    st.write(contagem)

# ---------------------------
# GRÁFICO
# ---------------------------
def grafico():
    st.subheader("Gráfico de humor ao longo do tempo")

    if len(st.session_state.registros) == 0:
        st.info("Nenhum registro disponível.")
        return

    df = pd.DataFrame(st.session_state.registros)
    df["data"] = pd.to_datetime(df["data"])

    # Converter humor para número
    mapa = {"Triste": 0, "Neutro": 1, "Feliz": 2}
    df["humor_valor"] = df["humor"].map(mapa)

    plt.figure(figsize=(10, 4))
    plt.plot(df["data"], df["humor_valor"], marker="o")
    plt.yticks([0, 1, 2], ["Triste", "Neutro", "Feliz"])
    plt.xlabel("Data")
    plt.ylabel("Humor")
    plt.title("Humor ao longo do tempo")
    st.pyplot(plt)

# ---------------------------
# SOBRE
# ---------------------------
def sobre():
    st.subheader("Sobre o Sistema")
    st.write("""
    **Sistema de Saúde Emocional**
    
    Funções disponíveis:  
    • Cadastro de humor diário  
    • Listagem dos registros  
    • Contagem de humores  
    • Gráfico temporal  
    """)

# ---------------------------
# ROTAS DAS PÁGINAS
# ---------------------------
if pagina == "Cadastro":
    cadastrar_registro()

elif pagina == "Listagem":
    listar_registros()

elif pagina == "Cálculos":
    calcular()

elif pagina == "Gráfico":
    grafico()

elif pagina == "Sobre":
    sobre()

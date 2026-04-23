import streamlit as st
from datetime import datetime, date
import random
import requests

# --- CONFIGURAÇÃO DO BOT (COLOQUE SEUS DADOS AQUI) ---
TOKEN_TELEGRAM = "COLE_AQUI_O_TOKEN_DO_BOTFATHER"
MEU_ID_TELEGRAM = "COLE_AQUI_O_SEU_ID_NUMERICO"

def enviar_notificacao_gratis(mensagem):
    # Essa função envia a mensagem de graça para o seu celular via Telegram
    url = f"https://api.telegram.org/bot{TOKEN_TELEGRAM}/sendMessage"
    payload = {"chat_id": MEU_ID_TELEGRAM, "text": mensagem, "parse_mode": "Markdown"}
    try:
        requests.post(url, data=payload)
    except:
        pass

# --- CONFIGURAÇÃO DO SITE ---
st.set_page_config(page_title="BARGEND | Sistema Grátis", layout="centered")

if 'agenda' not in st.session_state:
    st.session_state.agenda = []

UNIDADES = {
    "Unidade 1 - Bairro Ipê (R. Herculano Soares, 657)": ["Thailo", "Jefferson", "Junior"],
    "Unidade 2 - Bairro Boa Vista (R. Elvira Augusta, 203)": ["Davi", "Cabral"]
}

st.title("✂️ BARGEND")
st.subheader("Agendamento Automático e Gratuito")

with st.form("form_agend"):
    unidade = st.selectbox("Selecione a Unidade", list(UNIDADES.keys()))
    barbeiro = st.selectbox("Selecione o Barbeiro", UNIDADES[unidade])
    servico = st.selectbox("Serviço", ["Corte Simples", "Degradê", "Barba", "Combo VIP"])
    data = st.date_input("Data", min_value=date.today())
    hora = st.selectbox("Horário", ["09:00", "10:00", "11:00", "14:00", "15:00", "16:00", "17:00"])
    nome = st.text_input("Seu Nome Completo")
    
    if st.form_submit_button("CONFIRMAR AGENDAMENTO"):
        if nome:
            id_agend = random.randint(1000, 9999)
            
            # 1. Salva na agenda interna
            st.session_state.agenda.append({"id": id_agend, "cliente": nome, "hora": hora})
            
            # 2. Prepara a mensagem para VOCÊ
            msg = f"🚨 *NOVO AGENDAMENTO*\n\n👤 Cliente: {nome}\n✂️ {servico}\n📅 {data}\n⏰ {hora}\n📍 {unidade}\n🧔 Barbeiro: {barbeiro}"
            
            # 3. ENVIA AUTOMATICAMENTE PARA SEU CELULAR
            enviar_notificacao_gratis(msg)
            
            st.success(f"Tudo certo, {nome}! Seu horário foi reservado.")
            st.balloons()
        else:
            st.error("Por favor, digite seu nome.")

# --- ÁREA DO DESENVOLVEDOR ---
st.sidebar.title("Configurações")
senha = st.sidebar.text_input("Senha ADM", type="password")
if senha == "ramos657":
    st.write("### 📋 Agenda do Dia")
    st.table(st.session_state.agenda)

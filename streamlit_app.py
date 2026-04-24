import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

# 1. Configuração da Página
st.set_page_config(page_title="Quiz de Ótica - 8.º Ano", page_icon="💡", layout="centered")

# 2. Configuração da Google Sheet (Substitui pelo teu URL de partilha)
# IMPORTANTE: A folha deve estar como "Qualquer pessoa com o link pode editar"
URL_DA_FOLHA = "https://docs.google.com/spreadsheets/d/1SUTSQ1YTAQ6MEMb957rFlX1VzuoBA6nz6WF8yrvykKY/edit?usp=sharing"

# Estabelecer conexão com a folha de cálculo
try:
    conn = st.connection("gsheets", type=GSheetsConnection)
except:
    st.error("Erro de conexão. Verifica se as dependências estão no requirements.txt")

# 3. Título e Introdução
st.title("💡 Questionário: A Luz")
st.subheader("Física e Química A - 8.º Ano")
st.write("Responde com atenção. Os teus resultados serão enviados ao professor.")

# 4. Estrutura das Perguntas
perguntas = [
    {
        "id": 1,
        "pergunta": "Segundo as leis da reflexão, se o ângulo de incidência é de 30º, qual é o valor do ângulo de reflexão?",
        "opcoes": ["15º", "30º", "60º", "90º"],
        "correta": "30º",
        "explicacao": "A 2ª Lei da Reflexão diz que o ângulo de incidência (i) é sempre igual ao ângulo de reflexão (r)."
    },
    {
        "id": 2,
        "pergunta": "O que acontece ao raio de luz quando passa do Ar para o Vidro (meio mais denso)?",
        "opcoes": ["Aproxima-se da normal", "Afasta-se da normal", "Mantém a trajetória", "Desaparece"],
        "correta": "Aproxima-se da normal",
        "explicacao": "Ao passar para um meio mais denso, a velocidade da luz diminui e o raio aproxima-se da normal."
    },
    {
        "id": 3,
        "pergunta": "Que tipo de lente é utilizada para corrigir a Miopia?",
        "opcoes": ["Lente Convergente", "Lente Divergente", "Lente Opaca"],
        "correta": "Lente Divergente",
        "explicacao": "As lentes divergentes permitem que a imagem se forme na retina em vez de antes dela."
    }
]

# 5. Criação do Formulário
with st.form("quiz_luz"):
    nome_aluno = st.text_input("Nome Completo do Aluno:", placeholder="Escreve aqui o teu nome...")
    
    respostas_aluno = {}
    
    for p in perguntas:
        st.markdown(f"**{p['id']}. {p['pergunta']}**")
        respostas_aluno[p['id']] = st.radio("Escolha uma opção:", p['opcoes'], key=f"q{p['id']}", label_visibility="collapsed")
        st.divider()

    botao_submeter = st.form_submit_button("Submeter Respostas e Finalizar")

# 6. Lógica após submissão
if botao_submeter:
    if not nome_aluno:
        st.warning("⚠️ Por favor, introduz o teu nome antes de submeter!")
    else:
        # Calcular pontuação
        pontos = 0
        for p in perguntas:
            if respostas_aluno[p['id']] == p['correta']:
                pontos += 1
        
        resultado_texto = f"{pontos}/{len(perguntas)}"
        
        # Mostrar feedback ao aluno
        if pontos == len(perguntas):
            st.balloons()
            st.success(f"Excelente, {nome_aluno}! Acertaste em tudo!")
        else:
            st.info(f"Muito bem, {nome_aluno}! Conseguiste {resultado_texto}.")

        # Tentar enviar para o Google Sheets
        try:
            # Tenta ler os dados existentes
            df_existente = conn.read(spreadsheet=URL_DA_FOLHA, usecols=[0,1])
            # Cria nova linha
            nova_linha = pd.DataFrame([{"Nome": nome_aluno, "Pontuacao": resultado_texto}])
            # Combina
            df_final = pd.concat([df_existente, nova_linha], ignore_index=True)
            # Atualiza a folha
            conn.update(spreadsheet=URL_DA_FOLHA, data=df_final)
            st.write("✅ Os teus dados foram registados na folha do professor.")
        except Exception as e:
            st.error("Erro ao gravar na Google Sheet. Verifica as permissões de partilha.")
            st.write(f"Teu resultado (copia para o professor): {nome_aluno} - {resultado_texto}")
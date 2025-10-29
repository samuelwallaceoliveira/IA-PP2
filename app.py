import streamlit as st
import numpy as np
import pandas as pd
import joblib

st.set_page_config(page_title="Previsor de Nota Final (G3)", page_icon="🎓", layout="centered")

st.title("Previsor de Notas")

@st.cache_resource
def load_data():
  modelo = joblib.load("modelo_nota.joblib")
  return modelo

modelo = load_data()

st.subheader("Insira os campos para previsão da nota")

col1,col2 = st.columns(2)

with col1:
    G1 = st.slider("G1 (Primeira Nota)", 0, 20, 10)
    G2 = st.slider("G2 (Segunda Nota)", 0, 20, 10)
    Fedu = st.slider("Educação do Pai (0-4)", 0, 4, 2)
    Medu = st.slider("Educação da Mãe (0-4)", 0, 4, 2)
    internet = st.selectbox("Acesso à Internet", ["yes", "no"])

with col2:
    failures = st.slider("Reprovações", 0, 4, 0)
    absences = st.slider("Faltas", 0, 50, 5)
    studytime = st.slider("Tempo de Estudo (1-4)", 1, 4, 2)
    health = st.slider("Saúde (1-5)", 1, 5, 3)


internet_val = 1 if internet == "yes" else 0

entrada = pd.DataFrame({
  "G1": [G1],
  "G2": [G2],
  "Fedu": [Fedu],
  "Medu": [Medu],
  "internet": [internet_val],
  "failures": [failures],
  "absences": [absences],
  "studytime": [studytime],
  "health": [health]
})

if st.button("Fazer Previsão"):
  previsao = modelo.predict(entrada)[0]

  st.success(f"Terceira nota {previsao:.2f}")
  if previsao >= 15: st.markdown("✅ **Excelente desempenho!** Continue assim!") 
  elif previsao >= 10: st.markdown("🟡 **Bom desempenho**, mas há espaço para melhorar.")
  else: st.markdown("🔴 **Atenção:** risco de desempenho baixo. Reforce os estudos!")
  
  st.markdown("---") 
  st.markdown("Desenvolvido por **Joseph** — Projeto IA Educacional 🌱")

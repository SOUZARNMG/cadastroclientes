import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title(':blue[SIMULADOR INTERATIVO DE FENÔMENOS FÍSICOS] 🚀🌊⚡️ \U0001f34e🌡️ ')

aba_mhs, aba_queda_livre, aba_Ohm, aba_lei_newton, dilatacao_termica = st.tabs([
    "1. MHS (Onda) \U0001f30a",       # 🌊 (Onda)
    "2. Queda Livre \U0001f34e",      # 🍎 (Maçã)
    "3. Lei de Ohm \U000026a1",       # ⚡️ (Raio/Eletricidade)
    "4. Lei de Aceleracao \U0001f680", # 🚀 (Foguete)
    "5 Dilataçao termica \U0001f321"  # 🌡️ (Termômetro)
])
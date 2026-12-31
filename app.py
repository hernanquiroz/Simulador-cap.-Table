import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# CONFIGURACIÓN DE PÁGINA Y ESTILO CORPORATIVO
# ==========================================
st.set_page_config(page_title="Simulador de Capital Riesgo", layout="wide", page_icon="📊")

# CSS personalizado para un look más limpio y corporativo
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
    h1 { color: #1a202c; font-weight: 700; }
    h3 { color: #4a5568; font-weight: 600; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# LÓGICA MATEMÁTICA (BACKEND)
# ==========================================
def calcular_ronda(cap_table, pre_money, inversion):
    post_money = pre_money + inversion
    porcentaje_nuevo = inversion / post_money
    factor_dilucion = 1 - porcentaje_nuevo
    
    nuevo_cap_table = {k: v * factor_dilucion for k, v in cap_table.items()}
    return nuevo_cap_table, post_money, porcentaje_nuevo

def calcular_exit(cap_table, valor_exit):
    distribucion = {}
    for accionista, porcentaje in cap_table.items():
        distribucion[accionista] = porcentaje * valor_exit
    return distribucion

# ==========================================
# INTERFAZ DE USUARIO (FRONTEND)
# ==========================================
st.title("Simulador de Estructura de Capital y Rondas de Inversión")
st.markdown("---")

# --- BARRA LATERAL (INPUTS) ---
with st.sidebar:
    st.header("⚙️ Parámetros de la Simulación")
    
    st.subheader("Estado Inicial")
    fundadores_inicial = st.number_input("Participación Fundadores (%)", min_value=0.0, max_value=100.0, value=100.0) / 100
    
    st.subheader("Ronda Seed")
    seed_pre = st.number_input("Seed Pre-Money (USD)", value=2000000, step=100000)
    seed_inv = st.number_input("Seed Inversión (USD)", value=500000, step=50000)
    
    st.subheader("Ronda Serie A")
    serie_a_pre = st.number_input("Serie A Pre-Money (USD)", value=10000000, step=1000000)
    serie_a_inv = st.number_input("Serie A Inversión (USD)", value=3000000, step=500000)
    
    st.subheader("Ronda Serie B (Opcional)")
    usar_serie_b = st.checkbox("Incluir Ronda Serie B")
    serie_b_pre = 0
    serie_b_inv = 0
    if usar_serie_b:
        serie_b_pre = st.number_input("Serie B Pre-Money (USD)", value=30000000, step=1000000)
        serie_b_inv = st.number_input("Serie B Inversión (USD)", value=10000000, step=1000000)

    st.subheader("Evento de Salida (Exit)")
    usar_exit = st.checkbox("Simular Venta de la Empresa (Exit)")
    valor_exit = 0
    if usar_exit:
        valor_exit = st.number_input("Valor de Venta (USD)", value=50000000, step=1000000)

# --- ÁREA PRINCIPAL (CÁLCULOS Y RESULTADOS) ---

# 1. Ejecución de la lógica
cap_table = {"Fundadores": fundadores_inicial}
historial_valuacion = [{"Ronda": "Inicial", "Valuación": 0}]

# Seed
cap_table, post_seed, _ = calcular_ronda(cap_table, seed_pre, seed_inv)
cap_table["Inversionista Seed"] = cap_table.pop("Fundadores") if "Fundadores" not in cap_table else cap_table.get("Fundadores", 0) # Ajuste simple para el ejemplo
# *Corrección de lógica para mantener nombres*:
cap_table = {"Fundadores": fundadores_inicial}
cap_table, post_seed, pct_seed = calcular_ronda(cap_table, seed_pre, seed_inv)
cap_table["Inversionista Seed"] = pct_seed
historial_valuacion.append({"Ronda": "Seed", "Valuación": post_seed})

# Serie A
cap_table, post_serie_a, pct_serie_a = calcular_ronda(cap_table, serie_a_pre, serie_a_inv)
cap_table["Fondo Serie A"] = pct_serie_a
historial_valuacion.append({"Ronda": "Serie A", "Valuación": post_serie_a})

# Serie B
if usar_serie_b:
    cap_table, post_serie_b, pct_serie_b = calcular_ronda(cap_table, serie_b_pre, serie_b_inv)
    cap_table["Fondo Serie B"] = pct_serie_b
    historial_valuacion.append({"Ronda": "Serie B", "Valuación": post_serie_b})
    post_final = post_serie_b
else:
    post_final = post_serie_a

# 2. Visualización de Métricas (KPIs)
st.subheader("Indicadores Clave de Valoración")
col1, col2, col3 = st.columns(3)
col1.metric(label="Valuación Post-Money Final", value=f"${post_final:,.0f}")
col2.metric(label="Capital Total Levantado", value=f"${seed_inv + serie_a_inv + (serie_b_inv if usar_serie_b else 0):,.0f}")
if usar_exit:
    retorno_total = valor_exit - (seed_inv + serie_a_inv + (serie_b_inv if usar_serie_b else 0))
    col3.metric(label="Valor Generado en Exit", value=f"${retorno_total:,.0f}", delta=f"{(retorno_total/(seed_inv + serie_a_inv))*100:.1f}% ROI")

st.markdown("---")

# 3. Gráficos Corporativos
col_chart1, col_chart2 = st.columns(2)

# Gráfico 1: Evolución de la Valuación (Barras)
df_valuacion = pd.DataFrame(historial_valuacion)
fig_val = px.bar(df_valuacion, x="Ronda", y="Valuación", color="Valuación", 
                 color_continuous_scale="Blues", title="Evolución de la Valuación (Post-Money)")
fig_val.update_layout(showlegend=False, plot_bgcolor='white')
col_chart1.plotly_chart(fig_val, use_container_width=True)

# Gráfico 2: Cap Table Final (Pie Chart)
df_cap = pd.DataFrame(list(cap_table.items()), columns=["Accionista", "Participación"])
df_cap["Participación %"] = df_cap["Participación"] * 100
fig_pie = px.pie(df_cap, values="Participación", names="Accionista", 
                 color_discrete_sequence=px.colors.sequential.Greens_r, title="Estructura de Capital Final (Cap Table)")
fig_pie.update_traces(textposition='inside', textinfo='percent+label')
fig_pie.update_layout(plot_bgcolor='white')
col_chart2.plotly_chart(fig_pie, use_container_width=True)

# 4. Tabla de Distribución en caso de Exit
if usar_exit:
    st.subheader("Distribución de Capital en Evento de Salida (Exit)")
    distribucion = calcular_exit(cap_table, valor_exit)
    df_exit = pd.DataFrame(list(distribucion.items()), columns=["Accionista", "Retorno (USD)"])
    df_exit["ROI Múltiplo"] = df_exit.apply(lambda row: row["Retorno (USD)"] / (seed_inv if row["Accionista"]=="Inversionista Seed" else serie_a_inv if row["Accionista"]=="Fondo Serie A" else 1), axis=1)
    
    # Estilizar la tabla
    st.dataframe(df_exit.style.format({"Retorno (USD)": "${:,.0f}", "ROI Múltiplo": "{:.2f}x"}), use_container_width=True)

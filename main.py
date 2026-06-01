import streamlit as st # Convierte el script en app web: botones, tablas, sliders, etc.
import pandas as pd    # Manejo de tablas (DataFrame); lo usamos para la matriz de costos
import numpy as np     # Cálculo numérico: matrices, sumas vectorizadas, zeros
from noroeste import esquina_noroeste
from voguel  import vogel
from styles  import load_css  # La función que creamos nosotros con todo el CSS

st.set_page_config(
    page_title="Modelos de Transporte",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inyectamos los estilos globales antes de renderizar cualquier componente
st.markdown(load_css(), unsafe_allow_html=True)

if "metodo" not in st.session_state:
    st.session_state.metodo = "Noroeste"

st.markdown('<div class="main-title">Modelos de Transporte</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Optimización de rutas y costos — Investigación de Operaciones</div>', unsafe_allow_html=True)

# Centramos los botones usando columnas vacías a los lados (patrón [1, 2, 1])
_, col_center, _ = st.columns([1, 2, 1])
with col_center:
    b1, b2 = st.columns(2)
    with b1:
        # El botón activo se muestra como "primary" (destacado); el otro como "secondary"
        if st.button("Esquina Noroeste", use_container_width=True,
                     type="primary" if st.session_state.metodo == "Noroeste" else "secondary"):
            st.session_state.metodo = "Noroeste"
            st.rerun()
    with b2:
        if st.button("Vogel", use_container_width=True,
                     type="primary" if st.session_state.metodo == "Vogel" else "secondary"):
            st.session_state.metodo = "Vogel"
            st.rerun()

metodo_key    = st.session_state.metodo
nombre_metodo = "Esquina Noroeste" if metodo_key == "Noroeste" else "Vogel"

descs = {
    "Noroeste": "Asigna desde la celda superior izquierda avanzando sistemáticamente hacia abajo y a la derecha.",
    "Vogel":    "Calcula penalidades por fila y columna para elegir las asignaciones de menor costo posible.",
}
st.markdown(f'<div class="desc-box"><b>{nombre_metodo}:</b> {descs[metodo_key]}</div>', unsafe_allow_html=True)

# m = número de orígenes (filas), n = número de destinos (columnas)
st.markdown('<div class="section-header">Dimensiones del problema</div>', unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    m = st.number_input("Número de orígenes", min_value=2, max_value=8, value=2, step=1)
with c2:
    n = st.number_input("Número de destinos", min_value=2, max_value=8, value=2, step=1)

# Generamos dinámicamente un input por cada origen/destino según m y n
st.markdown('<div class="section-header">Oferta y Demanda</div>', unsafe_allow_html=True)
col_of, col_dem = st.columns(2)

with col_of:
    st.markdown("**Oferta por origen**")
    oferta = [st.number_input(f"Oferta O{i+1}", min_value=1, max_value=99999,
                               value=1, step=1, key=f"of_{i}") for i in range(m)]
with col_dem:
    st.markdown("**Demanda por destino**")
    demanda = [st.number_input(f"Demanda D{j+1}", min_value=1, max_value=99999,
                                value=1, step=1, key=f"dem_{j}") for j in range(n)]

# Verificamos el balance: suma oferta debe ser igual a suma demanda
total_oferta  = sum(oferta)
total_demanda = sum(demanda)
diferencia    = total_oferta - total_demanda

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Oferta</div><div class="metric-value blue">{total_oferta:,}</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Demanda</div><div class="metric-value blue">{total_demanda:,}</div></div>', unsafe_allow_html=True)
with c3:
    if diferencia == 0:
        st.markdown('<div class="metric-card"><div class="metric-label">Balance</div><div class="metric-value green">OK</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="metric-card"><div class="metric-label">Diferencia</div><div class="metric-value red">{diferencia:+,}</div></div>', unsafe_allow_html=True)

st.markdown("")
if diferencia != 0:
    st.markdown('<div class="balance-err">Problema desequilibrado — ajusta los valores para que Oferta = Demanda</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="balance-ok">Problema balanceado — listo para calcular</div>', unsafe_allow_html=True)

# Creamos un DataFrame editable inicializado en 1 para todas las celdas.
# df_edit captura el estado actualizado después de cada edición del usuario.
st.markdown('<div class="section-header">Matriz de Costos Unitarios</div>', unsafe_allow_html=True)
st.caption("Ingresa el costo de enviar 1 unidad desde cada origen hacia cada destino.")

df_costos = pd.DataFrame(
    np.ones((m, n), dtype=int) * 1,
    index=[f"O{i+1}" for i in range(m)],
    columns=[f"D{j+1}" for j in range(n)]
)
df_edit = st.data_editor(df_costos, use_container_width=True, key="costos_editor",
    column_config={col: st.column_config.NumberColumn(col, min_value=0, max_value=99999, step=1)
                   for col in df_costos.columns})

# Convertimos a lista de listas: formato que esperan los algoritmos
costos = df_edit.values.tolist()

calcular = st.button(f"Calcular con {nombre_metodo}", type="primary")

if calcular:
    if diferencia != 0:
        st.error("No se puede calcular: el problema está desequilibrado.")
    else:
        with st.spinner("Calculando solución..."):
            try:
                # Ambas funciones devuelven la misma estructura:
                #   asig  → matriz (m×n) con las unidades asignadas por ruta
                #   costo → costo total de la solución
                #   pasos → lista de (i, j, cantidad) en orden de asignación
                if metodo_key == "Noroeste":
                    asig, costo, pasos = esquina_noroeste(oferta, demanda, costos)
                else:
                    asig, costo, pasos = vogel(oferta, demanda, costos)

                st.markdown('<div class="section-header-purple">Resultados</div>', unsafe_allow_html=True)

                # Costo total de la solución encontrada
                st.markdown(f"""
                <div class="resultado-box">
                    <div class="resultado-label">Costo Total de Transporte</div>
                    <div class="resultado-valor">${costo:,.2f}</div>
                    <div class="resultado-metodo">Método: {nombre_metodo} &nbsp;·&nbsp; {len(pasos)} asignaciones</div>
                </div>
                """, unsafe_allow_html=True)

                # Matriz de asignaciones con celdas resaltadas donde hay unidades asignadas
                st.markdown('<div class="section-header">Matriz de Asignaciones</div>', unsafe_allow_html=True)
                st.caption("Unidades asignadas de cada origen (fila) hacia cada destino (columna). Las celdas en 0 indican rutas no utilizadas.")

                df_asig = pd.DataFrame(
                    asig.astype(int),
                    index=[f"O{i+1}" for i in range(int(m))],
                    columns=[f"D{j+1}" for j in range(int(n))]
                )

                # Resalta en azul claro las celdas con asignación > 0; las demás quedan sin color
                def resaltar_asignadas(val):
                    return "background-color: #dbeafe; color: #1e40af; font-weight: bold;" if val > 0 else ""

                st.dataframe(df_asig.style.map(resaltar_asignadas), use_container_width=True)

                # Filtramos solo las rutas con asignación > 0 para mostrarlas como tarjetas
                rutas = [(i, j, int(asig[i][j])) for i in range(int(m))
                         for j in range(int(n)) if asig[i][j] > 0]
                st.markdown(f"Rutas activas: {len(rutas)} de {int(m)*int(n)} posibles")

                # Distribuimos las tarjetas en hasta 4 columnas; idx % 4 reparte cíclicamente
                cols = st.columns(min(len(rutas), 4))
                for idx, (i, j, q) in enumerate(rutas):
                    with cols[idx % 4]:
                        sub = q * costos[i][j]
                        st.markdown(f"""
                        <div class="ruta-card">
                            <div class="ruta-title">O{i+1} → D{j+1}</div>
                            <div class="ruta-units">{q} u.</div>
                            <div class="ruta-cost">× {costos[i][j]} = <span class="ruta-sub">${sub:,}</span></div>
                        </div>
                        """, unsafe_allow_html=True)


            except Exception as e:
                st.error(f"Error: {e}")
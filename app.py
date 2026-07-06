import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Calculadora Matemática Total")
st.title("Calculadora Matemática Total")

# Definición de los símbolos obligatorios (incluyendo borrar y borrar todo)
base = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "+", "-", "·", "÷", "=", "DEL", "AC"]

# Ramas basadas en Captura de pantalla 2026-07-06 142638.png
ramas = {
    "Aritmética": ["√", "^"],
    "Álgebra": ["x²", "(", ")", "x", "y"],
    "Geometría": ["π", "θ", "Area", "Vol"],
    "Trigonometría": ["sin", "cos", "tan"],
    "Probabilidad": ["P(A)", "n!"],
    "Teoría de números": ["∑", "mod"],
    "Álgebra lineal": ["det", "Aᵀ"],
    "Cálculo": ["∫", "dx", "lim", "∞"],
    "Matemáticas aplicadas": ["log", "ln"],
    "Ingeniería": ["Ω", "Δ"],
    "Matemática financiera": ["$", "r"],
    "Análisis complejo": ["i", "Re", "Im"]
}

# Selector de rama
rama_seleccionada = st.selectbox("Selecciona una rama matemática", list(ramas.keys()))

# Estado de la pantalla
if 'display' not in st.session_state:
    st.session_state.display = ""

st.text_input("Pantalla", value=st.session_state.display, disabled=True)

# Lógica de botones: Combinamos base + específicos de la rama
todos_los_simbolos = base + ramas[rama_seleccionada]

# Crear rejilla de botones
cols = st.columns(4)
for i, simbolo in enumerate(todos_los_simbolos):
    with cols[i % 4]:
        if st.button(simbolo, key=f"btn_{simbolo}_{i}"):
            if simbolo == "AC":
                st.session_state.display = ""
            elif simbolo == "DEL":
                st.session_state.display = st.session_state.display[:-1]
            elif simbolo == "=":
                try:
                    # Sustitución para cálculos reales
                    exp = st.session_state.display.replace("÷", "/").replace("×", "*").replace(",", ".")
                    st.session_state.display = str(eval(exp))
                except:
                    st.session_state.display = "Error"
            else:
                st.session_state.display += simbolo
            st.rerun()

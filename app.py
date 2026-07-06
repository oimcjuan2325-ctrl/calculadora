import streamlit as st

st.set_page_config(page_title="Calculadora Total")
st.title("Calculadora Matemática Total")

# Unimos todos los símbolos en una única lista
todos_los_simbolos = [
    "7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "-", 
    "0", ",", "=", "+", "DEL", "AC", "√", "^", "x²", "(", ")", 
    "x", "y", "π", "θ", "sin", "cos", "tan", "P(A)", "n!", 
    "∑", "mod", "det", "Aᵀ", "∫", "dx", "lim", "∞", "log", 
    "ln", "Ω", "Δ", "$", "r", "i", "Re", "Im"
]

# Inicializar estado
if 'display' not in st.session_state:
    st.session_state.display = ""

# Área de texto para escribir (puedes escribir manualmente aquí)
st.session_state.display = st.text_input("Escribe tu cálculo aquí:", value=st.session_state.display)

# Botones organizados
cols = st.columns(4)
for i, simbolo in enumerate(todos_los_simbolos):
    with cols[i % 4]:
        if st.button(simbolo, key=f"btn_{i}"):
            if simbolo == "AC":
                st.session_state.display = ""
            elif simbolo == "DEL":
                st.session_state.display = st.session_state.display[:-1]
            elif simbolo == "=":
                # El resultado se calcula al pulsar '='
                try:
                    exp = st.session_state.display.replace("÷", "/").replace("×", "*").replace(",", ".")
                    resultado = eval(exp)
                    st.success(f"Resultado: {resultado}")
                except:
                    st.error("Error en la expresión")
            else:
                st.session_state.display += simbolo
            st.rerun()

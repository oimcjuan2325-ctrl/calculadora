import streamlit as st
from sympy import sympify, solve, diff, integrate, sin, cos, tan, exp, log, pi, I

st.set_page_config(page_title="Calculadora Matemática Pro", layout="wide")
st.title("Calculadora Matemática Pro (con SymPy)")

if 'display' not in st.session_state: st.session_state.display = ""
if 'resultado' not in st.session_state: st.session_state.resultado = ""

st.session_state.display = st.text_input("Escribe tu expresión:", value=st.session_state.display)
st.subheader(f"Resultado: {st.session_state.resultado}")

simbolos = ["7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "-", "0", ",", "=", "+", "DEL", "AC", "√", "^", "(", ")", "x", "π", "sin", "cos", "∫", "dx"]

with st.container(height=300):
    cols = st.columns(8)
    for i, simbolo in enumerate(simbolos):
        with cols[i % 8]:
            if st.button(simbolo, key=f"btn_{i}"):
                if simbolo == "AC":
                    st.session_state.display = ""
                    st.session_state.resultado = ""
                elif simbolo == "DEL":
                    st.session_state.display = st.session_state.display[:-1]
                elif simbolo == "=":
                    try:
                        # Preparamos la expresión para SymPy
                        expr_str = st.session_state.display.replace("÷", "/").replace("×", "*").replace(",", ".")
                        # sympify es el motor que entiende álgebra
                        resultado = sympify(expr_str)
                        st.session_state.resultado = str(resultado)
                    except Exception as e:
                        st.session_state.resultado = "Error de sintaxis"
                else:
                    st.session_state.display += simbolo
                st.rerun()

import streamlit as st
from sympy import sympify, symbols, sin, cos, tan, pi, E, I, oo, diff, integrate, solve

# Configuración de la interfaz
st.set_page_config(page_title="Calculadora Pro", layout="wide")
st.title("Calculadora Matemática Pro")

# Inicialización de estados
if 'display' not in st.session_state: st.session_state.display = ""
if 'resultado' not in st.session_state: st.session_state.resultado = ""

# Área de entrada y resultado
st.session_state.display = st.text_input("Escribe tu expresión:", value=st.session_state.display)
st.markdown(f"### **Resultado:** {st.session_state.resultado}")

# Definición de todos los botones
simbolos = [
    "7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "-", 
    "0", ",", "=", "+", "DEL", "AC", "√", "^", "(", ")", "x", 
    "y", "π", "θ", "sin", "cos", "tan", "P(A)", "n!", "∑", 
    "mod", "det", "Aᵀ", "∫", "dx", "lim", "∞", "log", "ln", 
    "Ω", "Δ", "$", "r", "i", "Re", "Im"
]

# Contenedor de botones (compacto y ordenado)
with st.container(height=350):
    cols = st.columns(8)
    for i, simbolo in enumerate(simbolos):
        with cols[i % 8]:
            if st.button(simbolo, key=f"btn_{i}"):
                # Lógica de los botones especiales
                if simbolo == "AC":
                    st.session_state.display = ""
                    st.session_state.resultado = ""
                elif simbolo == "DEL":
                    st.session_state.display = st.session_state.display[:-1]
                elif simbolo == "=":
                    try:
                        # Limpieza y preparación para SymPy
                        # Cambiamos coma por punto decimal y símbolos visuales por operadores
                        expr_str = st.session_state.display.replace("÷", "/").replace("×", "*").replace(",", ".")
                        
                        # Convertimos a expresión matemática de SymPy
                        expr = sympify(expr_str, evaluate=False)
                        
                        # Calculamos el valor numérico
                        resultado = expr.evalf()
                        st.session_state.resultado = str(resultado)
                    except Exception as e:
                        st.session_state.resultado = "Error de sintaxis"
                else:
                    # Añadir el símbolo pulsado al campo de texto
                    st.session_state.display += simbolo
                
                # Actualizar la página para mostrar cambios
                st.rerun()

st.info("Nota: Para cálculos avanzados (integrales/derivadas), asegúrate de usar la sintaxis correcta de Python/SymPy en el cuadro de arriba.")

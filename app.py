import streamlit as st
from qiskit import QuantumCircuit
import matplotlib.pyplot as plt

# --- 1. CONFIGURATION (Must be first) ---
st.set_page_config(page_title="Quokka Studio", page_icon="🦘", layout="wide")

# --- 2. THE BRAIN (Logic) ---
def interpret_command(prompt):
    """
    Translates English text into Quantum Circuit objects.
    """
    prompt = prompt.lower()
    qc = QuantumCircuit(2) # Default 2 qubits
    found_command = False

    # Check for "Bell State" shortcut
    if "bell" in prompt or "entangle" in prompt:
        qc.h(0)
        qc.cx(0, 1)
        qc.measure_all()
        return qc, "✅ Success: Created Bell State"

    # Check for Specific Gates
    if "x gate" in prompt or "not gate" in prompt:
        qc.x(0)
        found_command = True
    
    if "h gate" in prompt or "superposition" in prompt:
        qc.h(0)
        found_command = True
        
    if "z gate" in prompt:
        qc.z(0)
        found_command = True

    # Final Check
    if found_command:
        qc.measure_all()
        return qc, "✅ Executed: Custom Sequence"
    else:
        # If nothing matched, return None
        return None, "❌ Error: Try typing 'Apply X gate' or 'Bell State'."

# --- 3. THE UI (Frontend) ---
st.sidebar.title("🦘 Quokka Workbench")
st.sidebar.markdown("---")
st.sidebar.info("System Status: Online 🟢")

st.title("Quokka Studio: AI Quantum Circuit Builder")
st.markdown("Type a command below to generate a quantum circuit instantly.")

# Create Tabs
tab1, tab2 = st.tabs(["🛠️ Builder", "ℹ️ About"])

# --- TAB 1: BUILDER ---
with tab1:
    col1, col2 = st.columns([1, 1])

    # Left Column: Input
    with col1:
        st.subheader("1. Instructions")
        # Default text is "Apply X Gate" so you see it work immediately
        user_input = st.text_area("Enter command:", height=100, value="Apply X Gate")
        
        generate_btn = st.button("🚀 Generate Circuit", type="primary")

    # Right Column: Output
    with col2:
        st.subheader("2. Result")
        
        if generate_btn:
            # Call the brain
            qc, message = interpret_command(user_input)

            if qc:
                st.success(message)
                # Draw the circuit using Matplotlib
                fig = qc.draw(output='mpl')
                st.pyplot(fig)
            else:
                st.error(message)
        else:
            st.info("Waiting for input...")

# --- TAB 2: ABOUT ---
with tab2:
    st.write("### About Quokka Studio")
    st.write("This tool demonstrates how Python (Backend) controls Qiskit (Physics).")
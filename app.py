import streamlit as st
from agent_1 import interpretar_mensaje
from agent_2 import planificar_mensaje
from agent_3 import ejecutar_tareas

def call_agents(input):
    st.write("Procesando tu solicitud...")
    outputAgent1 = interpretar_mensaje(input)
    st.write("Respuesta de agente interpretador: " + outputAgent1['message']['content'])
    outputAgent2 = planificar_mensaje(outputAgent1['message']['content'])
    st.write("Respuesta de agente planificador: " + outputAgent2['message']['content'])
    outputAgent3 = ejecutar_tareas(outputAgent2['message']['content'])
    st.write("Respuesta de agente ejecutador: " + outputAgent3['message']['content'])

st.write("Hello world")
input = st.text_area("¿Que quieres hacer hoy?", "Quiero pedir un café")

if st.button("Enviar"):
    if input.strip():
        st.write(f"Procesando: {input}")
        call_agents(input)
    else:
        st.warning("Por favor escribe algo antes de enviar.")

